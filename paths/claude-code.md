[A–Z](../README.md) · [Choose a route](../START.md) · AI & automation

# Claude Code

## A focused refactor with reviewable evidence

**Start here**  
An invoice helper maps 0 to 0 and 1250 cents to a 125-cent fee. Keep rounding unchanged and reject edits outside the helper and its tests.

Write a sample input and a correct answer before using a model. Play the role of the model with response cards if you have no account.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/claude-code) · [View PDF](../docs/print/claude-code.pdf) · [Full-size diagram](../docs/charts/claude-code.svg)

![Claude Code flowchart with twelve modules and four checkpoints](../docs/charts/claude-code.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

In a disposable copy, identify one repeated calculation and write down its current outputs. A paper walkthrough works too.

- **Bound the task** — Disposable copy · Allowed paths · No secrets
- **Capture behavior** — Input table · Rounding rule · Expected fee
- **Set guidance** — Project context · CLAUDE.md · Test commands

**Checkpoint** Can you state what must stay unchanged?

### 2 · Intermediate

Give Claude Code a narrow plan request with allowed paths, examples and a test command. Review the proposed file list.

- **Plan the refactor** — Read-only inspection · File list · Review point
- **Request one edit** — Helper extraction · Call sites · Scope limits
- **Inspect the diff** — Implementation · Tests · Unrelated changes

**Checkpoint** Is every edited file necessary to extract the helper?

### 3 · Advanced

Compare its patch with your expected behavior. Check that a negative and a boundary test would fail on the original bug.

- **Verify behavior** — Zero fee · Boundary value · Rounding
- **Control execution** — Tool permissions · Approval prompts · Local tests
- **Check the oracle** — Original expectations · Negative test · Independent run

**Checkpoint** Would the new test detect the old defect?

### 4 · Expert

Run the task against two different contexts. Compare unnecessary edits, test quality and review time before adopting reusable project guidance.

- **Evaluate sessions** — Context size · Review time · Extra edits
- **Reuse guidance** — Short rules · Project conventions · Exceptions
- **Make it reversible** — Small commit · Rollback note · Clean rerun

**Checkpoint** Can a fresh session repeat the change without editing the expected outputs?

## What to show

Save the cases, a baseline result, a changed result and one failure that still needs review.

## Check your understanding

The change passes because the expected output was edited. What should you check?

<details>
<summary>Compare your reasoning</summary>

Recover the approved expectation from the task. Test the changed implementation against that independent example and review any test edit as a separate decision.

</details>

## Read further

- [Anthropic · Claude Code best practices](https://code.claude.com/docs/en/best-practices)
- [Google Engineering Practices · code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html)
- [GitHub Docs · GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow)

**Continue with** [Codex](codex.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
