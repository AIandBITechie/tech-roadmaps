[A–Z](../README.md) · [Choose a route](../START.md) · Data & BI

# Qlik Sense

## A selection-aware sales comparison

**Start here**  
In the shared exercise, select West and Canceled. A measure overriding status to Paid but preserving venue should return 2,000 cents.

Start with a small sample. Name what each row means, the key that identifies it and the totals you expect before transforming anything.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/qlik-sense) · [View PDF](../docs/print/qlik-sense.pdf) · [Full-size diagram](../docs/charts/qlik-sense.svg)

![Qlik Sense flowchart with twelve modules and four checkpoints](../docs/charts/qlik-sense.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Draw associations between a venue table and sales lines. Use cards to mark selected, possible and excluded values.

- **Understand selections** — Selected · Possible · Excluded
- **Load tables** — Sales lines · Venues · Common key
- **Check associations** — Field names · Distinct keys · Row count

**Checkpoint** Can you predict which lines stay possible when West is selected?

### 2 · Intermediate

Compare a current-selection sum with one that overrides only the status field to Paid. Keep venue selection intact.

- **Build a sheet** — Dimension · Measure · Filter pane
- **Write expressions** — Sum · Count distinct · Master measure
- **Define a set** — Current selection · Status modifier · Literal value

**Checkpoint** Does selecting West and Canceled produce 600 actual and 2,000 paid cents?

### 3 · Advanced

Construct a matrix of date, venue and status choices. Predict results by hand and compare with a set expression or the paper equivalent.

- **Test interactions** — Alternate selections · Date filters · Zero values
- **Inspect the model** — Synthetic keys · Circular references · Join duplication
- **Reconcile metrics** — Selection matrix · Source control · Company total

**Checkpoint** Can a status override preserve venue and date filters?

### 4 · Expert

Inspect unintended shared field names and fan-out after a join. Reconcile the model with source totals and explain any legitimate differences.

- **Optimize reloads** — QVD staging · Incremental loads · Reload history
- **Manage visibility** — Section Access · Reduction field · Role testing
- **Govern releases** — Master items · App versions · Recovery

**Checkpoint** Can each permitted viewer reproduce the approved benchmark after reload?

## What to show

Keep the raw sample, one transformation and a reconciliation table. Explain the difference between missing data and zero.

## Check your understanding

A Paid benchmark changes when the user selects West. Is the expression broken?

<details>
<summary>Compare your reasoning</summary>

Overriding only status still respects venue. Decide whether the benchmark is Paid within West or Paid across the entire organization before clearing more selections.

</details>

## Read further

- [Qlik Help · set analysis](https://help.qlik.com/en-US/cloud-services/Subsystems/Hub/Content/Sense_Hub/ChartFunctions/SetAnalysis/set-analysis-expressions.htm)
- [Microsoft Learn · dimensional modeling](https://learn.microsoft.com/en-us/power-bi/guidance/star-schema)

**Continue with** [Power BI](power-bi.md) · [Try the sales lab](../lab/README.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
