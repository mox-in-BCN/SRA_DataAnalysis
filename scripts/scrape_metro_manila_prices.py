#!/usr/bin/env python3
"""SRA Metro Manila price-monitoring PDF archive -> auditable monthly panel.
Run from the repository root: python scripts/scrape_metro_manila_prices.py
"""
from __future__ import annotations
import concurrent.futures as cf
import io
import logging
import re
import time
from collections import defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import urljoin
import pandas as pd
import pdfplumber
import requests
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "03_data"
INDEX = "https://www.sra.gov.ph/industryUpdate/metroManilaPrices"
HEADERS = {"User-Agent": "SRA-PriceResearch/1.0 (public economic research; monthly archive)"}
MONTHS = {m.lower(): i for i, m in enumerate(
    "January February March April May June July August September October November December".split(), 1)}
MON = "(?:" + "|".join(MONTHS) + ")"
NUMBER = re.compile(r"(?<!\d)(?:\d{1,3}(?:,\d{3})+|\d{1,5})\.\d{2}(?!\d)")
MONTH_LINE = re.compile(rf"^\s*({MON})\s+(20\d{{2}})\s*$", re.I)
MONTH_DAY = re.compile(rf"^\s*({MON})\s+(\d{{1,2}})(?:,\s*(20\d{{2}}))?\s*$", re.I)
DAY_ONLY = re.compile(r"^\s*(\d{1,2})(?:,\s*(20\d{2}))?\s*$")
MONTH_WITH_DATA = re.compile(rf"^\s*({MON})\s+(20\d{{2}})\b", re.I)
REPORT_DATE = re.compile(rf"(?:as of|dated)\s+({MON})\s+(\d{{1,2}}),?\s+(20\d{{2}})", re.I)
LABEL_DATE = re.compile(rf"({MON})\s+(\d{{1,2}}),?\s+(20\d{{2}})", re.I)
LOG = logging.getLogger("sra")
PRODUCTS = ("raw", "washed", "refined")

def get(url, *, attempts=3):
    for attempt in range(attempts):
        try:
            response = requests.get(url, headers=HEADERS, timeout=(15, 40))
            response.raise_for_status()
            return response
        except requests.RequestException:
            if attempt == attempts - 1:
                raise
            time.sleep(1.5 * (attempt + 1))

def index_links():
    soup = BeautifulSoup(get(INDEX).text, "html.parser")
    found = {}
    for a in soup.select("a[href]"):
        title = " ".join(a.get_text(" ", strip=True).split())
        href = urljoin(INDEX, a["href"])
        if "view_file/metro_manila_prices/" not in href.lower():
            continue
        if href not in found:
            found[href] = title
    return [(url, label) for url, label in found.items()]

def date_from_label(label):
    m = LABEL_DATE.search(label)
    return date(int(m.group(3)), MONTHS[m.group(1).lower()], int(m.group(2))) if m else None

def num_values(line):
    return [float(x.replace(",", "")) for x in NUMBER.findall(line)]

