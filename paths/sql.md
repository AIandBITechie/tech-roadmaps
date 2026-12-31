[A–Z](../README.md) · [Choose a route](../START.md) · Data & BI

# SQL

## A venue report that keeps locations with no sales

**Start here**  
Start with East, West and South. Only East and West have orders. Demand three output rows with a zero for South.

Start with a small sample. Name what each row means, the key that identifies it and the totals you expect before transforming anything.

## Roadmap

### 1 · Beginner

Identify the grain of orders, lines and venues. Write a SELECT using explicit columns and a stable sort order.

### 2 · Intermediate

Aggregate paid line amounts by venue. Start from the venue list and left join totals so empty venues remain visible.

### 3 · Advanced

Contrast filtering the right side in ON and WHERE. Add a window rank with a stated policy for ties and an independent control total.

### 4 · Expert

Reconcile order counts and line revenue across a second one-to-many join. Pre-aggregate each child and compare execution plans on larger samples.

## What to show

Keep the raw sample, one transformation and a reconciliation table. Explain the difference between missing data and zero.

## Check your understanding

Why did a venue with no orders disappear after adding WHERE orders.status = 'Paid'?

<details>
<summary>Compare your reasoning</summary>

The unmatched row has null order fields. The comparison does not pass the filter. Put that condition in the join or prefilter the right side before joining.

</details>

## Read further

- [PostgreSQL Global Development Group · SQL tutorial](https://www.postgresql.org/docs/current/tutorial-sql.html)
- [SQLite contributors · SELECT semantics](https://www.sqlite.org/lang_select.html)
- [PostgreSQL Global Development Group · query plans](https://www.postgresql.org/docs/current/using-explain.html)

**Continue with** [PostgreSQL](postgresql.md) · [Try the sales lab](../lab/README.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
