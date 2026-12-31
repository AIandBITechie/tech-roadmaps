[A–Z](../README.md) · [Choose a route](../START.md) · Languages & foundations

# Python

## A command-line checker for event files

**Start here**  
Use two rows for line L1 at 300 cents and one for L2 at 75. Count an exact repeat once. The accepted total is 375 cents.

Use a local toolchain or trace variables in a table by hand. Start with one normal input, one boundary and one empty case.

## Roadmap

### 1 · Beginner

Read a CSV row as text. Convert amounts to integer cents and report a clear error for a missing identifier.

### 2 · Intermediate

Separate parsing, validation and summarizing into functions. Give each a small example with an expected result.

### 3 · Advanced

Stream rows with a generator. Keep an explicit policy for duplicates and test empty files, bad amounts and whitespace.

### 4 · Expert

Compare memory use with a list-based version. Document how the set of seen identifiers still grows and when a disk-backed index would help.

## What to show

Include inputs, outputs and a short explanation of how the work grows as the input increases.

## Check your understanding

Why does a second pass through the same generator return no rows?

<details>
<summary>Compare your reasoning</summary>

A generator advances as values are consumed. Open a new iterator for another pass or combine the checks into one traversal. Materialize only when it fits.

</details>

## Read further

- [Python documentation contributors · tutorial](https://docs.python.org/3/tutorial/)
- [Python documentation contributors · unittest](https://docs.python.org/3/library/unittest.html)
- [Python documentation contributors · CSV processing](https://docs.python.org/3/library/csv.html)

**Continue with** [Python for Data Analysis](python-for-data-analysis.md) · [Try the sales lab](../lab/README.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
