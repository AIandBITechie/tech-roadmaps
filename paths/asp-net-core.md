[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# ASP.NET Core

## A reading-list API with isolated exports

**Start here**  
Give reader A book 7 and reader B book 8. A request by B for book 7 must reveal no book data.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/asp-net-core) · [View PDF](../docs/print/asp-net-core.pdf) · [Full-size diagram](../docs/charts/asp-net-core.svg)

![ASP.NET Core flowchart with twelve modules and four checkpoints](../docs/charts/asp-net-core.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Map a GET endpoint that returns one book by ID. Write down the difference between a missing book and a blank title.

- **Set up the API** — Project structure · Route handlers · HTTP verbs
- **Bind input** — Route parameters · Query values · JSON bodies
- **Shape results** — Typed responses · Validation errors · Problem details

**Checkpoint** Do missing books and invalid titles produce distinct outcomes?

### 2 · Intermediate

Inject a repository into a route handler. Return typed outcomes and validate a create request.

- **Separate services** — Dependency injection · Service lifetimes · Repository interface
- **Store records** — Entity keys · EF Core queries · Async operations
- **Check contracts** — DTO mapping · OpenAPI output · Integration tests

**Checkpoint** Can you swap the repository for a fake without editing route logic?

### 3 · Advanced

Group routes and enforce owner checks on every read and write. Pass cancellation into a slow export.

- **Protect records** — Claims · Policy checks · Owner filters
- **Stream exports** — Async enumeration · Response writes · Cancellation token
- **Observe requests** — Structured logs · Trace IDs · Duration

**Checkpoint** Does reader B receive no record data for reader A’s book?

### 4 · Expert

Run concurrent integration tests for two fictional owners. Measure memory during export and confirm canceled requests release resources.

- **Exercise isolation** — Parallel users · Scoped contexts · Data cleanup
- **Profile pressure** — Allocation rate · Throughput · Concurrent exports
- **Operate safely** — Health endpoints · Graceful stop · Regression checks

**Checkpoint** Can a canceled export release its resources while another reader keeps working?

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
