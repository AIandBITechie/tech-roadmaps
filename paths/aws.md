[A–Z](../README.md) · [Choose a route](../START.md) · Cloud & operations

# AWS

## A photo-resize pipeline on paper

**Start here**  
Process photo P at version 3 twice and version 4 once. At one output size there should be two distinct results.

Draw components and trace a request on paper. Simulate timing, cost and failure with a table. No cloud subscription is required.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/aws) · [View PDF](../docs/print/aws.pdf) · [Full-size diagram](../docs/charts/aws.svg)

![AWS flowchart with twelve modules and four checkpoints](../docs/charts/aws.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Draw an object store, queue and worker. Label the component allowed to read originals and the one that writes thumbnails.

- **Scope a workload** — Region · Availability Zones · Shared responsibility
- **Store photos** — S3 buckets · Object keys · Version IDs
- **Assign identities** — IAM roles · Policy scope · Read versus write

**Checkpoint** Can the worker read originals without changing them?

### 2 · Intermediate

Simulate three upload events with index cards. Derive an output key from object version and resize settings.

- **Route events** — S3 notifications · SQS messages · Event identity
- **Choose compute** — Lambda functions · Memory sizing · Execution limits
- **Write outputs** — Image variant · Destination prefix · Content metadata

**Checkpoint** Do two versions create two distinct thumbnails?

### 3 · Advanced

Replay a duplicate and a malformed job. Bound retries and move unprocessable work to a separate review queue.

- **Design for repeats** — Idempotency key · Visibility timeout · Conditional writes
- **Handle bad input** — Validation · Retry cap · Dead-letter queue
- **Measure health** — CloudWatch metrics · Queue age · Failed jobs

**Checkpoint** Can one corrupt file be isolated while good jobs finish?

### 4 · Expert

Compare two concurrency limits against backlog age, estimated cost and recovery time after an outage. Keep all resources simulated.

- **Control capacity** — Concurrency ceiling · Burst rate · Downstream quota
- **Estimate cost** — Storage requests · Compute duration · Retention
- **Rehearse recovery** — Version restore · Replay test · Time target

**Checkpoint** Can you clear a simulated backlog within budget?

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
