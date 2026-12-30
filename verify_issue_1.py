"""Rebuild the November cycle table and validate Issue 1 without network access."""
import csv
import hashlib
import io
import json
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from statistics import mean, median

ROOT = Path(__file__).resolve().parent / "2026-11"
EVENTS = "sdw-restock-events-2026-11.csv"
PRIOR = "sdw-restock-prior-2026-11.csv"
CYCLES = "sdw-restock-cycles-2026-11.csv"
SUMMARY = "sdw-restock-summary-2026-11"
POOLED = {
    "Storybook in Plum · dot grid": ("B5", "B6", "8x8"),
    "Songbird in Blue · dot grid": ("letter", "square"),
}
GROUPS = {"official_brand_store": "Official brand stores", "independent_shop": "Independent shops (combined)"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def report_label(label):
    for product, sizes in POOLED.items():
        if label in [product.replace("· dot grid", f"· {size} dot grid") for size in sizes]:
            return product
    return label


def derive(events, prior):
    starts = {}
    cycles = []
    previous = None
    seen = set()
    for row in prior + events:
        stamp = row["event_at_utc"]
        when = datetime.fromisoformat(stamp)
        require(when.tzinfo == timezone.utc and (previous is None or previous <= when), stamp)
        previous = when
        key = (row["store_label"], row["product_label"])
        require((key, stamp) not in seen, f"duplicate {key} at {stamp}")
        seen.add((key, stamp))
        before, after = row["status_from"], row["status_to"]
        require(before != after and row["is_restock"] == str(after == "in_stock").lower(), stamp)
        if key in starts:
            start, first = starts.pop(key)
            require(before == "in_stock" and after == "sold_out", f"bad exit at {stamp}")
            require(all(first[k] == row[k] for k in ("category", "store_group")), "group drift")
            cycles.append(dict(
                store_label=key[0], product_label=key[1], store_group=row["store_group"],
                category=row["category"], reporting_product=report_label(key[1]),
                start_utc=first["event_at_utc"], end_utc=stamp,
                elapsed_seconds=int((when - start).total_seconds())))
        if after == "in_stock":
            starts[key] = (when, row)
    return cycles


def cycle_csv(cycles):
    stream = io.StringIO()
    w = csv.DictWriter(stream, fieldnames=cycles[0], lineterminator="\n")
    w.writeheader()
    w.writerows(cycles)
    return stream.getvalue()


CHART = "sdw-nov-2026-cycles.svg"


def chart(rows):
    """Plot the checked summary values on explicit scales, in a single narrow column."""
    from html import escape
    data = {(r["table"], r["metric"], r["group"]): r for r in rows}
    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="424" height="728" viewBox="0 0 424 728" '
        'role="img" aria-labelledby="title desc">',
        '<title id="title">Sellout speed for cycles ending in November 2026</title>',
        '<desc id="desc">Cumulative shares and median times between stock observations. '
        'The accompanying CSV gives the underlying numbers.</desc>',
        '<rect width="424" height="728" rx="14" fill="#fffcf6"/>',
        '<g font-family="Arial, sans-serif" fill="#292733" font-size="17">',
    ]

    def label(x, y, text, size=17, weight=400, anchor="start"):
        lines.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
                     f'text-anchor="{anchor}">{escape(text)}</text>')

    def bar(y, name, record, scale, unit, color):
        width = 372 * float(record["value"]) / scale
        label(26, y, name)
        label(398, y, record["value"] + unit, weight=700, anchor="end")
        for length, fill in [(372, "#e9e6de"), (width, color)]:
            lines.append(f'<rect x="26" y="{y+9}" width="{length:.2f}" height="10" rx="5" fill="{fill}"/>')

    label(26, 36, "STATIONERY DROP WATCH    /    NOV 2026", 14, 700)
    label(26, 75, "How fast did restocks sell out?", 24, 700)
    label(26, 103, "94 cycles ended in November. One began", 17)
    label(26, 125, "in October. Median time in stock was 2.75 h.", 17)
    label(26, 166, "Share sold out", 20, 700)
    label(398, 166, "0 to 100%", 16, 400, "end")
    for i, h in enumerate((1, 4, 24)):
        window = "1 hour" if h == 1 else f"{h} hours"
        row = data["sellout_speed", "share_sold_out", window + " or less"]
        bar(198 + 50*i, f'Within {window} ({row["qualifying_cycles"]} of {row["n"]})', row, 100, "%", "#a0432f")
    label(26, 360, "Median time in stock", 20, 700)
    label(398, 360, "0 to 24 h", 16, 400, "end")
    comparisons = [
        ("store_groups", "Official brand stores", "Official stores"),
        ("store_groups", "Independent shops (combined)", "Independent shops"),
        ("categories", "Hobonichi Weeks & Weeks Mega", "Weeks & Weeks Mega"),
        ("categories", "Hobonichi covers", "Hobonichi covers"),
        ("categories", "Dot grid journals", "Dot grid journals"),
    ]
    for i, (table, key, name) in enumerate(comparisons):
        row = data[table, "median_time_in_stock", key]
        bar(392 + 50*i, f'{name} ({row["n"]} cycles)', row, 24, " h", "#226653")
    label(26, 655, "Times measure gaps between checks. Brief", 16)
    label(26, 677, "restocks may go unseen. Shares overlap.", 16)
    label(26, 707, "Monthly Restock Report   /   Issue 1   /   CC BY 4.0", 14, 700)
    return "\n".join(lines + ["</g>", "</svg>", ""])


