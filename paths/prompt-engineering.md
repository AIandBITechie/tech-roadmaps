[A–Z](../README.md) · [Choose a route](../START.md) · AI & automation

# Prompt Engineering

## A ticket classifier that knows when to abstain

**Start here**  
Classify “I cannot sign in”, “Where is my receipt?” and “Can someone help?” as access, billing and unknown. Write a rule for mixed requests.

Write a sample input and a correct answer before using a model. Play the role of the model with response cards if you have no account.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/prompt-engineering) · [View PDF](../docs/print/prompt-engineering.pdf) · [Full-size diagram](../docs/charts/prompt-engineering.svg)

![Prompt Engineering flowchart with twelve modules and four checkpoints](../docs/charts/prompt-engineering.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Define three allowed labels and an unknown category. Label five brief messages by hand and explain borderline cases.

- **Define labels** — Access · Billing · Unknown
- **Mark examples** — Positive case · Counterexample · Ambiguity
- **Set priorities** — Mixed requests · Missing facts · Escalation

**Checkpoint** Can you assign a label to each sample and justify uncertainty?

### 2 · Intermediate

Write instructions with an input boundary, one positive example, one counterexample and a small output schema.

- **Write instructions** — Task · Input boundary · Constraints
- **Define output** — Schema · Allowed values · Reason field
- **Choose examples** — Typical · Borderline · Unanswerable

**Checkpoint** Can a reader check a response without guessing the format?

### 3 · Advanced

Compare two prompt versions on a held-out set. Count invalid structure, wrong categories and avoidable abstentions separately.

- **Evaluate variants** — Fixed test set · Blind labels · Version ID
- **Classify errors** — Invalid structure · Wrong label · False abstention
- **Vary wording** — Paraphrase · Language · Length

**Checkpoint** Does the improvement hold on messages outside the prompt?

### 4 · Expert

Run a blind comparison on paraphrases and multilingual examples. Keep an error log and reject changes that improve averages while harming a critical class.

- **Measure reliability** — Repeat trials · Class recall · Cost per case
- **Compare prompts** — Matched inputs · Quality threshold · Regression gate
- **Document changes** — Prompt history · Model version · Rollback

**Checkpoint** Can you prevent a global gain from hiding failure in a critical class?

## What to show

Save the cases, a baseline result, a changed result and one failure that still needs review.

## Check your understanding

A longer prompt gets every demonstration right. How much confidence should you place in it?

<details>
<summary>Compare your reasoning</summary>

Demonstrations are visible during prediction. Evaluate unseen cases with fixed labels, keep the scoring rule constant and inspect which errors changed.

</details>

## Read further

- [OpenAI · prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering/)
- [OpenAI · evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices/)

**Continue with** [AI Agents](ai-agents.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
