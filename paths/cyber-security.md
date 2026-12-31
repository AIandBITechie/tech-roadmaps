[A–Z](../README.md) · [Choose a route](../START.md) · Security & testing

# Cyber Security

## A recovery plan for a community archive

**Start here**  
Use three roles, archivist, volunteer and reader. Give only the archivist file replacement rights. Recheck those rights after a mock restore.

Use invented identities, logs and isolated examples. Define authorized scope and expected behavior before the exercise.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/cyber-security) · [View PDF](../docs/print/cyber-security.pdf) · [Full-size diagram](../docs/charts/cyber-security.svg)

![Cyber Security flowchart with twelve modules and four checkpoints](../docs/charts/cyber-security.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Inventory fictional records, people and services. Label what must stay private, accurate and available.

- **Inventory assets** — Archive files · Accounts · Backups
- **Classify impact** — Privacy · Integrity · Availability
- **Assign owners** — Data steward · Recovery lead · Approver

**Checkpoint** Can you name who owns the archive during an incident?

### 2 · Intermediate

Map access by role and remove unnecessary permissions on paper. Include an owner for backup and recovery.

- **Limit access** — Role matrix · Least privilege · Access reviews
- **Protect records** — Approved storage · Change history · Backup schedule
- **Prepare recovery** — Clean source · Restore target · Validation sample

**Checkpoint** Can only an archivist replace a file in the example?

### 3 · Advanced

Review a fabricated activity log for accidental over-sharing. Define who confirms the problem, contains it and preserves evidence.

- **Review activity** — Sample logs · Timestamps · Change events
- **Coordinate response** — Triage · Containment · Escalation
- **Preserve evidence** — Minimal records · Restricted handling · Retention

**Checkpoint** Can you document the simulated over-sharing without exposing file contents?

### 4 · Expert

Rehearse restoring a clean copy during a tabletop exercise. Measure downtime, identify missed dependencies and revise the playbook.

- **Restore service** — Isolated recovery · Permission checks · Data comparison
- **Measure readiness** — Downtime · Lost changes · Residual gaps
- **Improve controls** — Action owner · Due date · Retest

**Checkpoint** Do restored records retain the intended reader permissions?

## What to show

Keep a table of expected and observed results. Document the most important unresolved risk without including sensitive information.

## Check your understanding

A backup job reports success. What evidence is still missing?

<details>
<summary>Compare your reasoning</summary>

A successful write says little about recoverability. Restore a sample in isolation, compare expected records and permissions, and measure time until readers regain access.

</details>

## Read further

- [NIST · Cybersecurity Framework](https://www.nist.gov/cyberframework)
- [OWASP Foundation · threat modeling](https://owasp.org/www-community/Threat_Modeling)

**Continue with** [DevSecOps](devsecops.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