def verify():
    manifest = json.loads((ROOT / "release.json").read_text())
    for name in (EVENTS, PRIOR):
        digest = hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
        require(digest == manifest["sha256"][name], f"changed input {name}")
    events, prior = read(EVENTS), read(PRIOR)
    require(len(events) == 350 and all(e["event_at_utc"].startswith("2026-11-") for e in events), EVENTS)
    require(len(prior) == 1 and prior[0]["event_at_utc"].startswith("2026-10-"), PRIOR)
    cycles = derive(events, prior)
    require((ROOT / CYCLES).read_text() == cycle_csv(cycles), "cycle table differs from inputs")
    entries = [e for e in events if e["status_to"] == "in_stock"]
    comparison = [e for e in events if e["status_from"] in {"sold_out", "coming_soon"}
                  and e["status_to"] in {"in_stock", "preorder"}]
    require(len(comparison) == 106, "comparison series")
    require(sum(c["start_utc"].startswith("2026-11") for c in cycles) == 93, "start month")
    summary = json.loads((ROOT / (SUMMARY + ".json")).read_text())
    overall = summary["overall"]
    require(len({(e["store_label"], e["product_label"]) for e in events})
            == overall["listings_with_november_changes"], "listing count")
    require(len({e["store_label"] for e in events}) == overall["shops_with_november_changes"], "shop count")
    require(summary["cohort"] == {
        "rule": manifest["restock_rule"], "selected_by": manifest["cycles"],
        "started_in_november": 93, "started_in_october": 1,
    }, "cohort metadata")
    rows = read(SUMMARY + ".csv")
    csv_values = {(r["table"], r["metric"], r["group"]): r for r in rows}
    require(len(csv_values) == len(rows) == 57, "summary keys")

    def check(table, metric, group, value, n=None, count=None):
        key = table, metric, group
        row = csv_values.pop(key)
        require((float(row["value"]) if row["value"] else None) == value, str(key))
        require(row["n"] == (str(n) if n is not None else ""), f"denominator {key}")
        require(row["qualifying_cycles"] == (str(count) if count is not None else ""), f"count {key}")

    secs = [c["elapsed_seconds"] for c in cycles]
    expected = {
        "status_changes": len(events), "restocks_detected": len(entries),
        "restock_to_sellout_cycles": len(cycles),
        "listings_in_cycles": len({(c["store_label"], c["product_label"]) for c in cycles}),
        "median_time_in_stock_hours": round(median(secs) / 3600, 2),
        "mean_time_in_stock_hours": round(mean(secs) / 3600, 1),
        "status_changes_nov_10_to_30": sum(e["event_at_utc"] >= "2026-11-10" for e in events),
    }
    for k, v in expected.items():
        require(summary["overall"][k] == v, k)
        check("overall", k.removesuffix("_hours"), "all", v)
    require(len(cycles) == 94 and len(entries) == 110, "unexpected cohort")
    for speed in summary["sellout_speed_cumulative"]:
        limit = int(speed["threshold"].split()[0]) * 3600
        count = sum(s <= limit for s in secs)
        share = round(count * 100 / len(secs), 1)
        require((speed["cycles"], speed["share_of_94_pct"]) == (count, share), speed["threshold"])
        check("sellout_speed", "share_sold_out", speed["threshold"], share, len(secs), count)
    for table in ("categories", "store_groups"):
        for row in summary[table]:
            name = row.get("category") or row["group"]
            times = [c["elapsed_seconds"] for c in cycles
                     if (c["category"] if table == "categories" else GROUPS[c["store_group"]]) == name]
            n = len(times)
            require(row["cycles"] == n, name)
            if table == "categories":
                starts = sum(e["category"] == name for e in entries)
                require(row["restocks"] == starts, name)
                check(table, "restocks", name, starts)
                check(table, "cycles", name, n)
            hours = row["median_time_in_stock_hours"]
            if hours is not None:
                require(hours == round(median(times) / 3600, 1 if table == "categories" else 2), name)
            check(table, "median_time_in_stock", name, hours, n)
            for h in ([1, 24] if table == "store_groups" else [1]):
                metric = "gone_within_1_hour" if h == 1 else "gone_within_24_hours"
                share = row[metric + "_pct"]
                if share is not None:
                    require(share == round(100 * sum(t <= h * 3600 for t in times) / n, 1), name)
                check(table, metric, name, share, n)
    by_product = defaultdict(list)
    for c in cycles:
        by_product[c["reporting_product"]].append(c["elapsed_seconds"])
    ranked = summary["fastest_products_min_3_cycles"]
    require({p for p in by_product if len(by_product[p]) >= 3} == {r["product"] for r in ranked}, "ranked products")
    for row in ranked:
        name = row["product"]
        times = by_product[name]
        require(row["cycles"] == len(times) and row["fastest_sellout_seconds"] == min(times), name)
        for metric, exact in (("median_time_in_stock", median(times)), ("fastest_sellout", min(times))):
            hours = row[metric + "_hours"]
            require(hours == round(exact / 3600, 2), name)
            check("fastest_products", metric, name, hours, len(times))
    require(ranked[0] == summary["top_fastest_sellout_item"], "fastest product")
    require(ranked == sorted(ranked, key=lambda item: median(by_product[item["product"]])), "ranking order")
    counts = Counter(e["product_label"] for e in entries)
    for row in summary["restock_count_leaders"]:
        require(row["restocks"] == counts[row["product"]], row["product"])
        check("restock_count_leaders", "restocks", row["product"], row["restocks"])
    require(not csv_values, "unchecked summary metrics")
    require((ROOT / CHART).read_text(encoding="utf-8") == chart(rows), "chart differs from summary")
    print(f"{len(entries)} starts, {len(cycles)} completed cycles, median {median(secs)/3600:.2f} hours, {len(rows)} summary rows verified")


if __name__ == "__main__":
    verify()
