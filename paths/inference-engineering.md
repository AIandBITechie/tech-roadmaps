[A–Z](../README.md) · [Choose a route](../START.md) · AI & automation

# Inference Engineering

## A queue simulator for mixed-length requests

**Start here**  
Start two requests of lengths 2 and 10 at step 0. A third needs 4 steps. With two slots and no overhead, it can finish at step 6 if admitted promptly.

Write a sample input and a correct answer before using a model. Play the role of the model with response cards if you have no account.

## Roadmap

### 1 · Beginner

Draw a timeline for one prompt. Separate time to the first output token from the time spent producing the rest.

### 2 · Intermediate

Simulate three requests needing 2, 4 and 10 output steps. Compare a fixed batch with admitting waiting work as slots open.

### 3 · Advanced

Add a memory limit for cached state. Track queue delay, throughput and the 95th percentile of first-token latency by request size.

### 4 · Expert

Design admission control for a burst of long prompts. Test starvation of short requests and document the operating point you would choose.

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
