[A–Z](../README.md) · [Choose a route](../START.md) · Languages & foundations

# Python

## A command-line checker for event files

**Start here**  
Use two rows for line L1 at 300 cents and one for L2 at 75. Count an exact repeat once. The accepted total is 375 cents.

Use a local toolchain or trace variables in a table by hand. Start with one normal input, one boundary and one empty case.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/python) · [View PDF](../docs/print/python.pdf) · [Full-size diagram](../docs/charts/python.svg)

![Python flowchart with twelve modules and four checkpoints](../docs/charts/python.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Read a CSV row as text. Convert amounts to integer cents and report a clear error for a missing identifier.

- **Learn values** — Strings · Integers · Boolean tests
- **Represent a row** — Dictionary · Keys · Missing values
- **Read a file** — Context manager · CSV reader · Encoding

**Checkpoint** Can you distinguish a missing identifier from a zero amount?

### 2 · Intermediate

Separate parsing, validation and summarizing into functions. Give each a small example with an expected result.

- **Structure functions** — Parse · Validate · Summarize
- **Handle failures** — ValueError · Line number · Exit status
- **Build a CLI** — Arguments · File path · Summary output

**Checkpoint** Can an exact repeat of L1 leave the accepted total at 375 cents?

### 3 · Advanced

Stream rows with a generator. Keep an explicit policy for duplicates and test empty files, bad amounts and whitespace.

- **Process incrementally** — Iterator · Generator · Set membership
- **Test cases** — Empty file · Bad amount · Whitespace
- **Resolve conflicts** — Stable key · Payload comparison · Reject reason

**Checkpoint** Does a changed amount for L1 stop the report?

### 4 · Expert

Compare memory use with a list-based version. Document how the set of seen identifiers still grows and when a disk-backed index would help.

- **Profile growth** — Peak memory · Key count · Runtime
- **Choose storage** — In-memory set · SQLite index · Batch size
- **Package the tool** — Module boundary · Test command · Usage example

**Checkpoint** Can you explain why reading rows lazily still requires memory for IDs?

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
