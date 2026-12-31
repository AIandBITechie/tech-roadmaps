[A–Z](../README.md) · [Choose a route](../START.md) · Data & BI

# Data Analyst

## A fair comparison of two service queues

**Start here**  
Four completed waits are 2, 3, 5 and 6 minutes. A fifth visitor is still waiting at minute 30. Report both the four-minute median of completed waits and that open case.

Start with a small sample. Name what each row means, the key that identifies it and the totals you expect before transforming anything.

## Roadmap

### 1 · Beginner

Define waiting time as the interval from arrival to first service. Flag negative durations and missing end times.

### 2 · Intermediate

Plot counts, medians and upper percentiles by shift. Keep pending visits in a separate column.

### 3 · Advanced

Compare sites within shifts before comparing overall medians. Describe how differing workloads can reverse the apparent ranking.

### 4 · Expert

Publish a sensitivity analysis for unresolved visits. Give the decision maker a range and a short list of facts that could change your recommendation.

## What to show

Keep the raw sample, one transformation and a reconciliation table. Explain the difference between missing data and zero.

## Check your understanding

Why might dropping unfinished visits make a busy desk look fast?

<details>
<summary>Compare your reasoning</summary>

Long waits are more likely to be unfinished at cutoff. Report the pending count, wait so far and cutoff time. Follow the same arrival cohort to completion.

</details>

## Read further

- [NIST/SEMATECH · exploratory analysis](https://www.itl.nist.gov/div898/handbook/eda/eda.htm)
- [OpenIntro Statistics · David Diez, Mine Çetinkaya-Rundel and Christopher Barr](https://www.openintro.org/book/os/)

**Continue with** [BI Analyst](bi-analyst.md) · [Try the sales lab](../lab/README.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
