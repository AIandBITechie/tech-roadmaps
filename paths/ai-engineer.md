[A–Z](../README.md) · [Choose a route](../START.md) · AI & automation

# AI Engineer

## A handbook assistant that cites its evidence

**Start here**  
Card R2 says “Returns accepted for 10 days.” Card R3 discusses exchanges only. Ask about cash refunds and check that the assistant declines to guess.

Write a sample input and a correct answer before using a model. Play the role of the model with response cards if you have no account.

## Roadmap

### 1 · Beginner

Write five fictional policies, one per card. Answer one question by quoting only the matching card ID and a short fact.

### 2 · Intermediate

Build keyword retrieval over the cards. Return “insufficient evidence” when no card supports an answer.

### 3 · Advanced

Label questions by answerability. Score retrieval separately from whether each generated claim follows from the selected text.

### 4 · Expert

Compare retrieval settings on unseen paraphrases. Plot grounded answers against response time and set a minimum abstention rate for unsupported cases.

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
