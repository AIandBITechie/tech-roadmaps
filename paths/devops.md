[A–Z](../README.md) · [Choose a route](../START.md) · Cloud & operations

# DevOps

## A release that can be reversed in minutes

**Start here**  
Send 100 mock requests to each version. The previous version fails once, the new one six times. Apply a rollback rule set before the test.

Draw components and trace a request on paper. Simulate timing, cost and failure with a table. No cloud subscription is required.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/devops) · [View PDF](../docs/print/devops.pdf) · [Full-size diagram](../docs/charts/devops.svg)

![DevOps flowchart with twelve modules and four checkpoints](../docs/charts/devops.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Draw the journey from a commit through a test to a release. Give each built artifact a unique identity.

- **Trace a release** — Commit · Build · Deployment
- **Record identity** — Revision · Artifact · Configuration
- **Set a gate** — Unit tests · Smoke test · Release owner

**Checkpoint** Can you locate the exact build serving a request?

### 2 · Intermediate

Build once and promote the same artifact through two simulated environments. Record configuration separately.

- **Build once** — Clean environment · Pinned inputs · Artifact store
- **Promote safely** — Test environment · Production approval · Config separation
- **Observe health** — Latency · Error ratio · Traffic

**Checkpoint** Do both environments use the same artifact?

### 3 · Advanced

Route a small fraction of synthetic traffic to the new version. Compare errors and latency with the previous release.

- **Limit rollout** — Canary group · Comparison window · Stop threshold
- **Handle schema changes** — Add column · Backfill · Dual compatibility
- **Revert safely** — Prior version · Config restore · Data check

**Checkpoint** Would six failures versus one stop the rollout under your rule?

### 4 · Expert

Rehearse a rollback after a schema change. Design an expand-and-contract sequence that leaves both versions able to read the data.

- **Rehearse incidents** — Dependency outage · Partial release · Rollback timer
- **Review reliability** — Service objective · Error budget · Recovery time
- **Improve delivery** — Lead time · Change failure · Runbook update

**Checkpoint** Can the previous version still read data after a failed migration?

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
