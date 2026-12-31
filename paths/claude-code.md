[A–Z](../README.md) · [Choose a route](../START.md) · AI & automation

# Claude Code

## A focused refactor with reviewable evidence

**Start here**  
An invoice helper maps 0 to 0 and 1250 cents to a 125-cent fee. Keep rounding unchanged and reject edits outside the helper and its tests.

Write a sample input and a correct answer before using a model. Play the role of the model with response cards if you have no account.

## Roadmap

### 1 · Beginner

In a disposable copy, identify one repeated calculation and write down its current outputs. A paper walkthrough works too.

### 2 · Intermediate

Give Claude Code a narrow plan request with allowed paths, examples and a test command. Review the proposed file list.

### 3 · Advanced

Compare its patch with your expected behavior. Check that a negative and a boundary test would fail on the original bug.

### 4 · Expert

Run the task against two different contexts. Compare unnecessary edits, test quality and review time before adopting reusable project guidance.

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
