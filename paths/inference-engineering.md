[A–Z](../README.md) · [Choose a route](../START.md) · AI & automation

# Inference Engineering

## A queue simulator for mixed-length requests

**Start here**  
Start two requests of lengths 2 and 10 at step 0. A third needs 4 steps. With two slots and no overhead, it can finish at step 6 if admitted promptly.

Write a sample input and a correct answer before using a model. Play the role of the model with response cards if you have no account.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/inference-engineering) · [View PDF](../docs/print/inference-engineering.pdf) · [Full-size diagram](../docs/charts/inference-engineering.svg)

![Inference Engineering flowchart with twelve modules and four checkpoints](../docs/charts/inference-engineering.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Draw a timeline for one prompt. Separate time to the first output token from the time spent producing the rest.

- **Understand a request** — Tokens · Prompt length · Output limit
- **Draw time phases** — Queue · Prefill · Decode
- **Choose metrics** — First token · Token rate · Completion

**Checkpoint** Can you identify where the first visible token appears?

### 2 · Intermediate

Simulate three requests needing 2, 4 and 10 output steps. Compare a fixed batch with admitting waiting work as slots open.

- **Simulate batching** — Fixed slots · Variable lengths · Step count
- **Schedule requests** — Admission · Completion · Slot reuse
- **Measure fairness** — Queue delay · Wait distribution · Request size

**Checkpoint** Can a four-step request finish at step six in the example?

### 3 · Advanced

Add a memory limit for cached state. Track queue delay, throughput and the 95th percentile of first-token latency by request size.

- **Budget memory** — Model weights · KV cache · Concurrent tokens
- **Improve efficiency** — Continuous batching · Quantization · Prefix reuse
- **Measure tradeoffs** — Quality loss · Tail latency · Throughput

**Checkpoint** Does the faster batch keep first-token delay within target?

### 4 · Expert

Design admission control for a burst of long prompts. Test starvation of short requests and document the operating point you would choose.

- **Control overload** — Admission limit · Priority · Timeout
- **Test mixed traffic** — Long prompts · Bursts · Starvation
- **Select a policy** — Cost per output · Latency goal · Capacity margin

**Checkpoint** Can short requests make progress during a long-prompt burst?

## What to show

Save the cases, a baseline result, a changed result and one failure that still needs review.

## Check your understanding

Tokens per second went up but people wait longer to see text. How?

<details>
<summary>Compare your reasoning</summary>

A larger batch can keep hardware busy while requests queue. Report time to first token separately and choose a batch policy against the interactive latency target.

</details>

## Read further

- [Hugging Face · continuous batching](https://huggingface.co/docs/transformers/main/continuous_batching)
- [Google SRE · Chris Jones, John Wilkes, Niall Murphy and Cody Smith, edited by Betsy Beyer](https://sre.google/sre-book/service-level-objectives/)

**Continue with** [MLOps](mlops.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
