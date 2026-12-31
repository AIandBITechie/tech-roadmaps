[A–Z](../README.md) · [Choose a route](../START.md) · AI & automation

# AI Engineer

## A handbook assistant that cites its evidence

**Start here**  
Card R2 says “Returns accepted for 10 days.” Card R3 discusses exchanges only. Ask about cash refunds and check that the assistant declines to guess.

Write a sample input and a correct answer before using a model. Play the role of the model with response cards if you have no account.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/ai-engineer) · [View PDF](../docs/print/ai-engineer.pdf) · [Full-size diagram](../docs/charts/ai-engineer.svg)

![AI Engineer flowchart with twelve modules and four checkpoints](../docs/charts/ai-engineer.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Write five fictional policies, one per card. Answer one question by quoting only the matching card ID and a short fact.

- **Define answer rules** — Allowed claims · Required citations · Abstention
- **Prepare evidence** — Document IDs · Short passages · Source dates
- **Build a baseline** — Word matching · Top results · Manual checks

**Checkpoint** Can the system decline a refund question that only mentions returns?

### 2 · Intermediate

Build keyword retrieval over the cards. Return “insufficient evidence” when no card supports an answer.

- **Retrieve context** — Embeddings · Similarity ranking · Metadata filters
- **Assemble a request** — Instruction boundaries · Context budget · Output schema
- **Validate the answer** — Required fields · Citation IDs · Unknown response

**Checkpoint** Does every cited ID belong to the returned evidence?

### 3 · Advanced

Label questions by answerability. Score retrieval separately from whether each generated claim follows from the selected text.

- **Score retrieval** — Recall at k · Ranking errors · Missing sources
- **Score generation** — Claim support · Answer relevance · False certainty
- **Test conditions** — Conflicting policies · Stale versions · Paraphrases

**Checkpoint** Can you separate a missed passage from a claim the model invented?

### 4 · Expert

Compare retrieval settings on unseen paraphrases. Plot grounded answers against response time and set a minimum abstention rate for unsupported cases.

- **Tune the service** — Reranking · Cache scope · Latency budget
- **Manage releases** — Dataset version · Model comparison · Regression gate
- **Monitor quality** — Redacted logs · Review queue · Rollback threshold

**Checkpoint** Does the new version improve grounded answers on unseen cases at the same latency?

## What to show

Save the cases, a baseline result, a changed result and one failure that still needs review.

## Check your understanding

The correct paragraph was retrieved but the answer invented a deadline. Where is the fault?

<details>
<summary>Compare your reasoning</summary>

Retrieval succeeded on that case. Check the answer against the paragraph at claim level, reject the deadline and add the case to the generation tests.

</details>

## Read further

- [OpenAI · evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices/)
- [Anthropic · Erik S. and Barry Zhang, agent workflows](https://www.anthropic.com/research/building-effective-agents)

**Continue with** [Inference Engineering](inference-engineering.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
