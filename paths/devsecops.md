[A–Z](../README.md) · [Choose a route](../START.md) · Security & testing

# DevSecOps

## A release checklist with an evidence trail

**Start here**  
Build 15 has two passing tests, but the deployment ticket points at build 16. Mark the missing evidence and the person responsible for resolving it.

Use invented identities, logs and isolated examples. Define authorized scope and expected behavior before the exercise.

## Roadmap

### 1 · Beginner

Sketch source, build, artifact and deployment boundaries. Mark the least access each stage needs.

### 2 · Intermediate

Create a dependency inventory and review plan for one fictional release. Assign owners for updates, approvals and recovery.

### 3 · Advanced

Evaluate a mock build that lacks provenance. Define when to hold a release and how a time-limited exception expires.

### 4 · Expert

Trace a released artifact to reviewed source and test results. Rehearse withdrawal and replacement using an isolated tabletop exercise.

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
