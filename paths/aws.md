[A–Z](../README.md) · [Choose a route](../START.md) · Cloud & operations

# AWS

## A photo-resize pipeline on paper

**Start here**  
Process photo P at version 3 twice and version 4 once. At one output size there should be two distinct results.

Draw components and trace a request on paper. Simulate timing, cost and failure with a table. No cloud subscription is required.

## Roadmap

### 1 · Beginner

Draw an object store, queue and worker. Label the component allowed to read originals and the one that writes thumbnails.

### 2 · Intermediate

Simulate three upload events with index cards. Derive an output key from object version and resize settings.

### 3 · Advanced

Replay a duplicate and a malformed job. Bound retries and move unprocessable work to a separate review queue.

### 4 · Expert

Compare two concurrency limits against backlog age, estimated cost and recovery time after an outage. Keep all resources simulated.

## What to show

Show a normal trace, a failure timeline and a recovery check. Label estimates separately from real measurements.

## Check your understanding

Two deliveries refer to the same object name. Can you discard one?

<details>
<summary>Compare your reasoning</summary>

Only if the object version and transformation also match. Reusing a name after an upload can otherwise cause a legitimate resize to be skipped.

</details>

## Read further

- [AWS · Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html)
- [Microsoft · cloud design patterns](https://learn.microsoft.com/en-us/azure/architecture/patterns/)
- [AWS · handling duplicate messages](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues-at-least-once-delivery.html)

**Continue with** [Terraform](terraform.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
