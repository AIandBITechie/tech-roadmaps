[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# Angular

## A workshop form with conditional validation

**Start here**  
Switch an in-person booking with room B4 to online. The submitted online record must not retain a stale room assignment.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/angular) · [View PDF](../docs/print/angular.pdf) · [Full-size diagram](../docs/charts/angular.svg)

![Angular flowchart with twelve modules and four checkpoints](../docs/charts/angular.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Create typed controls for attendance mode and room number. Explain why an untouched field might still be invalid.

- **Prepare components** — Templates · Bindings · Dependency injection
- **Define form types** — FormControl · FormGroup · Typed values
- **Render choices** — Attendance mode · Room input · Visible labels

**Checkpoint** Can you describe when a room is required without consulting the template?

### 2 · Intermediate

Group the controls in a reactive form. Require a room only for in-person workshops and associate errors with their fields.

- **Validate input** — Required checks · Custom validators · Control status
- **Update rules** — Value changes · Clear validators · Recompute validity
- **Display errors** — Dirty and touched · Inline help · Focus handling

**Checkpoint** Does switching online remove the room requirement immediately?

### 3 · Advanced

When the mode changes, recompute validity. Test both directions and cancel obsolete availability checks.

- **Check availability** — Observables · Debounce · Latest request
- **Shape payloads** — Disabled controls · Raw values · DTO mapping
- **Test interactions** — Delayed response · Mode reversal · Pending submission

**Checkpoint** Can a late room response block a valid online booking?

### 4 · Expert

Separate the server payload from the form model. Test double submission, delayed validation and restoring an old draft after a schema change.

- **Manage drafts** — Schema versions · Migration defaults · Restore tests
- **Guard submission** — Duplicate clicks · Idempotency keys · Server errors
- **Scale the form** — Reusable controls · Change detection · Accessibility tests

**Checkpoint** Can an old draft be submitted once under the new rules?

## What to show

Keep a successful example and one failure with the visible recovery step. Include a reproduction checklist.

## Check your understanding

An online booking still fails on a hidden room field. Why?

<details>
<summary>Compare your reasoning</summary>

Hiding an input leaves its control in the model. Update the validator or disable the control, recompute validity and check the submitted object.

</details>

## Read further

- [Angular team · reactive forms](https://angular.dev/guide/forms/reactive-forms)
- [Microsoft · TypeScript narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html)

**Continue with** [Frontend](frontend.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
