[A–Z](../README.md) · [Choose a route](../START.md) · AI & automation

# Vibe Coding

## A generated expense splitter you can explain

**Start here**  
For 7 cents and four people, accept shares 2, 2, 2 and 1 in the documented order. Check both sum and maximum difference.

Write a sample input and a correct answer before using a model. Play the role of the model with response cards if you have no account.

## Roadmap

### 1 · Beginner

Define what happens when 100 cents is shared by three people. Pick a deterministic rule for the last cent before requesting code.

### 2 · Intermediate

Ask for one small local function or write it yourself. Read every line and check the result against your hand calculation.

### 3 · Advanced

Test zero people, negative amounts and a remainder. Reject unnecessary dependencies or permissions and preserve the original examples.

### 4 · Expert

Generate many valid cases and prove that every share is integral, totals are conserved and the largest difference is one cent or less.

## What to show

Save the cases, a baseline result, a changed result and one failure that still needs review.

## Check your understanding

A polished demo shows 33 cents for all three people. What failed?

<details>
<summary>Compare your reasoning</summary>

The shares total 99 cents. Divide into whole cents and distribute the remaining cent by the agreed rule. A valid result is 34, 33 and 33.

</details>

## Read further

- [GitHub Docs · reviewing AI-generated code](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code)
- [Google Engineering Practices · code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html)

**Continue with** [Codex](codex.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
