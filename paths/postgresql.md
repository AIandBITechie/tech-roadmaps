[A–Z](../README.md) · [Choose a route](../START.md) · Data & BI

# PostgreSQL

## A slow recent-orders report

**Start here**  
Compare a customer with 3 orders and one with 30,000. Keep the same five-row output limit and note whether estimated selectivity changes the plan.

Start with a small sample. Name what each row means, the key that identifies it and the totals you expect before transforming anything.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/postgresql) · [View PDF](../docs/print/postgresql.pdf) · [Full-size diagram](../docs/charts/postgresql.svg)

![PostgreSQL flowchart with twelve modules and four checkpoints](../docs/charts/postgresql.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Define a table with customer ID, order time and amount. Write a query for one customer’s five newest orders.

- **Model orders** — Column types · Primary key · Customer reference
- **Write the query** — Filter · Order by · Limit
- **Choose test data** — Rare customer · Frequent customer · Ties

**Checkpoint** Can you return the same five newest orders when dates tie?

### 2 · Intermediate

Read EXPLAIN from the scans upward. Mark the estimated rows and which node supplies the requested order.

- **Read EXPLAIN** — Scan node · Estimated rows · Cost
- **Try an index** — Column order · Descending time · ID tie-breaker
- **Compare plans** — Sequential scan · Index scan · Sort

**Checkpoint** Can you explain where the requested order comes from?

### 3 · Advanced

On disposable data, compare a compound index with a sequential scan for frequent and rare customers. Use EXPLAIN ANALYZE only for a safe read.

- **Measure safely** — Read-only query · EXPLAIN ANALYZE · Buffers
- **Check estimates** — Statistics · Skew · Actual rows
- **Vary inputs** — Small table · High volume · Selective filter

**Checkpoint** Do you know why the planner may prefer a scan for one customer?

### 4 · Expert

Vary data skew, refresh statistics and compare estimated with actual rows. Include write overhead before recommending the index.

- **Assess write cost** — Index size · Insert overhead · Maintenance
- **Inspect runtime** — Cache effects · Lock waits · Latency distribution
- **Decide on rollout** — Representative load · Regression check · Removal plan

**Checkpoint** Can you defend the index using both write and read measurements?

## What to show

Keep the raw sample, one transformation and a reconciliation table. Explain the difference between missing data and zero.

## Check your understanding

Is a sequential scan always a regression?

<details>
<summary>Compare your reasoning</summary>

A small table or a filter matching most rows can make scanning cheaper. Check actual work across representative parameters and distinguish planner costs from elapsed milliseconds.

</details>

## Read further

- [PostgreSQL Global Development Group · query plans](https://www.postgresql.org/docs/current/using-explain.html)
- [PostgreSQL Global Development Group · SQL tutorial](https://www.postgresql.org/docs/current/tutorial-sql.html)

**Continue with** [Backend](backend.md) · [Try the sales lab](../lab/README.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
