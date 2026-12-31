[A–Z](../README.md) · [Choose a route](../START.md) · Cloud & operations

# Cloud Computing

## A region outage rehearsal for a ticket desk

**Start here**  
A night backup completes at midnight. The service stops at 08:00. Compare the potential eight-hour gap with a 15-minute loss budget.

Draw components and trace a request on paper. Simulate timing, cost and failure with a table. No cloud subscription is required.

## Roadmap

### 1 · Beginner

Draw the path from a client to compute and storage. Mark which component holds the only durable copy.

### 2 · Intermediate

Choose a recovery time target and an acceptable amount of data loss. Sketch backup and restore with owners.

### 3 · Advanced

Walk through a regional interruption. Separate reconnecting clients, restoring data and reconciling duplicate requests.

### 4 · Expert

Compare standby and restore-on-demand designs using a timed tabletop exercise and a monthly cost ceiling.

## What to show

Show a normal trace, a failure timeline and a recovery check. Label estimates separately from real measurements.

## Check your understanding

The backup is one hour old. Can it meet a five-minute data-loss target?

<details>
<summary>Compare your reasoning</summary>

By itself it leaves up to an hour unprotected. More frequent durable capture or recoverable logs would be needed. Rehearse restoration to verify the actual gap.

</details>

## Read further

- [Microsoft · cloud design patterns](https://learn.microsoft.com/en-us/azure/architecture/patterns/)
- [Google SRE · Chris Jones, John Wilkes, Niall Murphy and Cody Smith, edited by Betsy Beyer](https://sre.google/sre-book/service-level-objectives/)
- [AWS · reliability pillar](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/welcome.html)

**Continue with** [AWS](aws.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
