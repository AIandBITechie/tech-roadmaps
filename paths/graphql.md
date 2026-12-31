[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# GraphQL

## A book club reading graph

**Start here**  
Three titles share two authors. Draw which IDs a single batch should request and where the repeated author appears in the result.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/graphql) · [View PDF](../docs/print/graphql.pdf) · [Full-size diagram](../docs/charts/graphql.svg)

![GraphQL flowchart with twelve modules and four checkpoints](../docs/charts/graphql.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Sketch Book and Author types. Write a query for a title and one nested author name. Predict the response shape.

- **Draw a schema** — Object type · Field · Scalar
- **Connect records** — Book · Author · Relationship
- **Request data** — Selection set · Argument · Variable

**Checkpoint** Can you sketch the JSON shape before running a query?

### 2 · Intermediate

Implement field resolvers over arrays and add a missing author case. Decide which fields may be null.

- **Implement resolvers** — Root query · Field lookup · Context
- **Handle absence** — Nullability · Partial data · Error path
- **Reuse selections** — Fragments · Aliases · Variables

**Checkpoint** Does a missing author preserve the permitted book fields?

### 3 · Advanced

Count lookups while returning 20 books. Batch author IDs within a request and preserve order when matching results.

- **Control lookups** — N+1 count · Batched load · Result order
- **Page through books** — Cursor · Edges · Page info
- **Authorize fields** — Caller scope · Record access · Request cache

**Checkpoint** Do three titles sharing two authors need only two distinct lookups?

### 4 · Expert

Test partial errors, pagination and work limits. Make an additive schema change and describe how clients migrate from the earlier field.

- **Limit query work** — Depth · Complexity · Time budget
- **Evolve types** — Additive change · Deprecation · Usage tracking
- **Verify clients** — Persisted examples · Schema checks · Latency

**Checkpoint** Can a prior client run unchanged during the migration?

## What to show

Keep a successful example and one failure with the visible recovery step. Include a reproduction checklist.

## Check your understanding

Why does one request still trigger 21 storage calls?

<details>
<summary>Compare your reasoning</summary>

A list lookup can be followed by a resolver lookup for each of 20 books. Batch or preload related records and measure calls after the change.

</details>

## Read further

- [GraphQL community · queries](https://graphql.org/learn/queries/)
- [Microsoft Azure Architecture Center · API design](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design)

**Continue with** [Backend](backend.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
