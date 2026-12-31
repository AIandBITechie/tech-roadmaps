[A–Z](../README.md) · [Choose a route](../START.md) · Data & BI

# Qlik Sense

## A selection-aware sales comparison

**Start here**  
In the shared exercise, select West and Canceled. A measure overriding status to Paid but preserving venue should return 2,000 cents.

Start with a small sample. Name what each row means, the key that identifies it and the totals you expect before transforming anything.

## Roadmap

### 1 · Beginner

Draw associations between a venue table and sales lines. Use cards to mark selected, possible and excluded values.

### 2 · Intermediate

Compare a current-selection sum with one that overrides only the status field to Paid. Keep venue selection intact.

### 3 · Advanced

Construct a matrix of date, venue and status choices. Predict results by hand and compare with a set expression or the paper equivalent.

### 4 · Expert

Inspect unintended shared field names and fan-out after a join. Reconcile the model with source totals and explain any legitimate differences.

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
