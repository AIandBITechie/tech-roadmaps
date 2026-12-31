[A–Z](../README.md) · [Choose a route](../START.md) · AI & automation

# Codex

## A repository guide that prevents accidental scope changes

**Start here**  
The root uses a project-wide check. The reporting folder also requires a five-row totals check. Write what must pass for a change in that folder.

Write a sample input and a correct answer before using a model. Play the role of the model with response cards if you have no account.

## Roadmap

### 1 · Beginner

Write one issue with a failing example, allowed files and an observable success condition. Use a throwaway local project.

### 2 · Intermediate

Draft a short AGENTS.md with setup and test commands. Compare root guidance with a more specific instruction in a subdirectory.

### 3 · Advanced

Request a small patch and inspect both changed files and omitted tests. Reproduce the result independently in a clean copy.

### 4 · Expert

Compare two runs from different working directories. Record applicable instructions, command evidence and when human approval is needed.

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
