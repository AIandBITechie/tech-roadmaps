[A–Z](../README.md) · [Choose a route](../START.md) · Security & testing

# QA and Software Testing

## A release test plan for rescheduling

**Start here**  
Changes close at 18:00 sharp. For a strict before rule, 17:59:59 passes and both 18:00:00 and 18:00:01 fail in the declared time zone.

Use invented identities, logs and isolated examples. Define authorized scope and expected behavior before the exercise.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/qa-and-software-testing) · [View PDF](../docs/print/qa-and-software-testing.pdf) · [Full-size diagram](../docs/charts/qa-and-software-testing.svg)

![QA and Software Testing flowchart with twelve modules and four checkpoints](../docs/charts/qa-and-software-testing.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

List the business rules and examples for an allowed change, a full slot and an expired booking. Name the expected outcome for each.

- **Read the rule** — Expected action · Deadline · Time zone
- **Partition inputs** — Allowed slot · Full slot · Expired booking
- **Specify results** — Visible message · Stored state · Side effects

**Checkpoint** Can you define what happens exactly at 18:00?

### 2 · Intermediate

Build a boundary table for a deadline with times just before, exactly at and just after the cutoff.

- **Design boundaries** — Before · At · After
- **Prepare test data** — Fixtures · Known clock · Independent account
- **Choose coverage** — Unit · API · UI

**Checkpoint** Can every deadline case run without waiting for real time?

### 3 · Advanced

Isolate test data per case. Control the clock and wait for observable UI results instead of sleeping for a fixed duration.

- **Automate behavior** — User-facing locators · Observable waits · Assertions
- **Find dependencies** — Order variation · Shared state · Cleanup
- **Test concurrent edits** — Version conflict · Timeout · Repeat action

**Checkpoint** Can two test orders produce consistent results?

### 4 · Expert

Exercise two competing updates and a retry after timeout. Use reproducible traces and residual risk to recommend release or hold.

- **Assess risk** — Impact · Likelihood · Coverage gap
- **Keep evidence** — Trace · Environment · Reproduction steps
- **Decide release** — Blocking defect · Residual risk · Retest plan

**Checkpoint** Can you defend a release decision with one unresolved failure?

## What to show

Keep a table of expected and observed results. Document the most important unresolved risk without including sensitive information.

## Check your understanding

A test fails only after another test runs. What should you inspect first?

<details>
<summary>Compare your reasoning</summary>

Inspect shared records, clock overrides, browser state and incomplete cleanup. Run both orders, isolate fixtures and prove the failure disappears without adding waits.

</details>

## Read further

- [Microsoft Playwright · test isolation](https://playwright.dev/docs/best-practices)
- [Microsoft Azure Architecture Center · API design](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design)
- [Jest contributors · asynchronous tests](https://jestjs.io/docs/asynchronous)

**Continue with** [Frontend](frontend.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
