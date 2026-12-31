[A–Z](../README.md) · [Choose a route](../START.md) · Data & BI

# Python for Data Analysis

## A merge that does not inflate sales

**Start here**  
Join three sales for venue A to two conflicting venue A records. Expect validation to stop before any inflated subtotal is published.

Start with a small sample. Name what each row means, the key that identifies it and the totals you expect before transforming anything.

## Roadmap

### 1 · Beginner

Inspect column types, missing keys and distinct IDs. Preserve leading zeroes in customer codes.

### 2 · Intermediate

Join line items to one row per venue. Use merge validation for a many-to-one relationship and an indicator for missing matches.

### 3 · Advanced

Introduce a duplicate dimension key and a null key on each side. Compare row counts and monetary totals before and after joining.

### 4 · Expert

Build a repeatable reconciliation report that quarantines ambiguous keys. Compare an in-memory merge with staged processing on larger inputs.

## What to show

Keep the raw sample, one transformation and a reconciliation table. Explain the difference between missing data and zero.

## Check your understanding

The left table contains three lines for A and the right contains two rows for A. How many matching rows result?

<details>
<summary>Compare your reasoning</summary>

Each left row matches both right rows, producing six. Validate key uniqueness before merging and choose a deliberate rule for the conflicting dimension records.

</details>

## Read further

- [pandas developers · merge validation](https://pandas.pydata.org/docs/reference/api/pandas.merge.html)
- [Python documentation contributors · tutorial](https://docs.python.org/3/tutorial/)

**Continue with** [Data Analyst](data-analyst.md) · [Try the sales lab](../lab/README.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
