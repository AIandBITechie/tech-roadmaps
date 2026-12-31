[A–Z](../README.md) · [Choose a route](../START.md) · AI & automation

# Grok Build

## A planned rename with a compatibility check

**Start here**  
Rename an internal function from tally to countLines. A separate consumer still calls tally. Decide what has to stay available.

Write a sample input and a correct answer before using a model. Play the role of the model with response cards if you have no account.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/grok-build) · [View PDF](../docs/print/grok-build.pdf) · [Full-size diagram](../docs/charts/grok-build.svg)

![Grok Build flowchart with twelve modules and four checkpoints](../docs/charts/grok-build.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

List the call sites for a fictional function and one public name that must continue working. Use index cards if the tool is unavailable.

- **Scope a rename** — Public API · Internal symbols · Allowed paths
- **Read the project** — Imports · Tests · Examples
- **Record a baseline** — Inputs · Outputs · Callers

**Checkpoint** Can you list every public name that must keep working?

### 2 · Intermediate

Prepare a plan-mode request that separates internal renaming from public compatibility. Reject unrelated cleanup before editing.

- **Plan in Grok Build** — Goal · Review points · Edit boundaries
- **Separate changes** — Internal rename · Compatibility layer · Documentation
- **Review the patch** — Diff · File list · Test edits

**Checkpoint** Can you reject unrelated changes before accepting the rename?

### 3 · Advanced

Review a sample diff for comments, examples and tests that silently changed behavior. Exercise both names against identical inputs.

- **Exercise both names** — Normal input · Empty file · Error case
- **Check consumers** — Imports · Examples · Public signature
- **Review execution** — Commands · Permissions · Test report

**Checkpoint** Does a separate consumer still import tally?

### 4 · Expert

Compare a single broad task with staged patches. Score overlooked callers, rollback difficulty and independent test evidence.

- **Compare approaches** — One patch · Staged change · Review time
- **Plan migration** — Deprecation period · Usage check · Removal criteria
- **Leave a record** — Version · Rollback · Known limitations

**Checkpoint** Can you justify retiring the old name with evidence from consumers?

## What to show

Save the cases, a baseline result, a changed result and one failure that still needs review.

## Check your understanding

Every internal test passes. Can you remove the original exported name?

<details>
<summary>Compare your reasoning</summary>

External callers may still import it. Test the old interface from a separate consumer, provide a compatibility path and publish a migration window.

</details>

## Read further

- [Grok Build team · planning and reviews](https://x.ai/build)
- [Google Engineering Practices · code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html)
- [Scott Chacon and Ben Straub · Pro Git](https://git-scm.com/book/en/v2)

**Continue with** [Vibe Coding](vibe-coding.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
