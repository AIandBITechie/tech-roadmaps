[A–Z](../README.md) · [Choose a route](../START.md) · Data & BI

# Power BI

## A revenue report whose total reconciles

**Start here**  
Use the shared sales exercise. East has 2 paid orders worth 2,000 cents and West has 1 worth 2,000. Each contributes 50% of paid revenue.

Start with a small sample. Name what each row means, the key that identifies it and the totals you expect before transforming anything.

## Roadmap

### 1 · Beginner

Write the grain on paper. One order can span lines, so count distinct order IDs and sum line amounts separately.

### 2 · Intermediate

Connect Venue to Sales with a single-direction relationship. Create a paid revenue measure and compare it with a hand calculation.

### 3 · Advanced

Calculate each venue’s share by removing just the venue filter from the denominator. Add a date column for a second test and check date slices, blanks and a zero total.

### 4 · Expert

Compare models with different numbers of distinct values. Record query timings and totals for two viewer roles. On paper, trace which rows each role can see.

## What to show

Keep the raw sample, one transformation and a reconciliation table. Explain the difference between missing data and zero.

## Check your understanding

Two venues show 4 and 3 distinct buyers, but the report total is 6. Is that wrong?

<details>
<summary>Compare your reasoning</summary>

One buyer can visit both venues. The total evaluates distinct IDs across the combined filter context. Summing displayed counts would count that buyer twice.

</details>

## Read further

- [Microsoft Learn · DAX filter context](https://learn.microsoft.com/en-us/dax/calculate-function-dax)
- [Microsoft Learn · dimensional modeling](https://learn.microsoft.com/en-us/power-bi/guidance/star-schema)
- [Microsoft Learn · DAX distinct counts](https://learn.microsoft.com/en-us/dax/distinctcount-function-dax)

**Continue with** [Microsoft Fabric](microsoft-fabric.md) · [Try the sales lab](../lab/README.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
