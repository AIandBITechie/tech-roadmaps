[A–Z](../README.md) · [Choose a route](../START.md) · Data & BI

# MongoDB

## A book catalog with evolving author profiles

**Start here**  
One book has two authors and 5,000 reviews. Draw the smallest document that can render a search result without reading every review.

Start with a small sample. Name what each row means, the key that identifies it and the totals you expect before transforming anything.

## Roadmap

### 1 · Beginner

List which screens need a book, a summary and a full author biography. Draw the data read together.

### 2 · Intermediate

Embed a short publication snapshot and reference the author by ID for current details. Explain which facts can go stale.

### 3 · Advanced

Simulate a frequently changing profile and a title with many reviews. Move unbounded histories to a separate collection.

### 4 · Expert

Compare read counts, document growth and update fan-out on two designs. Plan a migration that tolerates old and new shapes.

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
