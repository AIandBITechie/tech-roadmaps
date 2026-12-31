[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# Full Stack

## A volunteer shift board

**Start here**  
Two editors open version 4. The first saves version 5. The second should receive a conflict and keep a recoverable draft.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

### 1 · Beginner

Draw one form, the request it sends and the row that would be stored. Identify who may edit the shift.

### 2 · Intermediate

Build a vertical slice that creates a shift and lists it after reload. Validate on the server and display errors near the field.

### 3 · Advanced

Have two browser sessions edit one shift. Include a version in updates and show a conflict without erasing either draft.

### 4 · Expert

Release a new optional field across database, service and client. Exercise rollback with an old client and a newer server.

## What to show

Keep a successful example and one failure with the visible recovery step. Include a reproduction checklist.

## Check your understanding

Why is disabling the Save button insufficient to prevent duplicate rows?

<details>
<summary>Compare your reasoning</summary>

Other tabs and network retries can still submit. Enforce the business uniqueness rule or a stable request key at the storage boundary.

</details>

## Read further

- [Full Stack Open · Matti Luukkainen, Kalle Ilves, Jami Kousa, Terveystalo, Smartly and the University of Helsinki team](https://fullstackopen.com/en/)
- [Microsoft Azure Architecture Center · API design](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design)

**Continue with** [Backend](backend.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
