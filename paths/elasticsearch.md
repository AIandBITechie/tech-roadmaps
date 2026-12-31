[A–Z](../README.md) · [Choose a route](../START.md) · Data & BI

# Elasticsearch

## A catalog with search and accurate category counts

**Start here**  
Give two titles the category “Data Science” and a third “Data Engineering.” Expect two category buckets with counts 2 and 1.

Start with a small sample. Name what each row means, the key that identifies it and the totals you expect before transforming anything.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/elasticsearch) · [View PDF](../docs/print/elasticsearch.pdf) · [Full-size diagram](../docs/charts/elasticsearch.svg)

![Elasticsearch flowchart with twelve modules and four checkpoints](../docs/charts/elasticsearch.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Make six fictional book titles. Compare a word search for “data” with an exact category filter.

- **Study a document** — Index · Document ID · Fields
- **Compare searches** — Full text · Exact match · Filter
- **Design examples** — Book title · Category · Expected results

**Checkpoint** Can you distinguish finding a word from counting a category?

### 2 · Intermediate

Design an analyzed text field for titles and a keyword field for grouping. Predict the expected buckets before indexing.

- **Choose mappings** — Text · Keyword · Multi-fields
- **Analyze terms** — Tokenization · Lowercasing · Analyzer output
- **Write a query** — Match · Term · Bool filter

**Checkpoint** Do New York and New Jersey stay separate as categories?

### 3 · Advanced

Build a relevance test set with spelling variants and ties. Inspect the terms an analyzer produces and separate filters from scoring.

- **Rank results** — Relevance score · Boost · Tie-breaker
- **Summarize matches** — Terms aggregation · Missing values · Bucket count
- **Evaluate quality** — Judged examples · Top results · Zero hits

**Checkpoint** Do the two category buckets have counts of two and one?

### 4 · Expert

Plan a mapping change with a new index, reconciliation checks and an alias switch. Include edits that arrive during the rebuild.

- **Change mappings** — New index · Reindex task · Alias
- **Keep writes current** — Catch-up · Version tracking · Reconciliation
- **Plan cutover** — Query parity · Latency check · Rollback

**Checkpoint** Will a document edited during the rebuild survive the switch?

## What to show

Keep the raw sample, one transformation and a reconciliation table. Explain the difference between missing data and zero.

## Check your understanding

Why might a chart count “new” and “york” separately?

<details>
<summary>Compare your reasoning</summary>

A text analyzer can split a phrase into tokens. Aggregate on a keyword representation of the complete value and verify against the original category list.

</details>

## Read further

- [Elastic · text and keyword fields](https://www.elastic.co/docs/reference/elasticsearch/mapping-reference/text)
- [Apache Airflow community · best practices](https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html)

**Continue with** [Redis](redis.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
