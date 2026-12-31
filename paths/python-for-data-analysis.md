[A–Z](../README.md) · [Choose a route](../START.md) · Data & BI

# Python for Data Analysis

## A merge that does not inflate sales

**Start here**  
Join three sales for venue A to two conflicting venue A records. Expect validation to stop before any inflated subtotal is published.

Start with a small sample. Name what each row means, the key that identifies it and the totals you expect before transforming anything.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/python-for-data-analysis) · [View PDF](../docs/print/python-for-data-analysis.pdf) · [Full-size diagram](../docs/charts/python-for-data-analysis.svg)

![Python for Data Analysis flowchart with twelve modules and four checkpoints](../docs/charts/python-for-data-analysis.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Inspect column types, missing keys and distinct IDs. Preserve leading zeroes in customer codes.

- **Read a frame** — CSV options · Column types · Shape
- **Check identifiers** — Leading zeros · Null count · Duplicates
- **Record controls** — Rows · Unique orders · Revenue

**Checkpoint** Do venue codes retain their original formatting?

### 2 · Intermediate

Join line items to one row per venue. Use merge validation for a many-to-one relationship and an indicator for missing matches.

- **Prepare keys** — Whitespace · Text case · Null policy
- **Join frames** — Left merge · Many-to-one · Indicator
- **Reconcile** — Matched rows · Unknown venue · Amount delta

**Checkpoint** Does a duplicate venue stop the merge before it changes revenue?

### 3 · Advanced

Introduce a duplicate dimension key and a null key on each side. Compare row counts and monetary totals before and after joining.

- **Inspect edge cases** — Null-to-null match · Repeated key · Suffixes
- **Validate totals** — GroupBy · Distinct count · Missing groups
- **Isolate rejects** — Ambiguous keys · Unmatched facts · Audit sample

**Checkpoint** Can you explain the six rows produced by three lines and two matches?

### 4 · Expert

Build a repeatable reconciliation report that quarantines ambiguous keys. Compare an in-memory merge with staged processing on larger inputs.

- **Control memory** — Column subset · Category dtype · Chunking
- **Compare execution** — DataFrame join · SQL staging · Runtime
- **Make it repeatable** — Schema test · Reconciliation check · Input snapshot

**Checkpoint** Can chunked processing reproduce a global distinct count without double counting?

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
