# Stationery Drop Watch — Open Restock Datasets

Open data from the [Stationery Drop Watch Monthly Restock Report](https://stationerydropwatch.com/reports/), published by Stationery Drop Watch LLC.

Stationery Drop Watch ([stationerydropwatch.com](https://stationerydropwatch.com/)) is a free restock tracker. It usually checks public product pages at authorized stationery shops about every 30 minutes and records changes it observes. Each month, the Monthly Restock Report summarizes how quickly restocks sold out.

## Repository layout

Each monthly report has its own folder named by year and month:

```
.
├── README.md
├── LICENSE
├── verify_issue_1.py
└── 2026-11/                  November 2026 (Issue #1)
    ├── README.md             Findings, schema, methodology, caveats, citation
    ├── sdw-restock-summary-2026-11.csv
    ├── sdw-restock-summary-2026-11.json
    ├── sdw-restock-events-2026-11.csv
    ├── sdw-restock-prior-2026-11.csv
    ├── sdw-restock-cycles-2026-11.csv
    ├── release.json
    ├── sdw-nov-2026-cycles.svg
    └── sdw-nov-2026-sellout-speed.png
```

| Folder | Report | Contents |
| --- | --- | --- |
| [`2026-11/`](2026-11/) | [November 2026 Restock Report, Issue #1](https://stationerydropwatch.com/reports/2026-11/) | Summary tables (CSV and JSON), 350 status-change events (CSV), sellout-speed charts (SVG and PNG) |

## November 2026 highlights

- **110 restocks began in November.** They were among 350 status changes. The speed figures cover **94 cycles that ended in November across 43 listings**. Of these, 93 began in November and one began in October.
- The median time in stock was **2.75 hours**.
- **35.1%** of cycles (33 of 94) sold out within 1 hour, **60.6%** (57) within 4 hours, and **80.9%** (76) within 24 hours. Shares are cumulative.
- At official brand stores the median restock lasted **1.95 hours** (64 cycles). At independent shops, combined as one group, it lasted **20.11 hours** (30 cycles).
- By category, the median was **1.5 h** for Hobonichi Weeks & Weeks Mega, **3.5 h** for Hobonichi covers, and **15.5 h** for dot grid journals.
- The fastest typical sellout was Weeks · tanakadaisuke: Starlight, with a median of about 30 minutes across 7 cycles.

Run `python3 verify_issue_1.py` from the repository root to reproduce the median and verify the summary tables and the SVG chart offline. The original monthly events file remains unchanged.

See [`2026-11/README.md`](2026-11/README.md) for the full tables, column definitions, methodology, and caveats.

## Citation

Dataset:

```
Stationery Drop Watch LLC. (2026). Stationery Drop Watch — Open Restock Datasets: November 2026 (Monthly Restock Report, Issue #1). https://stationerydropwatch.com/reports/2026-11/
```

Source report:

```
Stationery Drop Watch LLC. (2026). November 2026 Restock Report: Sellout Speed (Monthly Restock Report, Issue #1). https://stationerydropwatch.com/reports/2026-11/
```

## License

The datasets and charts in this repository are licensed by Stationery Drop Watch LLC under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).

You may share and adapt them for any purpose, including commercially, as long as you give appropriate credit to Stationery Drop Watch LLC, link to the source report and to the license, and indicate if changes were made. Per [Stationery Drop Watch Terms](https://stationerydropwatch.com/terms/), CC BY 4.0 applies to published monthly summary datasets and charts, not to live tracker feeds. Full license text: https://creativecommons.org/licenses/by/4.0/legalcode

Stationery Drop Watch is independent and not affiliated with any brand or shop. The data omits store names and URLs. Matching products and times to the public tracker may identify shops.
