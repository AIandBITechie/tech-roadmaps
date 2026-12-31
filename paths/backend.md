[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# Backend

## A lending desk with one last copy

**Start here**  
Start with inventory 1. Two callers submit at noon. After both finish, require one confirmed loan and a balance of zero.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/backend) · [View PDF](../docs/print/backend.pdf) · [Full-size diagram](../docs/charts/backend.svg)

![Backend flowchart with twelve modules and four checkpoints](../docs/charts/backend.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Trace a request through validation, a business rule and storage. Write the inventory count before and after borrowing.

- **Trace a request** — URL and method · Headers · Response
- **Define lending** — Book ID · Copy ID · Loan state
- **Validate input** — Types · Required values · Error messages

**Checkpoint** Can you reject a bad request before changing inventory?

### 2 · Intermediate

Create a small loan service. Keep availability and the new loan in a single transaction.

- **Structure the code** — Router · Service · Repository
- **Persist a loan** — Tables · Foreign keys · Transaction
- **Test the API** — Create · Read · Return

**Checkpoint** Does a successful loan reduce inventory once?

### 3 · Advanced

Submit two checkouts for one copy. Use a conditional update and check how many records changed before confirming a loan.

- **Prevent races** — Conditional update · Affected rows · Rollback
- **Secure records** — Signed-in user · Owner scope · Audit fields
- **Recover retries** — Request key · Stored result · Expiry

**Checkpoint** Can two simultaneous borrowers claim only one copy?

### 4 · Expert

Add a retry identifier, measure contention and demonstrate recovery after a failure between commit and response.

- **Tune queries** — Index choice · Query plan · Pool limit
- **Observe failures** — Request trace · Error ratio · Tail latency
- **Test recovery** — Lost response · Retry storm · Reconciliation

**Checkpoint** Can you recover after commit without issuing a second loan?

## What to show

Keep a successful example and one failure with the visible recovery step. Include a reproduction checklist.

## Check your understanding

Why can two readers both see one available copy?

<details>
<summary>Compare your reasoning</summary>

An earlier read does not reserve inventory. Make the decrement conditional on a positive count inside the transaction and allow only the winner to create a loan.

</details>

## Read further

- [MDN contributors · server-side programming](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/First_steps/Introduction)
- [Microsoft Azure Architecture Center · API design](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design)
- [PostgreSQL Global Development Group · transactions](https://www.postgresql.org/docs/current/tutorial-transactions.html)

**Continue with** [System Design](system-design.md) · [Five more questions](../questions/backend.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
