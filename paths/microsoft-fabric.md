[A–Z](../README.md) · [Choose a route](../START.md) · Data & BI

# Microsoft Fabric

## A lakehouse for attendance corrections

**Start here**  
Collect event E1 on Monday and E2 on Tuesday. A correction moves E1 to Tuesday. The final visible counts should be 0 and 2.

Start with a small sample. Name what each row means, the key that identifies it and the totals you expect before transforming anything.

## Roadmap

### 1 · Beginner

Sketch a file landing area, a managed table and a report. Define one check-in event and a durable business key.

### 2 · Intermediate

Separate raw arrivals, validated events and daily totals. Use local CSV files and SQLite views to model the layers for free.

### 3 · Advanced

Introduce a corrected timestamp and a late arrival. Rebuild both affected dates and compare counts with a complete replay.

### 4 · Expert

Map the local design to a Fabric lakehouse, SQL analytics endpoint and semantic model. Document refresh dependencies, access boundaries and a reconciliation query.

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
