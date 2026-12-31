[A–Z](../README.md) · [Choose a route](../START.md) · Data & BI

# BI Analyst

## A cancellation dashboard two teams can agree on

**Start here**  
Tag bookings 1 and 2 as East, 3 through 10 as West. Cancel 2 and 9. Calculate both group rates and the total.

Start with a small sample. Name what each row means, the key that identifies it and the totals you expect before transforming anything.

## Roadmap

### 1 · Beginner

State the question and define one row. Decide whether the denominator counts bookings made or visits scheduled this month.

### 2 · Intermediate

Sketch a fact table and dimensions for date, venue and program. Reconcile five bookings with a manual tally.

### 3 · Advanced

Use a cohort view to keep a cancellation tied to its original booking. Explain how late changes alter a previously published month.

### 4 · Expert

Create a metric contract with an owner, refresh cutoff, exclusions and a restatement policy. Ask two readers to reproduce the same result.

## What to show

Keep the raw sample, one transformation and a reconciliation table. Explain the difference between missing data and zero.

## Check your understanding

One group canceled 1 of 2 bookings and another canceled 1 of 8. Is the total rate 31.25%?

<details>
<summary>Compare your reasoning</summary>

That is the unweighted mean of group percentages. Across bookings the numerator is 2 and the denominator is 10, so the overall rate is 20%.

</details>

## Read further

- [Microsoft Learn · dimensional modeling](https://learn.microsoft.com/en-us/power-bi/guidance/star-schema)
- [GOV.UK Service Manual · success measures](https://www.gov.uk/service-manual/measuring-success/how-to-set-performance-metrics-for-your-service)

**Continue with** [Power BI](power-bi.md) · [Try the sales lab](../lab/README.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
