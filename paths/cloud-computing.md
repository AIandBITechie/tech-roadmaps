[A–Z](../README.md) · [Choose a route](../START.md) · Cloud & operations

# Cloud Computing

## A region outage rehearsal for a ticket desk

**Start here**  
A night backup completes at midnight. The service stops at 08:00. Compare the potential eight-hour gap with a 15-minute loss budget.

Draw components and trace a request on paper. Simulate timing, cost and failure with a table. No cloud subscription is required.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/cloud-computing) · [View PDF](../docs/print/cloud-computing.pdf) · [Full-size diagram](../docs/charts/cloud-computing.svg)

![Cloud Computing flowchart with twelve modules and four checkpoints](../docs/charts/cloud-computing.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Draw the path from a client to compute and storage. Mark which component holds the only durable copy.

- **Map the system** — Client · Compute · Storage
- **Define ownership** — Provider duties · Team duties · Data access
- **Locate dependencies** — Zone · Region · External services

**Checkpoint** Can you find every single point of failure?

### 2 · Intermediate

Choose a recovery time target and an acceptable amount of data loss. Sketch backup and restore with owners.

- **Set objectives** — Recovery time · Data loss · Service priority
- **Choose protection** — Backups · Replication · Restore tests
- **Plan connectivity** — DNS · Traffic routing · Health check

**Checkpoint** Can a nightly backup meet the stated loss target?

### 3 · Advanced

Walk through a regional interruption. Separate reconnecting clients, restoring data and reconciling duplicate requests.

- **Model disruption** — Regional outage · Failover trigger · Read-only mode
- **Reconcile writes** — Replay log · Duplicate handling · Conflicts
- **Check readiness** — Secrets · Quotas · Standby capacity

**Checkpoint** Can the alternate region accept work without losing recent writes?

### 4 · Expert

Compare standby and restore-on-demand designs using a timed tabletop exercise and a monthly cost ceiling.

- **Compare options** — Cold restore · Warm standby · Active sites
- **Run a drill** — Detection time · Recovery time · Data comparison
- **Budget resilience** — Fixed cost · Incident cost · Test frequency

**Checkpoint** Can you defend the cheapest design that meets both recovery targets?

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
