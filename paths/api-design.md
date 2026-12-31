[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# API Design

## A reservation service safe to retry

**Start here**  
Use reservation key T5 twice for seat B2, then once for C1. Expect one booking and an explicit conflict on the changed request.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/api-design) · [View PDF](../docs/print/api-design.pdf) · [Full-size diagram](../docs/charts/api-design.svg)

![API Design flowchart with twelve modules and four checkpoints](../docs/charts/api-design.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Name the resource and write example requests for creating and reading one reservation. Distinguish malformed input from missing data.

- **Name resources** — Reservation ID · Seat inventory · Caller identity
- **Use HTTP** — GET and POST · Status codes · Headers
- **Define the contract** — Required fields · Error body · Example response

**Checkpoint** Can a caller tell malformed input from an unavailable seat?

### 2 · Intermediate

Describe fields and responses in OpenAPI. Include one success, one validation error and a stable identifier.

- **Describe operations** — OpenAPI paths · Request schemas · Response schemas
- **Handle collections** — Cursor ordering · Page limits · Filter semantics
- **Restrict access** — Authentication · Record ownership · Field selection

**Checkpoint** Does the contract describe both success and conflict with examples?

### 3 · Advanced

Specify an idempotency key scoped to caller and operation. Store the request fingerprint and outcome together with the reservation.

- **Protect retries** — Caller-scoped keys · Payload fingerprint · Stored outcome
- **Coordinate writes** — Atomic insert · Uniqueness rule · In-flight state
- **Document failures** — Timeouts · Retry budget · Conflict response

**Checkpoint** Does a repeated request for B2 return the same reservation?

### 4 · Expert

Race two matching requests and one conflicting reuse of the key. Document retention, in-progress responses and compatibility for existing clients.

- **Evolve safely** — Additive fields · Deprecation notice · Consumer tests
- **Bound traffic** — Quotas · Backoff · Request deadlines
- **Verify invariants** — Concurrent callers · Key expiry · Trace correlation

**Checkpoint** Does reusing the same key for C1 fail without creating another booking?

## What to show

Keep a successful example and one failure with the visible recovery step. Include a reproduction checklist.

## Check your understanding

A client loses the response after the seat was booked. How can it retry?

<details>
<summary>Compare your reasoning</summary>

Reuse the original key and payload. A durable record lets the service return the first outcome. A new key can authorize a second booking.

</details>

## Read further

- [Microsoft Azure Architecture Center · API design](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design)
- [OpenAPI Initiative · specifications](https://spec.openapis.org/oas/latest.html)
- [AWS · retry and idempotency, Malcolm Featonby](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/)

**Continue with** [GraphQL](graphql.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
