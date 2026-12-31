[A–Z](../README.md) · [Choose a route](../START.md) · Cloud & operations

# Linux

## A report file a service can actually read

**Start here**  
A reader can read file report but cannot traverse its parent team directory. Label which permission is needed on each path component.

Draw components and trace a request on paper. Simulate timing, cost and failure with a table. No cloud subscription is required.

## Roadmap

### 1 · Beginner

Draw a directory tree and label the owner, group and mode for every component. Compare listing a directory with traversing it.

### 2 · Intermediate

Use sample permission strings to decide whether a service account can reach a file. Check parent directories before the final file.

### 3 · Advanced

Design a shared output directory with separate writer and reader roles. Trace creation defaults and files replaced by rename.

### 4 · Expert

Rehearse a failed rotation with a fictional identity. Document the smallest permission change that restores service and preserves isolation.

## What to show

Show a normal trace, a failure timeline and a recovery check. Label estimates separately from real measurements.

## Check your understanding

The file grants read access but an ancestor directory lacks search permission. What happens?

<details>
<summary>Compare your reasoning</summary>

Opening by path can fail before the file itself is checked. The calling identity needs search permission through the relevant directory components.

</details>

## Read further

- [Linux man-pages project · file path resolution](https://man7.org/linux/man-pages/man7/path_resolution.7.html)
- [Bash manual · Linux man-pages archive](https://www.man7.org/linux/man-pages/man1/bash.1.html)

**Continue with** [Docker](docker.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
