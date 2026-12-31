[A–Z](../README.md) · [Choose a route](../START.md) · Cloud & operations

# Terraform

## A no-cloud module test for naming rules

**Start here**  
Normalize “Data Lab” and “data-lab” to lowercase names with hyphens. Both yield data-lab. Define when that collision is an error.

Draw components and trace a request on paper. Simulate timing, cost and failure with a table. No cloud subscription is required.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/terraform) · [View PDF](../docs/print/terraform.pdf) · [Full-size diagram](../docs/charts/terraform.svg)

![Terraform flowchart with twelve modules and four checkpoints](../docs/charts/terraform.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Draw the difference between configuration, planned changes and recorded state. Pick two inputs for a resource name.

- **Describe infrastructure** — Configuration · State · Plan
- **Read HCL** — Blocks · Expressions · Types
- **Design a module** — Inputs · Locals · Outputs

**Checkpoint** Can you distinguish a proposed resource from one recorded in state?

### 2 · Intermediate

Write a local-only module that computes an output from environment and application. Validate missing names and allowed environments.

- **Build locally** — Provider-free logic · Name normalization · Output expression
- **Validate inputs** — Environment list · Required value · Length
- **Check files** — Formatting · Validation · Plan

**Checkpoint** Can you predict the name without connecting to a cloud?

### 3 · Advanced

Use plan-only tests with expected values and no live infrastructure. Cover short names, invalid characters and two names that normalize identically.

- **Write tests** — Plan-only run · Assertion · Expected failure
- **Test collisions** — Case changes · Hyphens · Whitespace
- **Review side effects** — Provider calls · Apply behavior · Setup steps

**Checkpoint** Can you detect two different inputs that both produce data-lab?

### 4 · Expert

Design a migration for a renamed module address. Inspect a fictional plan for unintended replacement and write a recovery checklist before any real change.

- **Evolve configuration** — Module address · Moved block · State mapping
- **Read a change** — Create · Update · Replacement
- **Plan safeguards** — State backup · Review gate · Recovery

**Checkpoint** Can you identify unintended replacement in a fictional rename plan?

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
