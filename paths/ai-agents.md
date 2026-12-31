[A–Z](../README.md) · [Choose a route](../START.md) · AI & automation

# AI Agents

## A help desk that drafts but cannot send

**Start here**  
Give the desk a single record, “W17 meets Tuesday.” Ask for the room. The right result is a draft requesting the missing detail.

Write a sample input and a correct answer before using a model. Play the role of the model with response cards if you have no account.

## Roadmap

### 1 · Beginner

Sketch a loop with an observation, a proposed action and a stop condition. Compare it with a fixed two-step lookup.

### 2 · Intermediate

Give a simulated agent two tools, search and draft. Define allowed fields and return a trace for each call.

### 3 · Advanced

Feed it a missing record and two conflicting records. Cap tool calls at three and route uncertainty to a person.

### 4 · Expert

Replay 20 cases against a fixed workflow. Count correct resolutions, unnecessary calls and attempted actions beyond scope. Keep the simpler design on a tie.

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
