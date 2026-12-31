[A–Z](../README.md) · [Choose a route](../START.md) · Data & BI

# BI Analyst

## A cancellation dashboard two teams can agree on

**Start here**  
Tag bookings 1 and 2 as East, 3 through 10 as West. Cancel 2 and 9. Calculate both group rates and the total.

Start with a small sample. Name what each row means, the key that identifies it and the totals you expect before transforming anything.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/bi-analyst) · [View PDF](../docs/print/bi-analyst.pdf) · [Full-size diagram](../docs/charts/bi-analyst.svg)

![BI Analyst flowchart with twelve modules and four checkpoints](../docs/charts/bi-analyst.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

State the question and define one row. Decide whether the denominator counts bookings made or visits scheduled this month.

- **Clarify the decision** — Audience · Reporting period · Action
- **Define a metric** — Numerator · Denominator · Exclusions
- **Choose the grain** — Booking · Visit · Person

**Checkpoint** Can two readers agree which bookings count?

### 2 · Intermediate

Sketch a fact table and dimensions for date, venue and program. Reconcile five bookings with a manual tally.

- **Build dimensions** — Date · Venue · Program
- **Shape facts** — Booking ID · Status date · Cancellation flag
- **Reconcile totals** — Group count · Distinct booking · Weighted rate

**Checkpoint** Can you explain the 20% company rate by hand?

### 3 · Advanced

Use a cohort view to keep a cancellation tied to its original booking. Explain how late changes alter a previously published month.

- **Align cohorts** — Booking month · Visit month · Change date
- **Design the report** — KPI cards · Trend view · Drilldown
- **Validate segments** — Low volume · Missing venues · Late updates

**Checkpoint** Does changing visit month leave the intended cohort clear?

### 4 · Expert

Create a metric contract with an owner, refresh cutoff, exclusions and a restatement policy. Ask two readers to reproduce the same result.

- **Govern definitions** — Business owner · Metric dictionary · Version
- **Plan refresh** — Data cutoff · Quality rule · Restatement
- **Test adoption** — Decision log · Reader task · Feedback

**Checkpoint** Can another analyst reproduce last month’s published result?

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
