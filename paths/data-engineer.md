[A–Z](../README.md) · [Choose a route](../START.md) · Data & BI

# Data Engineer

## A replayable check-in pipeline

**Start here**  
Receive event 41 twice and event 42 once after midnight. If both happened yesterday, yesterday’s corrected count is two.

Start with a small sample. Name what each row means, the key that identifies it and the totals you expect before transforming anything.

## Roadmap

### 1 · Beginner

Define a record with event ID, event time, arrival time and venue. Draw the difference between a late event and a duplicate.

### 2 · Intermediate

Keep raw batches intact. Normalize times, separate rejected rows and deduplicate by event ID using an explicit conflict policy.

### 3 · Advanced

Rerun yesterday’s batch with one late arrival. Rebuild affected partitions and compare totals with a full replay.

### 4 · Expert

Interrupt publication after staging. Recover from the last successful checkpoint and prove that readers never see a half-updated summary.

## What to show

Keep the raw sample, one transformation and a reconciliation table. Explain the difference between missing data and zero.

## Check your understanding

Where should the checkpoint move if the final write fails?

<details>
<summary>Compare your reasoning</summary>

Leave it at the last durable publication. A retry must handle the same events safely. Advancing early can strand data that was read but never published.

</details>

## Read further

- [Apache Airflow community · best practices](https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html)
- [PostgreSQL Global Development Group · SQL tutorial](https://www.postgresql.org/docs/current/tutorial-sql.html)
- [PostgreSQL Global Development Group · transactions](https://www.postgresql.org/docs/current/tutorial-transactions.html)

**Continue with** [Microsoft Fabric](microsoft-fabric.md) · [Try the sales lab](../lab/README.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
