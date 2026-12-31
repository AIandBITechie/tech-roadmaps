[A–Z](../README.md) · [Choose a route](../START.md) · AI & automation

# Codex

## A repository guide that prevents accidental scope changes

**Start here**  
The root uses a project-wide check. The reporting folder also requires a five-row totals check. Write what must pass for a change in that folder.

Write a sample input and a correct answer before using a model. Play the role of the model with response cards if you have no account.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/codex) · [View PDF](../docs/print/codex.pdf) · [Full-size diagram](../docs/charts/codex.svg)

![Codex flowchart with twelve modules and four checkpoints](../docs/charts/codex.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Write one issue with a failing example, allowed files and an observable success condition. Use a throwaway local project.

- **Write the issue** — Observed failure · Expected result · Scope
- **Read the project** — Folder layout · Local conventions · Dependencies
- **Set limits** — Working directory · Permissions · Network needs

**Checkpoint** Can you reproduce the problem before requesting changes?

### 2 · Intermediate

Draft a short AGENTS.md with setup and test commands. Compare root guidance with a more specific instruction in a subdirectory.

- **Guide the work** — AGENTS.md · Nested rules · Test commands
- **Plan a patch** — Relevant files · Small steps · Stop points
- **Review changes** — Diff · Unexpected files · Dependencies

**Checkpoint** Does the plan include the reporting folder’s totals check?

### 3 · Advanced

Request a small patch and inspect both changed files and omitted tests. Reproduce the result independently in a clean copy.

- **Test independently** — Known fixture · Negative case · Clean checkout
- **Inspect evidence** — Command output · Skipped tests · Exit code
- **Handle ambiguity** — Conflicting instructions · Unclear requirements · Approval boundary

**Checkpoint** Can you distinguish passing tests from checks that never ran?

### 4 · Expert

Compare two runs from different working directories. Record applicable instructions, command evidence and when human approval is needed.

- **Compare runs** — Starting directory · Loaded context · Changed files
- **Reduce scope** — Reusable guidance · Focused tasks · Review cost
- **Prepare handoff** — Commit summary · Remaining risks · Revert plan

**Checkpoint** Can a second reviewer reproduce the change from the issue alone?

## What to show

Save the cases, a baseline result, a changed result and one failure that still needs review.

## Check your understanding

A subfolder uses a different test runner. Where should the exception live?

<details>
<summary>Compare your reasoning</summary>

Place narrowly scoped guidance near the work. Start in the intended directory and verify what instructions were loaded. Keep project-wide defaults in the root.

</details>

## Read further

- [OpenAI · Codex project instructions](https://developers.openai.com/codex/guides/agents-md/)
- [GitHub Docs · GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow)
- [Google Engineering Practices · code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html)

**Continue with** [Claude Code](claude-code.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
