[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# Angular

## A workshop form with conditional validation

**Start here**  
Switch an in-person booking with room B4 to online. The submitted online record must not retain a stale room assignment.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

### 1 · Beginner

Create typed controls for attendance mode and room number. Explain why an untouched field might still be invalid.

### 2 · Intermediate

Group the controls in a reactive form. Require a room only for in-person workshops and associate errors with their fields.

### 3 · Advanced

When the mode changes, recompute validity. Test both directions and cancel obsolete availability checks.

### 4 · Expert

Separate the server payload from the form model. Test double submission, delayed validation and restoring an old draft after a schema change.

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
