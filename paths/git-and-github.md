[A–Z](../README.md) · [Choose a route](../START.md) · Languages & foundations

# Git and GitHub

## A small documentation change with a clean history

**Start here**  
Start a file with “Room 4”. Stage “Room 5” and type “Room 6” afterward. Compare the staged and working versions.

Use a local toolchain or trace variables in a table by hand. Start with one normal input, one boundary and one empty case.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/git-and-github) · [View PDF](../docs/print/git-and-github.pdf) · [Full-size diagram](../docs/charts/git-and-github.svg)

![Git and GitHub flowchart with twelve modules and four checkpoints](../docs/charts/git-and-github.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Make a local repository and draw the difference between file edits, staged changes and a commit. Inspect each state.

- **Inspect state** — Working tree · Index · HEAD
- **Compare versions** — Status · Diff · Staged diff
- **Record history** — Commit message · Log · Snapshot

**Checkpoint** Can you explain why Room 5 is staged while Room 6 is on disk?

### 2 · Intermediate

Create a branch, commit one example and draft a pull request explaining how to verify it. A local comparison is sufficient.

- **Work on branches** — Switch · New commit · Merge
- **Connect GitHub** — Remote · Fetch · Push
- **Propose changes** — Pull request · Review notes · Checks

**Checkpoint** Does the proposed diff contain only the intended example?

### 3 · Advanced

Change the same sentence on two branches. Resolve the conflict by preserving both requirements and run the example again.

- **Resolve conflict** — Common base · Competing edits · Combined result
- **Verify the merge** — Run examples · Read diff · Test both rules
- **Protect shared work** — Branch policy · Review · Required checks

**Checkpoint** Can you preserve both requirements in the resolved sentence?

### 4 · Expert

Undo a change already shared using a new revert commit. Explain why collaborators can continue from the existing history.

- **Undo safely** — Revert · Restore · Shared history
- **Find regressions** — Bisect · Small test · First bad commit
- **Release changes** — Tag · Change notes · Rollback

**Checkpoint** Can a teammate pull the reversal without rewriting their branch?

## What to show

Include inputs, outputs and a short explanation of how the work grows as the input increases.

## Check your understanding

You stage a file and then edit it again. What will the next ordinary commit contain?

<details>
<summary>Compare your reasoning</summary>

The staged snapshot. Compare the staged and unstaged differences separately and stage the later edit only if it belongs in the same change.

</details>

## Read further

- [Scott Chacon and Ben Straub · Pro Git](https://git-scm.com/book/en/v2)
- [GitHub Docs · GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow)
- [Git project · status](https://git-scm.com/docs/git-status)

**Continue with** [DevOps](devops.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
