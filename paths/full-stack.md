[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# Full Stack

## A volunteer shift board

**Start here**  
Two editors open version 4. The first saves version 5. The second should receive a conflict and keep a recoverable draft.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/full-stack) · [View PDF](../docs/print/full-stack.pdf) · [Full-size diagram](../docs/charts/full-stack.svg)

![Full Stack flowchart with twelve modules and four checkpoints](../docs/charts/full-stack.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Draw one form, the request it sends and the row that would be stored. Identify who may edit the shift.

- **Trace one shift** — Form · HTTP request · Database row
- **Choose boundaries** — Client validation · Server rules · Storage constraints
- **Model access** — Member · Organizer · Owner

**Checkpoint** Can you trace one field from the input to its stored value?

### 2 · Intermediate

Build a vertical slice that creates a shift and lists it after reload. Validate on the server and display errors near the field.

- **Build the API** — Create route · List endpoint · Error schema
- **Persist changes** — Primary key · Migration · Unique constraint
- **Connect the UI** — Async submit · Inline errors · Reload

**Checkpoint** Does the same shift appear exactly once after refresh?

### 3 · Advanced

Have two browser sessions edit one shift. Include a version in updates and show a conflict without erasing either draft.

- **Manage edits** — Version field · Conditional update · Conflict message
- **Secure the flow** — Session · Authorization · Output encoding
- **Test end to end** — Two sessions · Timeout · Lost acknowledgment

**Checkpoint** Can a second editor recover a draft after a conflicting save?

### 4 · Expert

Release a new optional field across database, service and client. Exercise rollback with an old client and a newer server.

- **Release in steps** — Add field · Compatible server · Updated client
- **Monitor the path** — Trace ID · Failure rate · Query time
- **Roll back** — Client downgrade · Schema compatibility · Reconcile rows

**Checkpoint** Can an older client still use the upgraded service?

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
