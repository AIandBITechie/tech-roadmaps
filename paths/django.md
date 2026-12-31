[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# Django

## A registration desk that sends one confirmation

**Start here**  
An event has one place left. Submit twice for the same person, then once for a second person. Require one registration and one seat consumed.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/django) · [View PDF](../docs/print/django.pdf) · [Full-size diagram](../docs/charts/django.svg)

![Django flowchart with twelve modules and four checkpoints](../docs/charts/django.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Model an event and a registration. Define the participant and event pair that must be unique.

- **Build a project** — Settings · URL routing · Views
- **Model registration** — Foreign keys · Event capacity · Unique pairs
- **Create migrations** — Schema change · Test database · Sample records

**Checkpoint** Does the model distinguish people with identical names?

### 2 · Intermediate

Create a form and back it with a database constraint. Test repeated requests from a single participant.

- **Accept a form** — Validation · CSRF protection · Error display
- **Store records** — QuerySet · Save operation · Constraint handling
- **Verify requests** — Test client · Repeat submission · Full session

**Checkpoint** Can one participant register only once per event?

### 3 · Advanced

Group capacity changes with registration in an atomic block. Arrange follow-up work only after commit and force a rollback.

- **Protect capacity** — Atomic block · Row locks · Conditional update
- **Delay notifications** — on_commit · Rollback · Task scheduling
- **Test concurrency** — Last seat · Two writers · Final count

**Checkpoint** Can a rolled-back registration produce no confirmation?

### 4 · Expert

Compare a post-commit callback with a durable outbox under worker failure. Exercise two simultaneous registrations for the last seat.

- **Strengthen delivery** — Outbox record · Worker retry · Delivery identity
- **Reduce queries** — Related objects · Prefetch · Query count
- **Operate changes** — Migration plan · Backup · Recovery test

**Checkpoint** Can a stopped worker resume without losing or duplicating a receipt?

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
