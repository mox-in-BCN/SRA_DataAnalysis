URC–RHI impact evaluation
================

- [Executive summary](#executive-summary)
- [Transaction and competition
  questions](#transaction-and-competition-questions)
- [Sugar production, trading and market
  scope](#sugar-production-trading-and-market-scope)
- [Empirical framework](#empirical-framework)
- [Event study and identification](#event-study-and-identification)
- [Average post-closing difference](#average-post-closing-difference)
- [Supply conditions and comparison-mill
  sensitivity](#supply-conditions-and-comparison-mill-sensitivity)
- [World sugar prices and domestic price
  movements](#world-sugar-prices-and-domestic-price-movements)
- [Output, cane throughput and operating
  performance](#output-cane-throughput-and-operating-performance)
- [Conclusions and implications for merger
  review](#conclusions-and-implications-for-merger-review)
- [Annex. Mill coverage on Negros](#annex-mill-coverage-on-negros)
- [Sources and reproducibility](#sources-and-reproducibility)

## Executive summary

Universal Robina Corporation (URC) acquired Roxas Holdings, Inc. (RHI)
assets in La Carlota City in September 2020. This study compares La
Carlota’s Class B warehouse raw-sugar price and operating outcomes with
those of nine non-URC mills in Negros Occidental and Negros Oriental.
The monthly price panel spans September 2018 to August 2025. The
baseline excludes June–September 2020, when market participants may have
responded to the announcement before closing.

La Carlota’s warehouse price was **0.87% higher relative to the
comparison mills** after closing (95% CI 0.40% to 1.35%). Estimates that
allow La Carlota to respond differently to world sugar prices range from
0.76% to 0.84%. The estimate falls to 0.36% on the sample with lagged
cane-supply data before either supply measure is added. The relative
price gap had already widened before closing, which limits attribution
to the acquisition. The much larger 2022–2023 price surge was also
observed at the comparison mills.

Annual capacity utilization increased **13.51 percentage points relative
to the change at comparison mills** (95% CI 7.49 to 19.54). La Carlota’s
utilization data end in 2022. The results describe early changes in how
intensively the mill used rated capacity. Assessing milling costs and
planter returns would require additional evidence.

## Transaction and competition questions

URC purchased assets supporting the sugar mill of Central Azucarera de
la Carlota and the ethanol business of Roxol Bioenergy, along with RHI’s
interest in Najalin Agri-Ventures. This was an asset transaction
involving several activities. La Carlota is the directly acquired
milling operation observed in the SRA panel. The acquisition closed on
30 September 2020. The first full month under the new ownership was
October. [URC transaction
announcement](https://urc-assets.s3.ap-southeast-1.amazonaws.com/urc/uploads/downloadables/2020/06/Press%20Release%20entitled%20URC%20to%20purchase%20RHI%20assets.pdf)
· [URC closing
disclosure](https://www.urc.com.ph/uploads/downloadables/2021/04/URC%202021%20Definitive%20Information%20Statement.pdf)

An earlier proposed URC acquisition of RHI’s Central Azucarera Don Pedro
assets in Batangas was prohibited in February 2019. In Negros, the
clearance assessment considered the competing mills available to
planters, their ability to accept additional cane, and suppliers serving
national wholesale sugar buyers. The two decisions concern different
assets and different competitive alternatives. The earlier decision
matters empirically because it could have affected conduct or
expectations before the La Carlota closing. [2019 PCC
decision](https://www.phcc.gov.ph/resource-details/commission-decision-no-03-m-021-2019-in-the-matter-of-the-proposed-acquisition-by-universal-robina-corporation-urc-of-assets-of-central-azucarera-don-pedro-inc-cadpi-and-roxas-holdings-inc-rhi)
· [2020 clearance announcement](https://www.pna.gov.ph/articles/1114695)

| Date                        | Institutional event                                                  | Use in the analysis                                                      |
|-----------------------------|----------------------------------------------------------------------|--------------------------------------------------------------------------|
| September 2018–January 2019 | First five months with target prices, before the earlier prohibition | Early reference for trend and phase tests                                |
| February 2019               | Decision on the Batangas proposal                                    | Exclude this boundary month from the phase model                         |
| March 2019–February 2020    | Interval after prohibition and before reported board approval        | Test whether a relative gap had appeared before planning                 |
| March–May 2020              | Reported board approval and early pandemic disruption                | Estimate a separate planning-period gap                                  |
| June–September 2020         | Announcement, clearance and closing                                  | Exclude from estimation for all mills as a potential anticipation window |
| October 2020–January 2021   | First four full months following closing                             | Distinguish immediate integration from later observations                |
| February 2021–August 2025   | Stable post-closing window used in the paper                         | Compare with both the conventional and early baselines                   |

## Sugar production, trading and market scope

A planter delivers cane to a mill, which crushes it to produce raw sugar
and molasses. Cane deteriorates after harvest. Haulage distance,
collection points, milling schedules, recovery and available grinding
capacity all affect the return from switching mills. Transloading
stations can extend a mill’s reach across a district boundary. Where the
planter and mill divide the sugar produced, the planter’s net return
also depends on the sharing ratio, delivery incentives and transport
costs.

Raw sugar can be stored and traded after milling. A *quedan* is a
warehouse receipt representing title to sugar. Trading the receipt can
transfer ownership ahead of physical withdrawal or shipment. Under the
SRA allocation system, Class B designates sugar for the domestic market.
The observed warehouse price therefore captures a different stage of the
chain from milling terms and retail sales. Production and shipments
follow the milling season, while sugar orders can alter domestic
availability through allocations or authorized imports. The study
follows September–August crop years for descriptive comparisons. [SRA
crop-year allocation
order](https://www.sra.gov.ph/view_file/sugar_order/N4vAH8P9eOlxTO1) ·
[SRA import
order](https://www.sra.gov.ph/view_file/sugar_order/wOWFllnf9FyWQJQ)

| Economic question                                                              | Scope used in the study                         | Evidence and limitation                                                                                                                                                       |
|--------------------------------------------------------------------------------|-------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Could a planter switch cane deliveries if milling terms worsened?              | Sugarcane milling services on Negros Island     | Rival capacity, seasonal schedules, transloading and transport costs determine feasible alternatives. Warehouse prices alone cannot measure these terms.                      |
| Could a buyer switch suppliers of standard raw sugar?                          | Wholesale standard raw sugar in the Philippines | Storage, interisland shipment and receipt trading connect mills to buyers beyond Negros. Washed or premium sugar involves additional processing and may serve different uses. |
| Did La Carlota’s observed warehouse price change relative to comparable mills? | La Carlota and nine Negros comparison mills     | Neighbouring mills share supply and seasonal conditions. A local control group is an estimation choice within a wider trading market.                                         |

Changes in local capacity, disruptions from Typhoon Odette in December
2021, input and fuel costs, the peso exchange rate and import policy all
provide competing explanations for movements in domestic prices. The
sharp rise during crop year 2022–23 motivates a within-month comparison
and the separate world-price checks. Common month effects absorb shared
shocks. A shock with greater local impact at La Carlota can still
confound the estimated relative change. The paper also draws on miller
interviews about sharing and delivery incentives. The workbooks do not
contain interview records or a monthly series of these terms, so the
quantitative conclusions below are confined to the outcomes actually
observed. [USDA 2022 sugar market
report](https://apps.fas.usda.gov/newgainapi/api/Report/DownloadReportByFileName?fileName=Sugar+Semi-annual_Manila_Philippines_RP2022-0052.pdf)

## Empirical framework

### Treatment, outcome and counterfactual

Did La Carlota’s Class B warehouse price change after URC acquired the
milling assets on 30 September 2020, relative to what comparable mills
experienced? The outcome is the reported price of domestic raw sugar in
pesos per 50-kg bag (LKg). A change in this price alone cannot establish
how milling fees, planters’ net receipts, or retail sugar prices
changed.

The preferred comparison uses seven mills in Negros Occidental (First
Farmers, Hawaiian-Philippine, Victorias, Lopez, Sagay, BISCOM and OPTION
MPC) and two in Negros Oriental (Bais and HDJ Bayawan). These mills
share the island’s milling season and regional supply conditions. A
causal interpretation requires parallel trends outside the excluded
window and limited spillovers to comparison mills.

### Anticipation window

The baseline allows for **anticipation effects**, meaning that market
participants may change conduct before the acquisition legally closes.
Once the deal was publicly announced in June 2020, expectations of the
transfer could have affected pricing, sales or cane deliveries. We
therefore exclude June–September 2020 symmetrically for La Carlota and
all comparison mills. The pre-period ends in May 2020 and the
post-period starts in October 2020, the first full month after closing.
This is a limited-anticipation assumption with a four-month window.
[Callaway and Sant’Anna
(2021)](https://doi.org/10.1016/j.jeconom.2020.12.001)

The SRA extract supplied for this study contains no La Carlota warehouse
prices for those four months. Since the design excludes them on economic
grounds, estimating the pre-announcement versus post-closing contrast
does not require imputing those prices. The study cannot measure
anticipation directly during the gap. Expectations could also have
shifted before June, given the reported board approval in March. The
planning-period estimate, the March–September exclusion and the
earlier-reference specifications address that possibility, with the
usual caveat that other events can also change the relative price.

### Data and price coverage

The SRA workbook supplies one monthly average for each observed mill and
month. The analysis uses `classB_newPrice_ave` on the **Consolidated as
of 22Sep2026** sheet. It retains positive prices, leaves unreported
months missing, and gives each reporting mill-month equal weight. All
windows use calendar months. September–August crop years are used only
for the descriptive table.

| Group                 | Period              | Potential | Observed |     Mean |     SD |
|:----------------------|:--------------------|----------:|---------:|---------:|-------:|
| La Carlota            | Before October 2020 |        21 |       16 | 1,506.52 |  60.12 |
| La Carlota            | October 2020 onward |        59 |       41 | 2,382.58 | 627.67 |
| Nine comparison mills | Before October 2020 |       189 |      140 | 1,536.59 |  61.20 |
| Nine comparison mills | October 2020 onward |       531 |      392 | 2,429.84 | 617.21 |

Price coverage and dispersion (PHP per LKg)

Of 800 potential observations, 589 have a price. The pre/post means pool
observed mill-months. Changes in those means reflect both market-wide
price movements and differences in which mills report.

| Crop year | La Carlota | Nine controls | Gap (%) |
|:----------|-----------:|--------------:|--------:|
| 2018–2019 |      1,530 |         1,561 |    -1.9 |
| 2019–2020 |      1,483 |         1,513 |    -2.0 |
| 2020–2021 |      1,548 |         1,585 |    -2.3 |
| 2021–2022 |      1,970 |         1,990 |    -1.0 |
| 2022–2023 |      3,225 |         3,261 |    -1.1 |
| 2023–2024 |      2,594 |         2,593 |     0.0 |
| 2024–2025 |      2,706 |         2,734 |    -1.0 |

Crop-year mean Class B prices and La Carlota’s percentage gap

<div class="figure" style="text-align: center">

<img src="figures/urc_rhi/local-figure-1.png" alt="Class B warehouse prices. Points mark observed monthly means. Gaps indicate missing prices or the excluded June–September 2020 window."  />
<p class="caption">
Class B warehouse prices. Points mark observed monthly means. Gaps
indicate missing prices or the excluded June–September 2020 window.
</p>

</div>

Both groups experienced a sharp increase in 2022–23. Month-year fixed
effects allow every calendar month its own common price shock. The
regression asks whether La Carlota’s position relative to the controls
changed within those market conditions.

## Event study and identification

With October 2020 as event month zero, estimate
$$\log P_{it}=\alpha_i+\lambda_t+\sum_{k\ne-5}\beta_k\,LC_i\,1(t-t_0=k)+\epsilon_{it}.$$
The omitted month, May 2020 ($k=-5$), is the last observed La Carlota
price before closing. The plotted window runs from 25 months before to
24 months after October 2020. Missing point estimates represent months
without identifying variation. The bars are pointwise 95% confidence
intervals, clustered by mill district. The preferred comparison has nine
districts and one treated mill, so the intervals and tests warrant
caution.

<div class="figure" style="text-align: center">

<img src="figures/urc_rhi/event-study-1.png" alt="La Carlota’s relative log price against nine Negros comparison mills. The vertical line marks October 2020."  />
<p class="caption">
La Carlota’s relative log price against nine Negros comparison mills.
The vertical line marks October 2020.
</p>

</div>

In April 2020, the relative log-price difference from May was -0.039.
Planning for the acquisition and the early pandemic overlap this period.
June–September is excluded from the event study. The path compares
prices before the public announcement and after closing.

| Diagnostic                                   | Estimate | p-value |
|:---------------------------------------------|---------:|--------:|
| Joint monthly differences, F(4, 7)           |   0.3967 |   0.806 |
| Differential linear trend (log points/month) |  -0.0017 |   0.728 |

Pre-prohibition checks, September 2018–January 2019

The joint test compares the four monthly gaps with September 2018. The
linear test asks whether the gap drifted over the same five months. This
short window provides limited power to detect divergence and does not
cover the subsequent strategic and planning periods.

## Average post-closing difference

The main model is
$\log P_{it}=\alpha_i+\lambda_t+\beta(LC_i\times Post_t)+\epsilon_{it}$,
where $Post_t$ begins in October 2020. The relative percentage change is
$100[\exp(\beta)-1]$. All price regressions use mill and calendar
month-year fixed effects, district-clustered inference and recursive
removal of fixed-effect singletons.

| Specification                                 |   Beta |     SE | Change (%) | Lower 95% (%) | Upper 95% (%) | p-value |   N |
|:----------------------------------------------|-------:|-------:|-----------:|--------------:|--------------:|--------:|----:|
| Preferred nine controls                       | 0.0087 | 0.0020 |       0.87 |          0.40 |          1.35 |   0.003 | 587 |
| Nine controls, exclude March–September 2020   | 0.0077 | 0.0027 |       0.77 |          0.15 |          1.40 |   0.021 | 558 |
| Nine controls, stable post from February 2021 | 0.0083 | 0.0022 |       0.83 |          0.32 |          1.35 |   0.006 | 551 |
| Nine controls, early pre vs stable post       | 0.0195 | 0.0052 |       1.97 |          0.77 |          3.19 |   0.005 | 435 |

Post-closing and alternative timing estimates

The preferred estimate is **0.87%** (district-clustered $p=$ 0.003) on
587 observations. Starting the post-period in February 2021 omits the
first four full months of integration. The early-versus-stable
comparison also captures any relative movement between early 2019 and
closing.

| Phase                                 | La Carlota price months | Relative difference (%) |
|:--------------------------------------|------------------------:|------------------------:|
| Strategic, March 2019–February 2020   |                       7 |                    2.08 |
| Planning, March–May 2020              |                       3 |                    0.72 |
| Transition, October 2020–January 2021 |                       4 |                    2.43 |
| Stable, February 2021 onward          |                      37 |                    1.98 |

Percentage gap relative to September 2018–January 2019. February 2019 is
excluded.

The strategic-period gap was already 2.08% above its early reference,
compared with 1.98% in the stable post period. The phase model excludes
the anticipation window. The timing evidence limits how much of the
later gap can be attributed to closing.

## Supply conditions and comparison-mill sensitivity

The supply specification is
$$\log P_{it}=\alpha_i+\lambda_t+\beta(LC_i\times Post_t)+\gamma Z_{i,y(t)-1}+\epsilon_{it},$$
where $Z$ is log harvested area, log cane production, or both for the
preceding calendar year. Take the first available annual supply value
within each mill and **calendar year** of the preferred sample. Join
that value to the following calendar year before taking logs. This
construction preserves the first year’s missing lag and prevents a
missing year from being skipped. Compare all four models on the same
rows with both lagged measures present.

| Specification                 |   Beta |     SE | Change (%) | Lower 95% (%) | Upper 95% (%) | p-value |   N |
|:------------------------------|-------:|-------:|-----------:|--------------:|--------------:|--------:|----:|
| Same rows, no supply controls | 0.0036 | 0.0013 |       0.36 |          0.06 |          0.66 |   0.024 | 456 |
| Lagged harvested area         | 0.0033 | 0.0013 |       0.33 |          0.03 |          0.64 |   0.034 | 456 |
| Lagged cane production        | 0.0012 | 0.0018 |       0.12 |         -0.30 |          0.53 |   0.530 | 456 |
| Both supply measures          | 0.0016 | 0.0018 |       0.16 |         -0.27 |          0.58 |   0.408 | 456 |

Sensitivity to lagged cane supply

The estimate moves from 0.87% in the full sample to 0.36% on the
supply-data rows before a control is added. Relative to this matched
baseline, the area and cane specifications yield 0.33% and 0.12%.
Coverage accounts for part of the difference from the headline estimate.
Later lagged supply outcomes could themselves reflect earlier
post-closing decisions.

| Specification       |   Beta |     SE | Change (%) | Lower 95% (%) | Upper 95% (%) | p-value |   N |
|:--------------------|-------:|-------:|-----------:|--------------:|--------------:|--------:|----:|
| First Farmers       | 0.0078 | 0.0023 |       0.79 |          0.25 |          1.33 |   0.011 | 521 |
| Hawaiian-Philippine | 0.0100 | 0.0019 |       1.00 |          0.55 |          1.46 |   0.001 | 527 |
| Victorias           | 0.0092 | 0.0023 |       0.92 |          0.37 |          1.48 |   0.006 | 519 |
| Lopez               | 0.0093 | 0.0021 |       0.94 |          0.44 |          1.44 |   0.003 | 521 |
| Sagay               | 0.0079 | 0.0021 |       0.79 |          0.30 |          1.28 |   0.006 | 522 |
| BISCOM              | 0.0091 | 0.0024 |       0.91 |          0.35 |          1.48 |   0.006 | 530 |
| Bais                | 0.0081 | 0.0020 |       0.81 |          0.32 |          1.30 |   0.006 | 538 |
| HDJ Bayawan         | 0.0082 | 0.0021 |       0.83 |          0.34 |          1.32 |   0.005 | 540 |
| OPTION MPC          | 0.0087 | 0.0022 |       0.88 |          0.36 |          1.40 |   0.004 | 527 |

Closing-date estimate after omitting the named comparison mill

The leave-one-out estimates range from 0.79% to 1.00%. The table shows
how sensitive the estimate is to removing each mill. These checks
address dependence on the choice of a particular mill. Spillovers shared
by several nearby mills remain possible.

## World sugar prices and domestic price movements

The international benchmark is the IMF’s **Sugar No. 11, World** series
distributed by FRED (PSUGAISAUSDM). Its `Monthly` sheet reports nominal
US cents per pound. SRA quotes nominal Philippine pesos per LKg.
Percentage changes and indices compare movements in each series’ own
currency. Differences can therefore reflect exchange-rate movements as
well as domestic supply, policy and the different products and pricing
points.

### Calendar alignment and regional averages

The **URC-Negros average** gives equal weight to reporting URC mills on
Negros each month. SONEDCO and URSUMCO are included throughout the study
window. La Carlota enters in October 2020, the first full month after
the acquisition closed. Tolong exits in January 2021, the month URC
disclosed that it executed the sale. The benchmark can move as ownership
and reporting coverage change. [URC 2022 Definitive Information
Statement](https://www.urc.com.ph/uploads/downloadables/2022/04/URC%202022%20Definitive%20Information%20Statement.pdf#page=153)

Use calendar month as the join key. A month with one world quote retains
that value. If the source contains multiple dated quotes in a month,
take the arithmetic mean of its available positive daily values before
calculating a change. The audit reports how often aggregation was
necessary. A missing month stays missing. For domestic benchmarks, first
give each mill one monthly price and then average across reporting
mills. **Negros** includes the 13 sampled mills on Negros, including La
Carlota. The paper’s mill directory places OPTION MPC in Sagay City,
Negros Occidental, consistent with its SAGAY_DANAO district in the
workbook. Both this report and the exploratory notebook use the mill
locations in `03_data/mill_regions.csv`. **Philippines** includes every
reporting mill in the panel, including Negros. These are descriptive,
overlapping averages weighted equally across mills. The regression
continues to use individual mill prices and the nine comparison mills
defined above.

| Calendar months | With world price | With multiple quotes | With no quote |
|----------------:|-----------------:|---------------------:|--------------:|
|              84 |               84 |                    0 |             0 |

World price coverage within the study window

| series             | Months with price | Consecutive changes | Min reporting mills¹ | Max reporting mills¹ |
|:-------------------|------------------:|--------------------:|---------------------:|---------------------:|
| World No. 11       |                84 |                  83 |                   NA |                   NA |
| La Carlota         |                57 |                  50 |                    1 |                    1 |
| Negros average     |                75 |                  70 |                    1 |                   13 |
| Philippine average |                75 |                  70 |                    1 |                   27 |
| URC-Negros average |                64 |                  57 |                    1 |                    3 |

Benchmark coverage. ¹Among months with a price. Mill counts apply to
domestic series.

<div class="figure" style="text-align: center">

<img src="figures/urc_rhi/world-growth-1.png" alt="World No. 11 monthly price change, measured in the benchmark’s original currency."  />
<p class="caption">
World No. 11 monthly price change, measured in the benchmark’s original
currency.
</p>

</div>

<div class="figure" style="text-align: center">

<img src="figures/urc_rhi/comparative-growth-1.png" alt="Month-on-month price changes on a common percentage scale. Missing current or previous months have no point."  />
<p class="caption">
Month-on-month price changes on a common percentage scale. Missing
current or previous months have no point.
</p>

</div>

<div class="figure" style="text-align: center">

<img src="figures/urc_rhi/comparative-index-1.png" alt="Cumulative movement from the first common observed month. La Carlota enters the URC-Negros average in October 2020."  />
<p class="caption">
Cumulative movement from the first common observed month. La Carlota
enters the URC-Negros average in October 2020.
</p>

</div>

The index shows how far each price has moved from the common base when
reporting resumes. During the 2022–23 crop year, La Carlota reached an
index of **215**. Across those same La Carlota reporting months, the
world index peaked at **228**. These are peaks over a common set of
months and may occur on different dates. Monthly percentage changes
require an observed price in two consecutive months. Regional averages
can also change when the set of reporting mills changes. The regional
and ownership-group series are descriptive.

### Does differential exposure to world prices explain the closing-date estimate?

A common world-price series is perfectly collinear with calendar
month-year fixed effects. To preserve the original comparison, allow La
Carlota’s sensitivity to the world benchmark to differ from that of the
local controls:

$$\log P_{it}=\alpha_i+\lambda_t+\beta (LC_i\times Post_t)+\theta(LC_i\times\log W_t)+\epsilon_{it}.$$

The level specification permits a persistent differential elasticity. A
second specification interacts the La Carlota indicator with the
**current and previous month’s log change** in world prices. This allows
short-run adjustment without imposing a persistent relationship in
levels. The world series is completed to a continuous calendar
**before** the lags are formed. Both adjusted models are compared with
an unadjusted model on identical rows. The models assume a stable
differential exposure over the period and cannot isolate import policy
or exchange-rate pass-through.

| Specification                                 |   Beta |     SE | Change (%) | Lower 95% (%) | Upper 95% (%) | p-value |   N |
|:----------------------------------------------|-------:|-------:|-----------:|--------------:|--------------:|--------:|----:|
| Matched rows, no world interaction            | 0.0087 | 0.0020 |       0.87 |          0.40 |          1.35 |   0.003 | 587 |
| Differential log world price                  | 0.0076 | 0.0021 |       0.76 |          0.27 |          1.26 |   0.007 | 587 |
| Differential current and lagged world changes | 0.0084 | 0.0021 |       0.84 |          0.36 |          1.33 |   0.004 | 587 |

Relative post-closing price difference, same world-data observations

| Specification             |    Beta |     SE | p-value |
|:--------------------------|--------:|-------:|--------:|
| Log world price           |  0.0024 | 0.0027 |   0.400 |
| Current world log change  | -0.0245 | 0.0091 |   0.027 |
| Previous world log change |  0.0279 | 0.0094 |   0.018 |

La Carlota’s additional log-price sensitivity relative to controls

On the common world-data sample ($N=$ 587), the baseline estimate is
**0.87%**. Allowing differential sensitivity to the world price level
yields **0.76%** ($p=$ 0.007). Allowing differential responses to
current and lagged price changes yields **0.84%** ($p=$ 0.004). The
corresponding shifts from the matched baseline are -0.11 and -0.03
percentage points.

## Output, cane throughput and operating performance

The price comparison cannot distinguish a change in market power from a
change in costs. To examine possible mechanisms, compare La Carlota’s
raw sugar output and tons of cane milled with the same nine controls,
followed by annual utilization and recovery. Keeping the directly
acquired mill as the treated unit answers the study’s operating
question. A portfolio indicator would instead combine La Carlota with
mills that were already under URC ownership. Operating outcomes may
themselves respond to the transaction, so the headline price equation
excludes contemporaneous production and utilization.

| Outcome                                  |  Estimate |     Lower |     Upper | p-value |   N |
|:-----------------------------------------|----------:|----------:|----------:|--------:|----:|
| Raw sugar (metric tons/month)            |   -645.15 | -2,136.54 |    846.25 |   0.348 | 724 |
| Cane milled (metric tons/month)          | 10,917.31 | -5,470.32 | 27,304.95 |   0.163 | 783 |
| Capacity utilization (percentage points) |     13.51 |      7.49 |     19.54 |   0.001 |  40 |
| Sugar recovery (workbook scale, points)  |      2.42 |      0.06 |      4.78 |   0.046 |  40 |

Post-closing differences in original units, with 95% district-clustered
intervals

The monthly estimates compare levels, including zero-output months, and
use all available physical observations outside the anticipation window,
independently of price coverage. La Carlota’s estimated relative change
was -645 metric tons of raw sugar and 10,917 metric tons of cane per
month. The annual models collapse repeated records to one mill-year,
omit the mixed-ownership year 2020 and start the post period in 2021.
The last observed utilization year for La Carlota is 2022. Changes in
output or recovery could reflect cane availability, weather, reporting,
operating schedules or mill improvements. La Carlota’s annual
utilization difference was 13.51 percentage points above the controls’
change. Utilization also depends on rated capacity, so a higher
utilization rate alone cannot establish improved technical efficiency.
The annual comparisons rest on only 40 mill-years for utilization, with
the same few districts as the price analysis. None of these measures
directly identifies marginal cost or planter welfare.

## Conclusions and implications for merger review

La Carlota’s Class B warehouse raw-sugar price was **0.87% higher
relative to nine non-URC mills on Negros** after closing. The estimated
difference remains positive across the alternative timing,
leave-one-out, and world-price checks, and is smaller on the sample with
lagged cane-supply data. The phase estimates place La Carlota’s relative
price gap 2.08% above its September 2018–January 2019 level before
closing and 1.98% above that level in the stable post-closing period.
This earlier movement limits attribution to the acquisition. The much
larger 2022–2023 price surge was visible across the comparison mills.

La Carlota’s annual capacity utilization rose **13.51 percentage points
relative to the change at comparison mills**. The estimate uses 40
mill-years, and La Carlota’s utilization data end in 2022. Sugar
recovery also increased in the annual comparison, while the monthly
estimates for cane milled and raw-sugar output are imprecise. Whether
higher utilization translated into lower milling costs or better returns
for planters remains open.

For future sugar-milling reviews, the Commission should assess whether
rival mills can absorb diverted cane **during peak milling weeks**,
taking into account haulage costs, downtime, access to transloading
stations, and delivery terms. Annual utilization describes use of rated
capacity over the year, while weekly throughput and delivery records can
show whether spare capacity is available when planters need it.

The Commission should also work with the SRA to preserve mill-level
records on prices, throughput, capacity, recovery, and planter terms
from before announcement through several milling seasons after closing.
These records would help assess whether wholesale pricing remained
constrained and whether planters retained viable milling alternatives.

## Annex. Mill coverage on Negros

The regional benchmark uses every reporting mill on the island. The
following table shows which mills identify each comparison and how much
directly observed price support each one supplies. Price months are
counted before fixed-effect singleton removal.

| mill          | district     | role                  | Pre-closing prices | Post-closing prices |
|:--------------|:-------------|:----------------------|-------------------:|--------------------:|
| BAIS          | BAIS_URSUMCO | Preferred control     |                 13 |                  36 |
| BISCOM        | BISCOM       | Preferred control     |                 16 |                  41 |
| FIRST_FARMERS | FF/BACMUR    | Preferred control     |                 18 |                  47 |
| HAWAIIAN_PH   | HPCO         | Preferred control     |                 17 |                  43 |
| HDJ_BAYAWAN   | BAYAWAN      | Preferred control     |                  7 |                  39 |
| LA_CARLOTA    | LA_CARLOTA   | Treated mill          |                 16 |                  41 |
| LOPEZ         | LOPEZ        | Preferred control     |                 17 |                  47 |
| OPTION_MPC    | SAGAY_DANAO  | Preferred control     |                 15 |                  45 |
| SAGAY         | SAGAY_DANAO  | Preferred control     |                 19 |                  46 |
| TOLONG        | TOLONG       | Regional average only |                 14 |                  28 |
| URC_SONEDCO   | SONEDCO      | Regional average only |                 16 |                  43 |
| URC_URSUMCO   | BAIS_URSUMCO | Regional average only |                 11 |                  36 |
| VICTORIAS     | VICTORIAS    | Preferred control     |                 18 |                  48 |

Negros mills in the consolidated price workbook

## Sources and reproducibility

The research design follows the treated-versus-comparison approach in
Ashenfelter and Hosken (2010), *The Effect of Mergers on Consumer
Prices: Evidence from Five Mergers on the Enforcement Margin*. The
Philippine application follows the October 2026 study’s Sections IV–V
and adds the world-price and operating-performance analyses. [Journal
article](https://doi.org/10.1086/605092)

The consolidated SRA workbook supplies the domestic empirical series.
The IMF Primary Commodity Prices series, distributed through FRED,
supplies the monthly world benchmark. The regional notebook uses the
earlier combined mill file in `02_output`; its relative levels are
descriptive and cover its own data period. The price models in this
study use the consolidated workbook in `03_data`. [World Sugar No. 11
series and units](https://fred.stlouisfed.org/series/PSUGAISAUSDM)

### Render the study

The GitHub study and the HTML report are generated from [the R Markdown
source](La_Carlota_impact_replication.Rmd). Run the following from the
repository root to regenerate both editions.

``` r
rmarkdown::render("La_Carlota_impact_replication.Rmd", output_format = "html_document")
rmarkdown::render("La_Carlota_impact_replication.Rmd", output_format = "github_document",
                  output_file = "README.md")
```

The analysis reads the two checked-in workbooks and the mill-region
crosswalk and runs offline with R, Pandoc and the packages loaded above,
plus `knitr` and `rmarkdown`. Input file checksums and package versions
identify the data and software used for this run.

| File                                               | MD5                              |
|:---------------------------------------------------|:---------------------------------|
| Sugar price data_consolidated_as of 24Sep2026.xlsx | 4da786da8f5f592b0161e35965a1812e |
| PSUGAISAUSDM.xlsx                                  | 64425f07225c9e282204f7bf690b2e1e |
| mill_regions.csv                                   | b96caceed8d88419939b0c8c858a24aa |

Input files

    ## R version 4.5.0 (2025-04-11)
    ## Platform: x86_64-pc-linux-gnu
    ## Running under: Debian GNU/Linux 13 (trixie)
    ## 
    ## Matrix products: default
    ## BLAS:   /usr/lib/x86_64-linux-gnu/blas/libblas.so.3.12.1 
    ## LAPACK: /usr/lib/x86_64-linux-gnu/lapack/liblapack.so.3.12.1;  LAPACK version 3.12.0
    ## 
    ## locale:
    ##  [1] LC_CTYPE=C.UTF-8       LC_NUMERIC=C           LC_TIME=C.UTF-8       
    ##  [4] LC_COLLATE=C.UTF-8     LC_MONETARY=C.UTF-8    LC_MESSAGES=C.UTF-8   
    ##  [7] LC_PAPER=C.UTF-8       LC_NAME=C              LC_ADDRESS=C          
    ## [10] LC_TELEPHONE=C         LC_MEASUREMENT=C.UTF-8 LC_IDENTIFICATION=C   
    ## 
    ## time zone: Asia/Manila
    ## tzcode source: system (glibc)
    ## 
    ## attached base packages:
    ## [1] stats     graphics  grDevices utils     datasets  methods   base     
    ## 
    ## other attached packages:
    ## [1] fixest_0.14.2 ggplot2_3.5.1 tidyr_1.3.1   dplyr_1.1.4   readxl_1.4.5 
    ## 
    ## loaded via a namespace (and not attached):
    ##  [1] gtable_0.3.6        jsonlite_1.9.1      compiler_4.5.0     
    ##  [4] Rcpp_1.0.14         tidyselect_1.2.1    jquerylib_0.1.4    
    ##  [7] scales_1.3.0        yaml_2.3.10         fastmap_1.2.0      
    ## [10] lattice_0.22-7      R6_2.6.1            labeling_0.4.3     
    ## [13] generics_0.1.3      Formula_1.2-5       knitr_1.50         
    ## [16] tibble_3.2.1        munsell_0.5.1       bslib_0.9.0        
    ## [19] pillar_1.10.1       rlang_1.1.5         cachem_1.1.0       
    ## [22] xfun_0.51           stringmagic_1.3.0   sass_0.4.9         
    ## [25] cli_3.6.4           withr_3.0.2         magrittr_2.0.3     
    ## [28] digest_0.6.37       grid_4.5.0          sandwich_3.1-1     
    ## [31] nlme_3.1-168        lifecycle_1.0.4     vctrs_0.6.5        
    ## [34] evaluate_1.0.3      glue_1.8.0          farver_2.1.2       
    ## [37] numDeriv_2016.8-1.1 cellranger_1.1.0    zoo_1.8-14         
    ## [40] colorspace_2.1-1    dreamerr_1.5.0      rmarkdown_2.29     
    ## [43] purrr_1.0.4         tools_4.5.0         pkgconfig_2.0.3    
    ## [46] htmltools_0.5.8.1
