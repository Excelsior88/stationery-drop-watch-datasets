# November 2026 Restock Dataset (Monthly Restock Report, Issue #1)

Part of [Stationery Drop Watch — Open Restock Datasets](../README.md). This folder, `2026-11/`, holds the data behind [Issue #1 of the Monthly Restock Report](https://stationerydropwatch.com/reports/2026-11/). Each monthly report gets its own folder named `YYYY-MM`.

Publisher: Stationery Drop Watch LLC
Source report: [November 2026 Restock Report, Issue #1](https://stationerydropwatch.com/reports/2026-11/)
Terms & data license: [stationerydropwatch.com/terms/](https://stationerydropwatch.com/terms/)
Period covered: November 1-30, 2026 (UTC calendar month)
Report data as of: Dec 23, 2026. Event log re-fetched for this package: Dec 27, 2026, 9:25 PM ET (2,047 events, Oct 26 to Dec 28, 2026 UTC).

## Overview

Stationery Drop Watch checks public product pages at authorized stationery shops about every 30 minutes and logs every status change. This package turns Issue #1 of the Monthly Restock Report into machine-readable tables: the report's summary figures, and the 350 November 2026 status-change events behind them.

Every figure in the summary files was checked against the live report and recomputed from the public event log on Dec 27, 2026. The November slice of the log holds exactly 350 status changes, 110 of them restocks, matching the report.

## Key findings (verified)

- The checker logged **350 status changes** in November, **110 of them restocks**. **94** of those restocks could be followed until they sold out again (restock-to-sellout cycles), across **43 listings**.
- The median time in stock was **2.75 hours**. A few long cycles pull the average up to 27.6 hours, so the report uses the median.
- Cumulative sellout speed across the 94 cycles: **33 cycles (35.1%)** sold out within 1 hour, **57 (60.6%)** within 4 hours, and **76 (80.9%)** within 24 hours.
- Official brand stores: **64 cycles**, median **1.95 h**, 40.6% gone within 1 hour, 92.2% within 24 hours. Independent shops (combined): **30 cycles**, median **20.11 h**, 23.3% gone within 1 hour, 56.7% within 24 hours.
- By category: Hobonichi Weeks & Weeks Mega, 71 restocks, 62 cycles, median 1.5 h, 43.5% gone within 1 hour. Hobonichi covers, 17 restocks, 15 cycles, median 3.5 h, 33.3%. Dot grid journals, 17 restocks, 11 cycles, median 15.5 h, 0% (none of the 11 cycles sold out within an hour). Hobonichi HON (5 restocks, 5 cycles) and Hobonichi books & calendars (0 restocks, 1 cycle) had too few cycles to report.
- Fastest typical sellout: **Weeks · tanakadaisuke: Starlight**, median about 30 minutes across 7 cycles, fastest sellout under 30 minutes. By restock count, the Snufkin Weeks led with 14, followed by the At the Table and Graph Plaid Weeks with 11 each.

## Files

| File | Rows | Description |
| --- | --- | --- |
| `sdw-restock-summary-2026-11.csv` | 57 data rows | Tidy (long-format) summary tables from Issue #1 |
| `sdw-restock-summary-2026-11.json` | 1 object | The same summary tables, nested, with provenance and notes |
| `sdw-restock-events-2026-11.csv` | 350 data rows | Every November 2026 status-change event in the public log (110 restocks) |
| `sdw-nov-2026-sellout-speed.png` | image, 1600x900 | Two-panel chart: cumulative sellout speed, and median time in stock by store group and category |

### `sdw-restock-summary-2026-11.csv`

| Column | Definition |
| --- | --- |
| `table` | Which report table the row comes from: `overall`, `sellout_speed`, `store_groups`, `categories`, `fastest_products`, `restock_count_leaders` |
| `metric` | What is measured, e.g. `median_time_in_stock`, `share_sold_out`, `gone_within_1_hour`, `restocks`, `cycles` |
| `group` | The row's subject: `all`, a threshold (`1 hour or less`), a store group, a category, or a product |
| `value` | Numeric value. Blank when the report says "too few cycles to report" |
| `unit` | `events`, `restocks`, `cycles`, `listings`, `hours`, or `percent` |
| `n` | Sample size behind the value, where the report gives one |
| `n_unit` | Unit of `n` (`cycles`) |
| `reported_as` | The report's own wording where it differs from the numeric value (e.g. `30 min`, `under 30 min`, `too few cycles to report`) |

The JSON file uses the keys `overall`, `sellout_speed_cumulative`, `store_groups`, `categories`, `fastest_products_min_3_cycles`, `top_fastest_sellout_item`, `restock_count_leaders`, and `notes`, plus provenance fields (`source_report`, `terms_url`, `report_data_as_of`).

### `sdw-restock-events-2026-11.csv`

One row per status change whose timestamp falls in November 2026 by UTC date, sorted by time. 350 rows, 110 with `is_restock = true`.

| Column | Definition |
| --- | --- |
| `event_at_utc` | Time the check detected the change, ISO 8601 with UTC offset, copied from `at` |
| `store_label` | Anonymous store label. Official brand stores are `Official Store 1`, `Official Store 2`, and so on. Independent shops are `Indie Retailer 1`, `Indie Retailer 2`, and so on. Within each `store_group`, labels are numbered by descending November event count. Ties are broken by the earliest November event time, then by an internal identifier that is not published. The numbering does not follow shop names, and the same label is not guaranteed to mean the same shop in a later month. |
| `store_group` | `official_brand_store` if the shop is run by the brand itself, otherwise `independent_shop`. |
| `product_label` | Product name as recorded in the log, copied from `label` |
| `category` | Derived report category: Hobonichi Weeks & Weeks Mega, Hobonichi covers, Dot grid journals, Hobonichi HON, or Hobonichi books & calendars. Derived from Stationery Drop Watch's product catalog classification, matched by product listing |
| `status_from` | Status before the change: `in_stock`, `sold_out`, `preorder`, or `coming_soon` |
| `status_to` | Status after the change, same values |
| `is_restock` | `true` when `status_to` is `in_stock` (the report's definition of a restock), otherwise `false` |

Shop names, shop identifiers, and product URLs are omitted so individual stores are not named. Product URLs are omitted because they identify the shop's domain. The file has no personal data.

## Methodology

From the report's "How we measured" section:

- Stationery Drop Watch checks public product pages at authorized stationery shops about every 30 minutes.
- A **restock** is a change to in stock. A **cycle** ends at the next change away from in stock on the same listing, timed at the check that detected it.
- Times are accurate to within about ±30 minutes, and brief in-stock periods between checks can be missed. Cycles detected less than 30 minutes apart are reported as "under 30 minutes".
- The tracker records whether a listing could be bought, not how many units were available or sold.
- Period: November 1-30, 2026 (UTC calendar month). Sample: 94 completed restock-to-sellout cycles across 43 listings.
- The report covers the Hobonichi and dot grid journal log; limited-edition inks are logged separately.
- Official brand stores and independent shops are reported separately or as groups; individual independent shops are not ranked.

How the 94 cycles were reproduced from the public log for this package: a completed cycle is a change to `in_stock` followed, on the same listing, by the next change whose `status_from` is `in_stock`. The 94 November cycles are the completed cycles whose **sellout was detected in November 2026 (UTC)**. One of them began on Oct 26, 2026. This reproduces every speed figure in the report.

## Caveats

- **Coverage:** Early-November checks were less frequent, and most November events were recorded from Nov 10-30 (338 of 350). Until Nov 3 the checker ran hourly, and many of those runs were missed.
- **Removed events:** 72 historical November events were later removed from the public log when certain product lines were taken down, delisted items were retired, or shops became link-only. The report's figures come from the live public log as fetched on Dec 23, 2026; older copies may show different counts.
- **Cycle timing across months:** Counting by restock month instead gives different results. Of the 110 restocks detected in November, 93 sold out in November, 10 sold out in December, and 7 had no later sellout in the log as fetched. Those 10 December sellouts are not part of the 94 November cycles, and the 1 cycle that began in October is.
- **Anonymized stores:** Individual shops are not named. The events file uses `Official Store N` for official brand stores and `Indie Retailer N` for independent shops, and it does not include shop identifiers or product URLs. `store_group` still separates official brand stores from independent shops.
- **Product mix:** The store groups carry different product mixes, so the comparison is between groups, not identical items. Independent shops are shown only as a group, never ranked against each other.
- **Scope:** Every November change in the log was a Hobonichi Techo 2027 item or a dot grid journal. The limited-edition ink log started Nov 22 and has too few November changes to report. Everyday notebooks and Field Notes tracking began in December.
- Nothing here predicts what any shop will restock next, or when.
- Stationery Drop Watch is independent and not affiliated with any brand or shop mentioned.

## Citation

> Stationery Drop Watch LLC. (2026). *November 2026 Restock Report: Sellout Speed* (Monthly Restock Report, Issue #1). https://stationerydropwatch.com/reports/2026-11/

Plain text:

```
Stationery Drop Watch LLC. (2026). November 2026 Restock Report: Sellout Speed (Monthly Restock Report, Issue #1). https://stationerydropwatch.com/reports/2026-11/
```

Chart credit line: `Source: Stationery Drop Watch (stationerydropwatch.com/reports/2026-11/) · Licensed CC BY 4.0`

## License

The data and chart in this folder are licensed by Stationery Drop Watch LLC under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).

You may share and adapt them for any purpose, including commercially, as long as you give appropriate credit to Stationery Drop Watch LLC, link to https://stationerydropwatch.com/reports/2026-11/ and to the license, and indicate if changes were made. Per [Stationery Drop Watch Terms](https://stationerydropwatch.com/terms/), CC BY 4.0 applies to these published monthly summary datasets and charts, not to live tracker feeds. See the repository [LICENSE](../LICENSE). Full license text: https://creativecommons.org/licenses/by/4.0/legalcode
