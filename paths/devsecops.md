[A–Z](../README.md) · [Choose a route](../START.md) · Security & testing

# DevSecOps

## A release checklist with an evidence trail

**Start here**  
Build 15 has two passing tests, but the deployment ticket points at build 16. Mark the missing evidence and the person responsible for resolving it.

Use invented identities, logs and isolated examples. Define authorized scope and expected behavior before the exercise.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/devsecops) · [View PDF](../docs/print/devsecops.pdf) · [Full-size diagram](../docs/charts/devsecops.svg)

![DevSecOps flowchart with twelve modules and four checkpoints](../docs/charts/devsecops.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Sketch source, build, artifact and deployment boundaries. Mark the least access each stage needs.

- **Trace delivery** — Source · Build · Release
- **Mark trust boundaries** — Approvals · Service identities · External dependencies
- **Scope access** — Read · Write · Promotion rights

**Checkpoint** Can you name who is allowed to promote each artifact?

### 2 · Intermediate

Create a dependency inventory and review plan for one fictional release. Assign owners for updates, approvals and recovery.

- **Record dependencies** — Package inventory · Versions · Update owner
- **Check changes** — Peer review · Automated tests · Policy checks
- **Track origins** — Source revision · Build record · Artifact ID

**Checkpoint** Does the record connect one release to reviewed source?

### 3 · Advanced

Evaluate a mock build that lacks provenance. Define when to hold a release and how a time-limited exception expires.

- **Handle exceptions** — Impact assessment · Approver · Expiry
- **Evaluate gates** — Missing evidence · Failed checks · Hold decision
- **Inspect changes** — Version difference · Dependency change · Recheck

**Checkpoint** Can you explain why evidence for build 15 cannot authorize build 16?

### 4 · Expert

Trace a released artifact to reviewed source and test results. Rehearse withdrawal and replacement using an isolated tabletop exercise.

- **Run a rehearsal** — Withdrawal · Known good build · Recovery validation
- **Measure effectiveness** — Review delays · False alarms · Expired approvals
- **Improve policy** — Feedback loop · Control owner · Retest

**Checkpoint** Can the team restore a verified release with its evidence intact?

## What to show

Keep a table of expected and observed results. Document the most important unresolved risk without including sensitive information.

## Check your understanding

All tests passed but the artifact identity changed. May it ship on that evidence?

<details>
<summary>Compare your reasoning</summary>

Those tests covered the earlier artifact. Re-establish the link between reviewed inputs, build output and verification before promoting anything.

</details>

## Read further

- [NIST · Secure Software Development Framework](https://csrc.nist.gov/projects/ssdf)
- [OWASP Foundation · threat modeling](https://owasp.org/www-community/Threat_Modeling)
- [Google Engineering Practices · code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html)

**Continue with** [Cyber Security](cyber-security.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
