[A–Z](../README.md) · [Choose a route](../START.md) · Data & BI

# R Programming

## A reproducible survey summary

**Start here**  
Invite A, B and C. Receive scores 4 and 2 from A and B. Show the observed mean of 3 with coverage of 2 out of 3.

Start with a small sample. Name what each row means, the key that identifies it and the totals you expect before transforming anything.

## Roadmap

### 1 · Beginner

Create a small data frame with response ID, group and rating. Inspect character values, factor levels and missing observations.

### 2 · Intermediate

Count responses by group and calculate a mean with an explicit missing-value policy. Report the number used.

### 3 · Advanced

Join an invitation roster so people without responses remain visible. Test the key relationship and distinguish missing from a true zero.

### 4 · Expert

Compare unweighted and group-weighted summaries. Publish a script that rebuilds the tables from raw fictional responses in a clean session.

## What to show

Keep the raw sample, one transformation and a reconciliation table. Explain the difference between missing data and zero.

## Check your understanding

Ratings are 4, 2 and missing. Is the mean 2 or 3?

<details>
<summary>Compare your reasoning</summary>

Among observed answers it is 3, based on two ratings. Treating missing as zero produces 2 and changes the question. Report the response count with the estimate.

</details>

## Read further

- [Hadley Wickham, Mine Çetinkaya-Rundel and Garrett Grolemund · R for Data Science](https://r4ds.hadley.nz/joins.html)
- [OpenIntro Statistics · David Diez, Mine Çetinkaya-Rundel and Christopher Barr](https://www.openintro.org/book/os/)

**Continue with** [Data Analyst](data-analyst.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
