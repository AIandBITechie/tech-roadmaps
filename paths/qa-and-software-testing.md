[A–Z](../README.md) · [Choose a route](../START.md) · Security & testing

# QA and Software Testing

## A release test plan for rescheduling

**Start here**  
Changes close at 18:00 sharp. For a strict before rule, 17:59:59 passes and both 18:00:00 and 18:00:01 fail in the declared time zone.

Use invented identities, logs and isolated examples. Define authorized scope and expected behavior before the exercise.

## Roadmap

### 1 · Beginner

List the business rules and examples for an allowed change, a full slot and an expired booking. Name the expected outcome for each.

### 2 · Intermediate

Build a boundary table for a deadline with times just before, exactly at and just after the cutoff.

### 3 · Advanced

Isolate test data per case. Control the clock and wait for observable UI results instead of sleeping for a fixed duration.

### 4 · Expert

Exercise two competing updates and a retry after timeout. Use reproducible traces and residual risk to recommend release or hold.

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
