# Metro Manila price-monitoring data

Source: https://www.sra.gov.ph/industryUpdate/metroManilaPrices

`scripts/scrape_metro_manila_prices.py` downloads the available archive reports and writes:
* `metro_manila_prices_monthly.csv` — per month, price level, channel, sugar type and statistic, including audit metadata.
* `metro_manila_monthly_averages.csv` — tidy monthly average series for figures.
* `metro_manila_pdf_audit.csv` — audit of individual PDF parsing coverage.
* `metro_manila_negros_comparison_monthly.csv` — created by `Metro_Manila_Sugar_Prices_EDA.ipynb` after running it.

**Unit normalization:** SRA wholesale per 50-kg bag / 50 = PHP/kg. Retail figures are PHP/kg in the originals. Negros `classB_newPrice_ave` warehouse quotations are likewise / 50.

**Aggregation:** When a month has a published monthly average, use the last final crop-year report where available; otherwise use the last reported monthly summary. For a month without a summary, use the arithmetic mean over unique weekly observation dates, using the most recently posted revision for each date. The published monthly average may be based on underlying samples unavailable to us. Never treat report snapshots as independent weekly observations.

**Groups:** fixed, retrospective URC cohort = LA_CARLOTA, URC_SONEDCO, URC_URSUMCO; non-URC Negros = other Negros mills, and Negros overall = all reporting Negros mills. These are descriptive cohorts and should not be interpreted as ownership at every historical date. La Carlota is shown separately.

**Limits:** Archive links may include images/scanned PDFs or older layouts; inspect `metro_manila_pdf_audit.csv`, and manually validate parsing before substantive inference. Warehouse versus wholesale is not identical price stage. The CSVs and notebook are not causal estimates.

To run: `pip install requests beautifulsoup4 pdfplumber pandas matplotlib openpyxl jupyter` then `python scripts/scrape_metro_manila_prices.py` and launch `Metro_Manila_Sugar_Prices_EDA.ipynb`. The workflow refreshes on pushes to the scraper and on the first day of each month.
