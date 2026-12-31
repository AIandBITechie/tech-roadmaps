[A–Z](../README.md) · [Choose a route](../START.md) · Cloud & operations

# Terraform

## A no-cloud module test for naming rules

**Start here**  
Normalize “Data Lab” and “data-lab” to lowercase names with hyphens. Both yield data-lab. Define when that collision is an error.

Draw components and trace a request on paper. Simulate timing, cost and failure with a table. No cloud subscription is required.

## Roadmap

### 1 · Beginner

Draw the difference between configuration, planned changes and recorded state. Pick two inputs for a resource name.

### 2 · Intermediate

Write a local-only module that computes an output from environment and application. Validate missing names and allowed environments.

### 3 · Advanced

Use plan-only tests with expected values and no live infrastructure. Cover short names, invalid characters and two names that normalize identically.

### 4 · Expert

Design a migration for a renamed module address. Inspect a fictional plan for unintended replacement and write a recovery checklist before any real change.

## What to show

Show a normal trace, a failure timeline and a recovery check. Label estimates separately from real measurements.

## Check your understanding

Does running a Terraform test always mean no infrastructure is created?

<details>
<summary>Compare your reasoning</summary>

No. Test runs can apply resources. Keep this exercise provider-free with plan-only runs and review any provider configuration or setup before using unfamiliar tests.

</details>

## Read further

- [HashiCorp · Terraform tests](https://developer.hashicorp.com/terraform/language/tests)
- [Microsoft · cloud design patterns](https://learn.microsoft.com/en-us/azure/architecture/patterns/)

**Continue with** [DevOps](devops.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
