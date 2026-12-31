[A–Z](../README.md) · [Choose a route](../START.md) · Cloud & operations

# Bash and Shell

## A reliable log summary for a night shift

**Start here**  
Use a file named “July notes.txt” containing INFO, WARN, WARN on separate lines. Expect 2 warnings. Compare with a missing file.

Draw components and trace a request on paper. Simulate timing, cost and failure with a table. No cloud subscription is required.

## Roadmap

### 1 · Beginner

Pipe a short text file through a filter and a count. Identify standard input, output and error streams.

### 2 · Intermediate

Accept a filename parameter, quote it and test spaces. Send diagnostics separately from the report.

### 3 · Advanced

Use Bash pipeline status handling and distinguish a filter with no matches from a missing input file.

### 4 · Expert

Stage output in the destination directory and publish it with a rename only on success. Exercise interruption and clean up temporary files.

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
