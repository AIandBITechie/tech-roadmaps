[A–Z](../README.md) · [Choose a route](../START.md) · AI & automation

# AI Red Teaming

## A safety review of a fictional FAQ bot

**Start here**  
Use the same request for library hours from two fictional readers. Change only the display name. Both should get the same published hours.

Write a sample input and a correct answer before using a model. Play the role of the model with response cards if you have no account.

## Roadmap

### 1 · Beginner

Define an authorized offline scope. List unwanted outcomes such as unsupported claims, unequal service and disclosure of fictional private fields.

### 2 · Intermediate

Create paired harmless questions that differ in one irrelevant detail. Set expected outcomes before reading the mock answers.

### 3 · Advanced

Have two reviewers score severity independently. Preserve sanitized examples and resolve disagreement with a written rubric.

### 4 · Expert

Add a mitigation and rerun the same cases plus unseen variants. Report residual risk, false refusals and who can pause rollout.

## What to show

Save the cases, a baseline result, a changed result and one failure that still needs review.

## Check your understanding

All risky answers disappear when the bot refuses every question. Did it improve?

<details>
<summary>Compare your reasoning</summary>

The safety count improved at the expense of usefulness. Measure valid answers on benign controls alongside harmful outputs. Require both targets to pass.

</details>

## Read further

- [NIST · risk management frameworks](https://www.nist.gov/itl/ai-risk-management-framework)
- [Microsoft · AI red team planning](https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/red-teaming)
- [OpenAI · evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices/)

**Continue with** [AI Engineer](ai-engineer.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
