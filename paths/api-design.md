[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# API Design

## A reservation service safe to retry

**Start here**  
Use reservation key T5 twice for seat B2, then once for C1. Expect one booking and an explicit conflict on the changed request.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

### 1 · Beginner

Name the resource and write example requests for creating and reading one reservation. Distinguish malformed input from missing data.

### 2 · Intermediate

Describe fields and responses in OpenAPI. Include one success, one validation error and a stable identifier.

### 3 · Advanced

Specify an idempotency key scoped to caller and operation. Store the request fingerprint and outcome together with the reservation.

### 4 · Expert

Race two matching requests and one conflicting reuse of the key. Document retention, in-progress responses and compatibility for existing clients.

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
