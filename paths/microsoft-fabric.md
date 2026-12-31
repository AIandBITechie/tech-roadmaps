[A–Z](../README.md) · [Choose a route](../START.md) · Data & BI

# Microsoft Fabric

## A lakehouse for attendance corrections

**Start here**  
Collect event E1 on Monday and E2 on Tuesday. A correction moves E1 to Tuesday. The final visible counts should be 0 and 2.

Start with a small sample. Name what each row means, the key that identifies it and the totals you expect before transforming anything.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/microsoft-fabric) · [View PDF](../docs/print/microsoft-fabric.pdf) · [Full-size diagram](../docs/charts/microsoft-fabric.svg)

![Microsoft Fabric flowchart with twelve modules and four checkpoints](../docs/charts/microsoft-fabric.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Sketch a file landing area, a managed table and a report. Define one check-in event and a durable business key.

- **Map the platform** — Workspace · OneLake · Capacity concept
- **Understand storage** — Files · Delta tables · Lakehouse
- **Define an event** — Business key · Event time · Revision

**Checkpoint** Can you distinguish a corrected event from a new check-in?

### 2 · Intermediate

Separate raw arrivals, validated events and daily totals. Use local CSV files and SQLite views to model the layers for free.

- **Ingest records** — Data pipeline · Dataflow Gen2 · Notebook
- **Organize layers** — Raw arrivals · Validated records · Daily summary
- **Query the result** — SQL analytics endpoint · Views · Row reconciliation

**Checkpoint** Can the local CSV and SQL simulation match the two-event sample?

### 3 · Advanced

Introduce a corrected timestamp and a late arrival. Rebuild both affected dates and compare counts with a complete replay.

- **Process corrections** — Merge keys · Version precedence · Affected dates
- **Build the model** — Direct Lake · Relationships · DAX measures
- **Coordinate refresh** — Dependencies · Completion signal · Failure handling

**Checkpoint** Does moving E1 to Tuesday leave Monday at zero and Tuesday at two?

### 4 · Expert

Map the local design to a Fabric lakehouse, SQL analytics endpoint and semantic model. Document refresh dependencies, access boundaries and a reconciliation query.

- **Manage access** — Workspace roles · Item permissions · Data access tests
- **Measure cost** — Capacity usage · File layout · Query duration
- **Release safely** — Deployment stages · Lineage · Rebuild checks

**Checkpoint** Can you identify the failed layer before republishing totals?

## What to show

Keep the raw sample, one transformation and a reconciliation table. Explain the difference between missing data and zero.

## Check your understanding

A corrected event moves from Monday to Tuesday. Why can rebuilding Tuesday alone inflate the week?

<details>
<summary>Compare your reasoning</summary>

Monday still contains the old contribution. Remove the earlier version or recompute both partitions using the current event state before publishing the weekly total.

</details>

## Read further

- [Microsoft Learn · Fabric lakehouse](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-overview)
- [Apache Airflow community · best practices](https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html)

**Continue with** [Power BI](power-bi.md) · [Try the sales lab](../lab/README.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
