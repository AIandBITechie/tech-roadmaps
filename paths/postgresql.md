[A–Z](../README.md) · [Choose a route](../START.md) · Data & BI

# PostgreSQL

## A slow recent-orders report

**Start here**  
Compare a customer with 3 orders and one with 30,000. Keep the same five-row output limit and note whether estimated selectivity changes the plan.

Start with a small sample. Name what each row means, the key that identifies it and the totals you expect before transforming anything.

## Roadmap

### 1 · Beginner

Define a table with customer ID, order time and amount. Write a query for one customer’s five newest orders.

### 2 · Intermediate

Read EXPLAIN from the scans upward. Mark the estimated rows and which node supplies the requested order.

### 3 · Advanced

On disposable data, compare a compound index with a sequential scan for frequent and rare customers. Use EXPLAIN ANALYZE only for a safe read.

### 4 · Expert

Vary data skew, refresh statistics and compare estimated with actual rows. Include write overhead before recommending the index.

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
