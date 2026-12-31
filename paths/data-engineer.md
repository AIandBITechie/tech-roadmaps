[A–Z](../README.md) · [Choose a route](../START.md) · Data & BI

# Data Engineer

## A replayable check-in pipeline

**Start here**  
Receive event 41 twice and event 42 once after midnight. If both happened yesterday, yesterday’s corrected count is two.

Start with a small sample. Name what each row means, the key that identifies it and the totals you expect before transforming anything.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/data-engineer) · [View PDF](../docs/print/data-engineer.pdf) · [Full-size diagram](../docs/charts/data-engineer.svg)

![Data Engineer flowchart with twelve modules and four checkpoints](../docs/charts/data-engineer.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Define a record with event ID, event time, arrival time and venue. Draw the difference between a late event and a duplicate.

- **Specify records** — Event key · Event time · Arrival time
- **Profile input** — Types · Nulls · Schema drift
- **Land batches** — Raw copies · Batch ID · Source count

**Checkpoint** Can you distinguish an exact replay from a late arrival?

### 2 · Intermediate

Keep raw batches intact. Normalize times, separate rejected rows and deduplicate by event ID using an explicit conflict policy.

- **Transform inputs** — Normalize times · Validate fields · Reject reasons
- **Resolve duplicates** — Business key · Version rule · Conflict queue
- **Publish daily totals** — Partition · Aggregation · Control sum

**Checkpoint** Do the repeated event and late event produce exactly two visits?

### 3 · Advanced

Rerun yesterday’s batch with one late arrival. Rebuild affected partitions and compare totals with a full replay.

- **Orchestrate steps** — Dependencies · Retries · Checkpoint
- **Handle late data** — Watermark · Lookback · Backfill
- **Protect readers** — Staging · Atomic publish · Rollback

**Checkpoint** Does a failed publication leave the checkpoint unchanged?

### 4 · Expert

Interrupt publication after staging. Recover from the last successful checkpoint and prove that readers never see a half-updated summary.

- **Observe quality** — Freshness · Volume · Lineage
- **Scale processing** — Partition pruning · Skew · Incremental merge
- **Prove recovery** — Interrupted run · Replay · Full reconciliation

**Checkpoint** Can a complete rebuild match the incremental result for every date?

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
