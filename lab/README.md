# The missing venue

[All roadmaps](../README.md) · [SQL](../paths/sql.md) · [Power BI](../paths/power-bi.md) · [Qlik Sense](../paths/qlik-sense.md) · [Python](../paths/python.md)

A fictional learning center has three venues. A manager wants to split staffing based on paid revenue. One query loses South. Another reports three buyers across the company. Can both mistakes be explained from the same six lines?

## 1. Work it out by hand

Use [the six lines](lines.csv) and [the venue list](venues.csv). One line is part of one order. Only Paid lines contribute to revenue. Count an order once even if it has several lines. Keep every venue. A buyer can use more than one venue.

Group the cards by venue, cross out canceled lines and circle each distinct order. Put the remaining buyer IDs in one company-wide set. Calculate shares using cents before rounding.

## 2. Check the implementation

From the repository root, run `python3 lab/check.py` using Python 3.9 or newer. Only standard-library modules are needed. The program loads fictional data into an in-memory SQLite database, runs [the query](report.sql), compares it with Python and tests two kinds of repeated input. It writes no database file.

<details>
<summary>Reveal the control totals and reasoning</summary>

| Venue | Paid orders | Distinct paid buyers | Paid cents | Share |
|---|---:|---:|---:|---:|
| East | 2 | 2 | 2,000 | 50% |
| South | 0 | 0 | 0 | 0% |
| West | 1 | 1 | 2,000 | 50% |
| **Company** | **3** | **2** | **4,000** | **100%** |

L1 and L2 share order O1. Buyer A appears in East and West. Count buyer IDs again at the total level. The venue list is the preserved side of the join, so South survives. Moving the status filter to WHERE would discard its unmatched row.

</details>

## 3. Translate the logic

For Power BI, name the tables Sales and Venue. Load cents as a whole number and connect Venue[venue] to Sales[venue] one-to-many with filters flowing to Sales. Use the dimension for row labels. Create these measures separately.

```dax
Paid cents = COALESCE(CALCULATE(SUM(Sales[cents]), Sales[status] = "Paid"), 0)

Paid orders = COALESCE(CALCULATE(DISTINCTCOUNT(Sales[order_id]), Sales[status] = "Paid"), 0)

Venue share = DIVIDE([Paid cents], CALCULATE([Paid cents], REMOVEFILTERS(Venue[venue])))
```

For Qlik Sense, associate the files only on venue. Compare `Sum(cents)` with `Sum({$<status={'Paid'}>} cents)`. Select West and Canceled. The ordinary sum should show 600 and the second should show 2,000. Check that the chart settings allow zero values when you want to see South.

You can trace both formula sets on paper using the included rows. The Python check covers Python and SQL. Product-specific formulas are practice examples to validate in your chosen tool.

## 4. Change one assumption

In a separate copy, move L4 to South. Predict which venue results change and which totals stay fixed. Update the expected rows in that copy, then rerun. For a harder test, add a second copy of L1 with a different amount. Resolve the conflict before publishing any totals.

[Reading credits](../CREDITS.md) · Microsoft Learn on filter context and distinct counts, Qlik Help on set analysis, Python CSV documentation and SQLite SELECT semantics.

**Mohith Reddy**
