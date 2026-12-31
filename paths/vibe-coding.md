[A–Z](../README.md) · [Choose a route](../START.md) · AI & automation

# Vibe Coding

## A generated expense splitter you can explain

**Start here**  
For 7 cents and four people, accept shares 2, 2, 2 and 1 in the documented order. Check both sum and maximum difference.

Write a sample input and a correct answer before using a model. Play the role of the model with response cards if you have no account.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/vibe-coding) · [View PDF](../docs/print/vibe-coding.pdf) · [Full-size diagram](../docs/charts/vibe-coding.svg)

![Vibe Coding flowchart with twelve modules and four checkpoints](../docs/charts/vibe-coding.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Define what happens when 100 cents is shared by three people. Pick a deterministic rule for the last cent before requesting code.

- **Specify the task** — Whole cents · Participant count · Allowed inputs
- **Write examples** — Exact split · Remainder · Zero people
- **Define fairness** — Tie order · Conserved sum · Maximum difference

**Checkpoint** Can you split 100 cents among three people before seeing code?

### 2 · Intermediate

Ask for one small local function or write it yourself. Read every line and check the result against your hand calculation.

- **Request one function** — Inputs · Output · No dependencies
- **Review each line** — Integer division · Modulo · Loop bounds
- **Check outputs** — 34 and two 33s · Seven cents · One person

**Checkpoint** Can you explain where each remaining cent goes?

### 3 · Advanced

Test zero people, negative amounts and a remainder. Reject unnecessary dependencies or permissions and preserve the original examples.

- **Test bad inputs** — Negative total · Zero people · Fractional cents
- **Review scope** — Permissions · Packages · Unexpected writes
- **Build a test set** — Boundary values · Large inputs · Fixed expectations

**Checkpoint** Can a polished result still be rejected when its shares sum to 99?

### 4 · Expert

Generate many valid cases and prove that every share is integral, totals are conserved and the largest difference is one cent or less.

- **Verify properties** — Integral shares · Exact sum · Bounded spread
- **Compare alternatives** — Generated examples · Independent solution · Review effort
- **Ship responsibly** — Documented assumptions · Small change · Reversal

**Checkpoint** Does every valid case preserve the total with at most one cent of difference?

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
