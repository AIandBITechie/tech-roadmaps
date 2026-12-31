[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# Django

## A registration desk that sends one confirmation

**Start here**  
An event has one place left. Submit twice for the same person, then once for a second person. Require one registration and one seat consumed.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

### 1 · Beginner

Model an event and a registration. Define the participant and event pair that must be unique.

### 2 · Intermediate

Create a form and back it with a database constraint. Test repeated requests from a single participant.

### 3 · Advanced

Group capacity changes with registration in an atomic block. Arrange follow-up work only after commit and force a rollback.

### 4 · Expert

Compare a post-commit callback with a durable outbox under worker failure. Exercise two simultaneous registrations for the last seat.

## What to show

Keep a successful example and one failure with the visible recovery step. Include a reproduction checklist.

## Check your understanding

A confirmation arrived for a registration that rolled back. How could this happen?

<details>
<summary>Compare your reasoning</summary>

A message sent inside the transaction can outlive a failed commit. Defer dispatch until commit. For reliable retry, persist a delivery record in the transaction.

</details>

## Read further

- [Django contributors · database transactions](https://docs.djangoproject.com/en/stable/topics/db/transactions/)
- [PostgreSQL Global Development Group · SQL tutorial](https://www.postgresql.org/docs/current/tutorial-sql.html)
- [PostgreSQL Global Development Group · transactions](https://www.postgresql.org/docs/current/tutorial-transactions.html)

**Continue with** [Backend](backend.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
