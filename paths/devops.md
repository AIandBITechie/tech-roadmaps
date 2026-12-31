[A–Z](../README.md) · [Choose a route](../START.md) · Cloud & operations

# DevOps

## A release that can be reversed in minutes

**Start here**  
Send 100 mock requests to each version. The previous version fails once, the new one six times. Apply a rollback rule set before the test.

Draw components and trace a request on paper. Simulate timing, cost and failure with a table. No cloud subscription is required.

## Roadmap

### 1 · Beginner

Draw the journey from a commit through a test to a release. Give each built artifact a unique identity.

### 2 · Intermediate

Build once and promote the same artifact through two simulated environments. Record configuration separately.

### 3 · Advanced

Route a small fraction of synthetic traffic to the new version. Compare errors and latency with the previous release.

### 4 · Expert

Rehearse a rollback after a schema change. Design an expand-and-contract sequence that leaves both versions able to read the data.

## What to show

Show a normal trace, a failure timeline and a recovery check. Label estimates separately from real measurements.

## Check your understanding

Why can rolling back the binary fail to restore service?

<details>
<summary>Compare your reasoning</summary>

The old code may require a column already removed. Introduce compatible data changes first and remove the old shape only after the rollback window.

</details>

## Read further

- [Google SRE · Dinah McNutt, edited by Betsy Beyer and Tim Harvey](https://sre.google/sre-book/release-engineering/)
- [Google SRE · Chris Jones, John Wilkes, Niall Murphy and Cody Smith, edited by Betsy Beyer](https://sre.google/sre-book/service-level-objectives/)

**Continue with** [Docker](docker.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
