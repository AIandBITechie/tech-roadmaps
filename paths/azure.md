[A–Z](../README.md) · [Choose a route](../START.md) · Cloud & operations

# Azure (Microsoft)

## A queue that handles a registration rush

**Start here**  
A fictional queue starts empty. Write one row per minute for three minutes with 50 arrivals and 30 completions each. Expect 60 pending.

Draw components and trace a request on paper. Simulate timing, cost and failure with a table. No cloud subscription is required.

## Roadmap

### 1 · Beginner

Sketch an HTTP intake, queue and worker. Mark the difference between accepting a request and finishing it.

### 2 · Intermediate

Simulate 50 arrivals per minute with workers processing 30. Track the queue after three minutes.

### 3 · Advanced

Add a second worker and a duplicate message. Model completion records, poison messages and a bounded retry policy.

### 4 · Expert

Use queue age and downstream capacity to design scaling rules. Calculate how long a burst takes to clear after demand falls.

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
