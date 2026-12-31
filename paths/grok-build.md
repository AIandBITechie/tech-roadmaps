[A–Z](../README.md) · [Choose a route](../START.md) · AI & automation

# Grok Build

## A planned rename with a compatibility check

**Start here**  
Rename an internal function from tally to countLines. A separate consumer still calls tally. Decide what has to stay available.

Write a sample input and a correct answer before using a model. Play the role of the model with response cards if you have no account.

## Roadmap

### 1 · Beginner

List the call sites for a fictional function and one public name that must continue working. Use index cards if the tool is unavailable.

### 2 · Intermediate

Prepare a plan-mode request that separates internal renaming from public compatibility. Reject unrelated cleanup before editing.

### 3 · Advanced

Review a sample diff for comments, examples and tests that silently changed behavior. Exercise both names against identical inputs.

### 4 · Expert

Compare a single broad task with staged patches. Score overlooked callers, rollback difficulty and independent test evidence.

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
