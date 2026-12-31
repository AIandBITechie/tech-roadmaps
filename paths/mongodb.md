[A–Z](../README.md) · [Choose a route](../START.md) · Data & BI

# MongoDB

## A book catalog with evolving author profiles

**Start here**  
One book has two authors and 5,000 reviews. Draw the smallest document that can render a search result without reading every review.

Start with a small sample. Name what each row means, the key that identifies it and the totals you expect before transforming anything.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/mongodb) · [View PDF](../docs/print/mongodb.pdf) · [Full-size diagram](../docs/charts/mongodb.svg)

![MongoDB flowchart with twelve modules and four checkpoints](../docs/charts/mongodb.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

List which screens need a book, a summary and a full author biography. Draw the data read together.

- **Inventory reads** — Book card · Author page · Review list
- **Describe documents** — Fields · Arrays · Object IDs
- **Choose identity** — Book ID · Author ID · Review ID

**Checkpoint** Can the search card render without all 5,000 reviews?

### 2 · Intermediate

Embed a short publication snapshot and reference the author by ID for current details. Explain which facts can go stale.

- **Model relationships** — Embedded snapshot · Reference · Bounded array
- **Write queries** — Filters · Projection · Sort
- **Validate shape** — Required fields · Types · Defaults

**Checkpoint** Can a biography change without rewriting every book?

### 3 · Advanced

Simulate a frequently changing profile and a title with many reviews. Move unbounded histories to a separate collection.

- **Control growth** — Separate reviews · Pagination · Size estimate
- **Improve reads** — Compound index · Explain plan · Selectivity
- **Protect updates** — Atomic document · Version field · Conflict check

**Checkpoint** Can a popular title gain reviews without unbounded growth of the book record?

### 4 · Expert

Compare read counts, document growth and update fan-out on two designs. Plan a migration that tolerates old and new shapes.

- **Migrate shapes** — Schema version · Dual reader · Backfill
- **Measure tradeoffs** — Read count · Write fan-out · Storage
- **Test cutover** — Old client · New client · Reconciliation

**Checkpoint** Can both versions display a consistent author during migration?

## What to show

Keep the raw sample, one transformation and a reconciliation table. Explain the difference between missing data and zero.

## Check your understanding

Should an author’s current biography be embedded in every book?

<details>
<summary>Compare your reasoning</summary>

That multiplies edits when the biography changes. Reference the current profile and embed only facts that should preserve their publication-time meaning.

</details>

## Read further

- [MongoDB · data modeling](https://www.mongodb.com/docs/manual/data-modeling/)
- [PostgreSQL Global Development Group · SQL tutorial](https://www.postgresql.org/docs/current/tutorial-sql.html)

**Continue with** [Elasticsearch](elasticsearch.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
