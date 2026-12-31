[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# Spring Boot

## A seat transfer that succeeds or fails as a unit

**Start here**  
Move one registration from A to a full B. Reject the transfer and verify the original registration still exists in A.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

### 1 · Beginner

Map a controller, service and repository. Trace the two updates needed to move a booking between sessions.

### 2 · Intermediate

Place the transfer inside a transaction on the service boundary. Force the destination update to fail and inspect the original seat.

### 3 · Advanced

Test rollback behavior for the exceptions your code actually raises. Exercise calls through the managed bean and compare internal calls.

### 4 · Expert

Race two transfers into the same remaining seat. Choose a locking or conditional-write strategy and measure retries under contention.

## What to show

Keep a successful example and one failure with the visible recovery step. Include a reproduction checklist.

## Check your understanding

Why might a transactional annotation on an internal helper have no effect?

<details>
<summary>Compare your reasoning</summary>

With proxy-based interception, a call from another method on the same instance can bypass the proxy. Put the boundary on the externally invoked service operation and verify rollback.

</details>

## Read further

- [Spring team · transaction management](https://spring.io/guides/gs/managing-transactions)
- [Dev.java · values in maps](https://dev.java/learn/api/collections-framework/maps-and-lambdas/)
- [PostgreSQL Global Development Group · transactions](https://www.postgresql.org/docs/current/tutorial-transactions.html)

**Continue with** [SQL](sql.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
