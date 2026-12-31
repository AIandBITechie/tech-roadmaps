[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# GraphQL

## A book club reading graph

**Start here**  
Three titles share two authors. Draw which IDs a single batch should request and where the repeated author appears in the result.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

### 1 · Beginner

Sketch Book and Author types. Write a query for a title and one nested author name. Predict the response shape.

### 2 · Intermediate

Implement field resolvers over arrays and add a missing author case. Decide which fields may be null.

### 3 · Advanced

Count lookups while returning 20 books. Batch author IDs within a request and preserve order when matching results.

### 4 · Expert

Test partial errors, pagination and work limits. Make an additive schema change and describe how clients migrate from the earlier field.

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
