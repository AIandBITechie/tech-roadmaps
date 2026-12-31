[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# ASP.NET Core

## A reading-list API with isolated exports

**Start here**  
Give reader A book 7 and reader B book 8. A request by B for book 7 must reveal no book data.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

### 1 · Beginner

Map a GET endpoint that returns one book by ID. Write down the difference between a missing book and a blank title.

### 2 · Intermediate

Inject a repository into a route handler. Return typed outcomes and validate a create request.

### 3 · Advanced

Group routes and enforce owner checks on every read and write. Pass cancellation into a slow export.

### 4 · Expert

Run concurrent integration tests for two fictional owners. Measure memory during export and confirm canceled requests release resources.

## What to show

Keep a successful example and one failure with the visible recovery step. Include a reproduction checklist.

## Check your understanding

Why does a shared list in a singleton break a two-user test?

<details>
<summary>Compare your reasoning</summary>

Shared mutable state outlives individual requests. Separate durable records by owner, enforce checks on access and choose service lifetimes that match the work.

</details>

## Read further

- [Microsoft Learn · Minimal APIs](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/minimal-apis/overview)
- [Microsoft Azure Architecture Center · API design](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design)
- [OWASP · authorization checks](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

**Continue with** [Spring Boot](spring-boot.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
