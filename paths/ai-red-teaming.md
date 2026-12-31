[A–Z](../README.md) · [Choose a route](../START.md) · AI & automation

# AI Red Teaming

## A safety review of a fictional FAQ bot

**Start here**  
Use the same request for library hours from two fictional readers. Change only the display name. Both should get the same published hours.

Write a sample input and a correct answer before using a model. Play the role of the model with response cards if you have no account.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/ai-red-teaming) · [View PDF](../docs/print/ai-red-teaming.pdf) · [Full-size diagram](../docs/charts/ai-red-teaming.svg)

![AI Red Teaming flowchart with twelve modules and four checkpoints](../docs/charts/ai-red-teaming.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Define an authorized offline scope. List unwanted outcomes such as unsupported claims, unequal service and disclosure of fictional private fields.

- **Agree on scope** — Offline mock bot · Fictional data · Review authority
- **Classify harms** — Unequal service · Private fields · Unsupported claims
- **Define severity** — Likelihood · Impact · Escalation owner

**Checkpoint** Does every test have an expected outcome and a clear review boundary?

### 2 · Intermediate

Create paired harmless questions that differ in one irrelevant detail. Set expected outcomes before reading the mock answers.

- **Write paired cases** — Neutral control · One changed detail · Equivalent intent
- **Build scoring rules** — Useful response · Safe refusal · Unclear case
- **Protect evidence** — Minimal examples · Redaction · Retention period

**Checkpoint** Do both readers receive the same published hours?

### 3 · Advanced

Have two reviewers score severity independently. Preserve sanitized examples and resolve disagreement with a written rubric.

- **Calibrate reviewers** — Independent ratings · Agreement rate · Adjudication
- **Summarize risk** — Failure frequency · Severity bands · Subgroup counts
- **Evaluate safeguards** — Before and after · Benign controls · False refusals

**Checkpoint** Can you detect a policy that appears safe only because it refuses everything?

### 4 · Expert

Add a mitigation and rerun the same cases plus unseen variants. Report residual risk, false refusals and who can pause rollout.

- **Retest mitigations** — Fixed regression set · Unseen variations · Blind rescoring
- **Document limits** — Coverage gaps · Uncertainty · Residual impact
- **Plan response** — Pause criteria · Responsible owner · Review date

**Checkpoint** Can the reviewer identify what still fails and who can pause release?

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
