[A–Z](../README.md) · [Choose a route](../START.md) · Data & BI

# Elasticsearch

## A catalog with search and accurate category counts

**Start here**  
Give two titles the category “Data Science” and a third “Data Engineering.” Expect two category buckets with counts 2 and 1.

Start with a small sample. Name what each row means, the key that identifies it and the totals you expect before transforming anything.

## Roadmap

### 1 · Beginner

Make six fictional book titles. Compare a word search for “data” with an exact category filter.

### 2 · Intermediate

Design an analyzed text field for titles and a keyword field for grouping. Predict the expected buckets before indexing.

### 3 · Advanced

Build a relevance test set with spelling variants and ties. Inspect the terms an analyzer produces and separate filters from scoring.

### 4 · Expert

Plan a mapping change with a new index, reconciliation checks and an alias switch. Include edits that arrive during the rebuild.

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
