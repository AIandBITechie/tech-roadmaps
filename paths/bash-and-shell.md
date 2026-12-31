[A–Z](../README.md) · [Choose a route](../START.md) · Cloud & operations

# Bash and Shell

## A reliable log summary for a night shift

**Start here**  
Use a file named “July notes.txt” containing INFO, WARN, WARN on separate lines. Expect 2 warnings. Compare with a missing file.

Draw components and trace a request on paper. Simulate timing, cost and failure with a table. No cloud subscription is required.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/bash-and-shell) · [View PDF](../docs/print/bash-and-shell.pdf) · [Full-size diagram](../docs/charts/bash-and-shell.svg)

![Bash and Shell flowchart with twelve modules and four checkpoints](../docs/charts/bash-and-shell.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Pipe a short text file through a filter and a count. Identify standard input, output and error streams.

- **Explore files** — Working directory · Relative paths · File tests
- **Read streams** — Standard input · Output · Diagnostics
- **Filter records** — grep · cut · wc

**Checkpoint** Can you isolate two warnings without mixing in diagnostics?

### 2 · Intermediate

Accept a filename parameter, quote it and test spaces. Send diagnostics separately from the report.

- **Control arguments** — Quoting · Positional values · Defaults
- **Compose pipelines** — Filters · Sort order · Counts
- **Handle conditions** — Exit status · Case branches · Functions

**Checkpoint** Does the script handle a name containing spaces?

### 3 · Advanced

Use Bash pipeline status handling and distinguish a filter with no matches from a missing input file.

- **Recognize failure** — pipefail · PIPESTATUS · No-match status
- **Read safely** — read -r · IFS · Line endings
- **Protect output** — Temporary file · Exit trap · Same-volume rename

**Checkpoint** Does a missing log preserve the previous report?

### 4 · Expert

Stage output in the destination directory and publish it with a rename only on success. Exercise interruption and clean up temporary files.

- **Make runs repeatable** — Locale · Time zone · Fixed fixtures
- **Test boundaries** — Empty line · Binary input · Interruption
- **Review portability** — Bash version · POSIX differences · Dependency checks

**Checkpoint** Can another machine produce the same sorted report?

## What to show

Show a normal trace, a failure timeline and a recovery check. Label estimates separately from real measurements.

## Check your understanding

A producer fails but the final count prints zero. Can the report be trusted?

<details>
<summary>Compare your reasoning</summary>

Normally the final command determines the pipeline status. In Bash, pipefail exposes earlier failures. Check expected no-match statuses separately before publishing.

</details>

## Read further

- [Bash manual · Linux man-pages archive](https://www.man7.org/linux/man-pages/man1/bash.1.html)
- [Linux man-pages project · file path resolution](https://man7.org/linux/man-pages/man7/path_resolution.7.html)

**Continue with** [DevOps](devops.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
