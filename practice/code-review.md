[A–Z](../README.md) · [Choose a route](../START.md)

# Code Review practice

A change makes a form faster and also edits validation tests, formatting and deployment settings. Choose a response at each step, then open the explanation.

## 1 · What should a reviewer establish first?

A. The user-visible requirement and a case that fails without the fix

B. Whether every variable follows a personal preference

<details>
<summary>Reveal the answer</summary>

**A** — Shared acceptance criteria anchor the review. A reproducible example shows which behavior the patch must change.

</details>

## 2 · How should the unrelated deployment change be treated?

A. Approve it because the unit tests pass

B. Request a separately justified, reviewable change

<details>
<summary>Reveal the answer</summary>

**B** — Different risks need different evidence and owners. Keep the functional patch easy to understand and reverse.

</details>

## 3 · What makes a useful blocking comment?

A. Describe the failing case, impact and expected behavior

B. Say that the implementation feels messy

<details>
<summary>Reveal the answer</summary>

**A** — A concrete example lets the author reproduce the issue, choose an appropriate fix and write a regression test.

</details>

**Your result**  
Count one point for each correct choice. Revisit every missed decision and describe one example where your original answer would fail.

## Reading and credits

- [Google Engineering Practices · code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html)
- [GitHub Docs · GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow)
- [GitHub Docs · reviewing AI-generated code](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