def parse_file(link):
    url, label = link
    report_date = date_from_label(label)
    is_final = "final" in label.lower()
    output, warnings = [], []
    response = get(url)
    if not response.content.startswith(b"%PDF"):
        raise ValueError(f"Not a PDF: {response.headers.get('Content-Type')}")
    with pdfplumber.open(io.BytesIO(response.content)) as pdf:
        section = None
        current_month = None
        current_day = None
        market = None
        # Reports can include previous crop-year months and weekly updates.
        for page in pdf.pages:
            text = page.extract_text(x_tolerance=2, y_tolerance=3) or ""
            for original in text.splitlines():
                line = " ".join(original.split())
                low = line.lower()
                if re.search(r"(?:^|\s)a\.\s*wholesale|wholesale price of", low):
                    section, current_day, market = "wholesale", None, None
                    continue
                if re.search(r"(?:^|\s)b\.\s*retail|retail price per kilo", low):
                    section, current_day, market = "retail", None, None
                    continue
                if not section or "crop year" in low or "source of data" in low:
                    continue
                if "wet mkt" in low or "wet market" in low:
                    market = "wet_market"
                elif "groc" in low or "supermkt" in low or "supermarket" in low:
                    market = "grocery_supermarket"
                elif section == "wholesale":
                    market = "wholesale"
                # Determine the month / week from the label, not from the 12 price cells.
                first_num = NUMBER.search(line)
                pre = line[:first_num.start()].strip() if first_num else line
                pre = re.sub(r"^[\*\s]+", "", pre).strip()
                if section == "retail":
                    pre = re.sub(r"^(?:Wet\s*Mkt|Wet\s*Market|Groc/?Supermkt|Groceries/?Supermarket)\b", "", pre, flags=re.I).strip()
                ym = MONTH_WITH_DATA.match(pre)
                standalone_month = MONTH_LINE.fullmatch(pre)
                date_match = MONTH_DAY.fullmatch(pre)
                if ym:
                    current_month = date(int(ym.group(2)), MONTHS[ym.group(1).lower()], 1)
                    current_day = None
                elif standalone_month:
                    current_month = date(int(standalone_month.group(2)), MONTHS[standalone_month.group(1).lower()], 1)
                    current_day = None
                elif date_match:
                    mo = MONTHS[date_match.group(1).lower()]
                    year = int(date_match.group(3)) if date_match.group(3) else (
                        current_month.year if current_month else (report_date.year if report_date else None))
                    if year:
                        current_month = date(year, mo, 1)
                        current_day = date(year, mo, int(date_match.group(2)))
                else:
                    d = DAY_ONLY.fullmatch(pre)
                    if d and current_month:
                        current_day = date(int(d.group(2)) if d.group(2) else current_month.year,
                                           current_month.month, int(d.group(1)))
                vals = num_values(line)
                # Exactly twelve numeric cells: average/prevailing/high/low for three sugar types.
                if len(vals) != 12 or not current_month:
                    continue
                if section == "retail" and market not in ("wet_market", "grocery_supermarket"):
                    continue
                if section == "wholesale" and market != "wholesale":
                    continue
                if any(v <= 0 for v in vals):
                    warnings.append("nonpositive values in " + line[:70])
                    continue
                # Current-day rows require day explicitly on wholesale row or preceding retail header.
                # A monthly summary is a row headed by month and year.
                frequency = "weekly" if current_day else "monthly_summary"
                if report_date and current_month > date(report_date.year, report_date.month, 1):
                    continue
                for idx, product in enumerate(PRODUCTS):
                    for j, metric in enumerate(("average", "prevailing", "high", "low")):
                        original_price = vals[4 * idx + j]
                        output.append(dict(
                            date=current_month.isoformat(),
                            observation_date=current_day.isoformat() if current_day else "",
                            report_date=report_date.isoformat() if report_date else "",
                            source_url=url, source_title=label, source_type="final" if is_final else "weekly_report",
                            observation_type=frequency, price_level=section,
                            retail_channel=market if section == "retail" else "",
                            sugar_type=product, statistic=metric,
                            price_original=original_price, original_unit="PHP/50kg" if section == "wholesale" else "PHP/kg",
                            price_php_per_kg=original_price / 50 if section == "wholesale" else original_price))
    if not output:
        warnings.append("no twelve-column price rows recognized; inspect scanned/older format")
    return output, warnings

