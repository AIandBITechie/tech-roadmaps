[A–Z](../README.md) · [Choose a route](../START.md) · Cloud & operations

# Azure (Microsoft)

## A queue that handles a registration rush

**Start here**  
A fictional queue starts empty. Write one row per minute for three minutes with 50 arrivals and 30 completions each. Expect 60 pending.

Draw components and trace a request on paper. Simulate timing, cost and failure with a table. No cloud subscription is required.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/azure) · [View PDF](../docs/print/azure.pdf) · [Full-size diagram](../docs/charts/azure.svg)

![Azure (Microsoft) flowchart with twelve modules and four checkpoints](../docs/charts/azure.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Sketch an HTTP intake, queue and worker. Mark the difference between accepting a request and finishing it.

- **Map resources** — Subscription · Resource group · Region
- **Identify services** — HTTP ingress · Storage queues · Worker function
- **Protect access** — Managed identity · Role scope · Secrets policy

**Checkpoint** Can you distinguish acceptance from completion?

### 2 · Intermediate

Simulate 50 arrivals per minute with workers processing 30. Track the queue after three minutes.

- **Model throughput** — Arrival rate · Service rate · Backlog
- **Describe a message** — Request ID · Schema version · Timestamp
- **Process safely** — Visibility window · Completion record · Retry

**Checkpoint** Do 150 arrivals and 90 completions leave 60 queued?

### 3 · Advanced

Add a second worker and a duplicate message. Model completion records, poison messages and a bounded retry policy.

- **Absorb bursts** — Scale triggers · Worker limits · Cold starts
- **Isolate failures** — Poison queue · Attempt count · Replay
- **Track delays** — Queue age · Application Insights · Correlation ID

**Checkpoint** Can you trace a retried request to one completion?

### 4 · Expert

Use queue age and downstream capacity to design scaling rules. Calculate how long a burst takes to clear after demand falls.

- **Choose messaging** — Storage Queues · Service Bus · Ordering needs
- **Test outages** — Regional failure · Recovery target · Draining time
- **Balance cost** — Idle capacity · Peak demand · Service limits

**Checkpoint** Does spare capacity explain a six-minute recovery?

## What to show

Show a normal trace, a failure timeline and a recovery check. Label estimates separately from real measurements.

## Check your understanding

Two workers together process 60 per minute. If arrivals stay at 50, how long to clear 60 queued items?

<details>
<summary>Compare your reasoning</summary>

Spare capacity is 10 per minute. With constant rates and no retries, it takes six minutes. The total processing rate alone overstates recovery speed.

</details>

## Read further

- [Microsoft Azure Architecture Center · queues](https://learn.microsoft.com/en-us/azure/architecture/patterns/queue-based-load-leveling)
- [Microsoft · cloud design patterns](https://learn.microsoft.com/en-us/azure/architecture/patterns/)
- [AWS · handling duplicate messages](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues-at-least-once-delivery.html)

**Continue with** [AWS](aws.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
