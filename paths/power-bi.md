[A–Z](../README.md) · [Choose a route](../START.md) · Data & BI

# Power BI

## A revenue report whose total reconciles

**Start here**  
Use the shared sales exercise. East has 2 paid orders worth 2,000 cents and West has 1 worth 2,000. Each contributes 50% of paid revenue.

Start with a small sample. Name what each row means, the key that identifies it and the totals you expect before transforming anything.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/power-bi) · [View PDF](../docs/print/power-bi.pdf) · [Full-size diagram](../docs/charts/power-bi.svg)

![Power BI flowchart with twelve modules and four checkpoints](../docs/charts/power-bi.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Write the grain on paper. One order can span lines, so count distinct order IDs and sum line amounts separately.

- **Define the metric** — Business question · Order versus line grain · Paid and canceled rules · Control totals
- **Choose a connection** — Desktop and Service · CSV and SQL connectors · Import or DirectQuery · Direct Lake prerequisites
- **Inspect raw data** — Power Query types · Column profiling · Null and error handling · Duplicate keys

**Checkpoint** Can you distinguish revenue, order count and unique buyers before building a visual?

### 2 · Intermediate

Connect Venue to Sales with a single-direction relationship. Create a paid revenue measure and compare it with a hand calculation.

- **Shape the queries** — M steps and parameters · Merge versus append · Unpivot and group · Query folding
- **Build a star schema** — Facts and dimensions · Unique venue keys · Date table · One-way relationships
- **Write DAX measures** — SUM and DISTINCTCOUNT · Filter context · CALCULATE and VAR · DIVIDE and blanks

**Checkpoint** Do East and West each show 2,000 paid cents with South still visible?

### 3 · Advanced

Calculate each venue’s share by removing just the venue filter from the denominator. Add a date column for a second test and check date slices, blanks and a zero total.

- **Explain the totals** — Row context and SUMX · Context transition · REMOVEFILTERS · Time intelligence
- **Design the report** — Cards and matrices · Chart selection · Slicers and drillthrough · Bookmarks and tooltips
- **Test the experience** — Cross-filter behavior · Keyboard and alt text · Mobile layout · Performance Analyzer

**Checkpoint** Do date filters stay active when you remove only the venue filter for the denominator?

### 4 · Expert

Compare models with different numbers of distinct values. Record query timings and totals for two viewer roles. On paper, trace which rows each role can see.

- **Tune the model** — Column cardinality · Model size and timings · Incremental refresh · Aggregation tradeoffs
- **Control access** — Workspace roles · Row-level security · Object-level security · Viewer tests
- **Operate the release** — Apps and sharing · Gateway credentials · Refresh failure alerts · Deployment and rollback

**Checkpoint** Can you show two viewers the right totals and recover a failed refresh without broadening access?

## What to show

Keep the raw sample, one transformation and a reconciliation table. Explain the difference between missing data and zero.

## Check your understanding

Two venues show 4 and 3 distinct buyers, but the report total is 6. Is that wrong?

<details>
<summary>Compare your reasoning</summary>

One buyer can visit both venues. The total evaluates distinct IDs across the combined filter context. Summing displayed counts would count that buyer twice.

</details>

## Read further

- [Microsoft Learn · PL-300 skills and applied reporting objectives](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/pl-300)
- [Microsoft Learn · DAX filter context](https://learn.microsoft.com/en-us/dax/calculate-function-dax)
- [Microsoft Learn · dimensional modeling](https://learn.microsoft.com/en-us/power-bi/guidance/star-schema)
- [Microsoft Learn · DAX distinct counts](https://learn.microsoft.com/en-us/dax/distinctcount-function-dax)

**Continue with** [Microsoft Fabric](microsoft-fabric.md) · [Try the sales lab](../lab/README.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