def aggregate(records):
    raw = pd.DataFrame(records)
    if raw.empty:
        raise ValueError("No valid price rows extracted; inspect archive and parser.")
    raw["date"] = pd.to_datetime(raw["date"])
    raw["report_date_dt"] = pd.to_datetime(raw["report_date"], errors="coerce")
    raw["obs_date_dt"] = pd.to_datetime(raw["observation_date"], errors="coerce")
    raw["is_final"] = raw["source_type"].eq("final").astype(int)
    raw["is_summary"] = raw["observation_type"].eq("monthly_summary").astype(int)
    keys = ["date", "price_level", "retail_channel", "sugar_type", "statistic"]
    # One monthly summary per cell takes priority. The final crop-year reports are canonical.
    summaries = raw[raw.is_summary.eq(1)].sort_values(
        ["is_final", "report_date_dt"], na_position="first")
    summaries = summaries.drop_duplicates(keys, keep="last")
    # For weeks, a revised report can reproduce prior observations; retain the latest version per observation day.
    weekly = raw[raw.is_summary.eq(0)].sort_values("report_date_dt", na_position="first")
    weekly = weekly.drop_duplicates(keys + ["obs_date_dt"], keep="last")
    weekly_month = (weekly.groupby(keys, dropna=False).agg(
        price_php_per_kg=("price_php_per_kg", "mean"),
        observations=("obs_date_dt", "nunique"),
        source_urls=("source_url", lambda x: " | ".join(sorted(set(x)))),
        source_type=("source_type", "last")).reset_index())
    weekly_month["aggregation"] = "mean_of_unique_weekly_reports"
    chosen = summaries[keys + ["price_php_per_kg", "source_url", "source_type"]].copy()
    chosen["observations"] = 1
    chosen["source_urls"] = chosen.pop("source_url")
    chosen["aggregation"] = "published_monthly_average"
    out = pd.concat([chosen, weekly_month], ignore_index=True)
    out["priority"] = out["aggregation"].eq("published_monthly_average").astype(int)
    out = out.sort_values("priority").drop_duplicates(keys, keep="last").drop(columns="priority")
    # Averages are genuine arithmetic means, not midpoints of high and low.
    out["date"] = out["date"].dt.strftime("%Y-%m-%d")
    out = out.sort_values(keys).reset_index(drop=True)
    assert not out.duplicated(keys).any()
    assert (out.price_php_per_kg > 0).all()
    return out

def main():
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    OUT.mkdir(exist_ok=True)
    links = index_links()
    if not links:
        raise RuntimeError("No PDF links found on the SRA archive page (website layout may have changed).")
    LOG.info("Found %d distinct report links", len(links))
    records, audits = [], []
    with cf.ThreadPoolExecutor(max_workers=5) as executor:
        future_links = {executor.submit(parse_file, link): link for link in links}
        for i, future in enumerate(cf.as_completed(future_links), 1):
            url, title = future_links[future]
            try:
                rows, warnings = future.result()
                records.extend(rows)
                audits.append(dict(source_url=url, source_title=title, rows=len(rows) // 12,
                                   status="parsed" if rows else "unparsed", notes="; ".join(warnings)))
            except Exception as exc:
                audits.append(dict(source_url=url, source_title=title, rows=0,
                                   status="error", notes=str(exc)[:500]))
            if i % 50 == 0:
                LOG.info("Processed %d/%d documents", i, len(links))
    audits = pd.DataFrame(audits).sort_values("source_title")
    audits.to_csv(OUT / "metro_manila_pdf_audit.csv", index=False)
    if not records:
        raise RuntimeError("All documents failed extraction; inspect metro_manila_pdf_audit.csv")
    panel = aggregate(records)
    # Manually verified full final crop-year table; supersedes faulty text extraction.
    verified = pd.read_csv(OUT / "metro_manila_verified_2022_2023.csv", keep_default_na=False)
    panel = pd.concat([panel.loc[~panel.date.between("2022-09-01", "2023-08-01")], verified], ignore_index=True)
    panel = panel.sort_values(["date", "price_level", "retail_channel", "sugar_type", "statistic"])

    panel.to_csv(OUT / "metro_manila_prices_monthly.csv", index=False, float_format="%.6f")
    # Research-ready averages only; channel remains separate (no unweighted market pooling).
    avg = panel.loc[panel.statistic == "average", [
        "date", "price_level", "retail_channel", "sugar_type",
        "price_php_per_kg", "aggregation", "observations", "source_urls"]]
    avg.to_csv(OUT / "metro_manila_monthly_averages.csv", index=False, float_format="%.6f")
    LOG.info("Monthly rows: %d; average rows: %d; PDFs parsed: %d/%d; range %s to %s",
             len(panel), len(avg), (audits.status == "parsed").sum(), len(audits),
             panel.date.min(), panel.date.max())
    if (audits.status != "parsed").any():
        LOG.warning("Some PDFs were not extracted; see metro_manila_pdf_audit.csv. No missing data were imputed.")

if __name__ == "__main__":
    main()
