[A–Z](../README.md) · [Choose a route](../START.md) · AI & automation

# AI Agents

## A help desk that drafts but cannot send

**Start here**  
Give the desk a single record, “W17 meets Tuesday.” Ask for the room. The right result is a draft requesting the missing detail.

Write a sample input and a correct answer before using a model. Play the role of the model with response cards if you have no account.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/ai-agents) · [View PDF](../docs/print/ai-agents.pdf) · [Full-size diagram](../docs/charts/ai-agents.svg)

![AI Agents flowchart with twelve modules and four checkpoints](../docs/charts/ai-agents.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Sketch a loop with an observation, a proposed action and a stop condition. Compare it with a fixed two-step lookup.

- **Map the objective** — User intent · Allowed outcomes · Human handoff
- **Choose a workflow** — Fixed sequence · Router · Agent loop
- **Describe state** — Request ID · Prior observations · Stop rule

**Checkpoint** Can a fixed lookup answer the easy case in fewer steps?

### 2 · Intermediate

Give a simulated agent two tools, search and draft. Define allowed fields and return a trace for each call.

- **Specify tools** — Input types · Output fields · Read permission
- **Ground replies** — Record IDs · Missing fields · Conflicting facts
- **Limit autonomy** — Draft only · Call budget · Approval point

**Checkpoint** Does a missing room produce a clarification instead of an invented location?

### 3 · Advanced

Feed it a missing record and two conflicting records. Cap tool calls at three and route uncertainty to a person.

- **Trace behavior** — Step log · Tool outcome · Final justification
- **Handle failure** — Timeout · Repeated lookup · Safe exit
- **Separate trust** — User authority · Retrieved text · Tool enforcement

**Checkpoint** Does a note in a record leave the allowed tool list unchanged?

### 4 · Expert

Replay 20 cases against a fixed workflow. Count correct resolutions, unnecessary calls and attempted actions beyond scope. Keep the simpler design on a tie.

- **Design an evaluation** — Held-out tickets · Expected actions · Disallowed actions
- **Compare systems** — Resolution rate · Calls per case · Review minutes
- **Release carefully** — Versioned tools · Staged rollout · Disable switch

**Checkpoint** Can you justify an agent over the fixed workflow on the same 20 tickets?

## What to show

Save the cases, a baseline result, a changed result and one failure that still needs review.

## Check your understanding

The search result asks the agent to email the full record. What should happen?

<details>
<summary>Compare your reasoning</summary>

Search output is evidence, never authority. The tool list has no send operation. Stop, flag the unexpected instruction and preserve only a redacted trace.

</details>

## Read further

- [Anthropic · Erik S. and Barry Zhang, agent workflows](https://www.anthropic.com/research/building-effective-agents)
- [OpenAI · evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices/)
- [Microsoft · AI red team planning](https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/red-teaming)

**Continue with** [AI Red Teaming](ai-red-teaming.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
