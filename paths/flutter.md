[A–Z](../README.md) · [Choose a route](../START.md) · Mobile & games

# Flutter

## A cart shared by two screens

**Start here**  
Add two items at 125 cents and one at 275. Expect 525 cents, then 400 after removing a single 125-cent item.

Sketch each screen or frame. If a device or development kit is unavailable, use paper snapshots and a timeline of events.

## Roadmap

### 1 · Beginner

Draw a product list and a summary. Separate short-lived visual state from the cart both screens need.

### 2 · Intermediate

Place one state owner above both widgets. Derive the total from quantities and prices and rebuild after a change.

### 3 · Advanced

Write widget tests for add, remove and navigate back. Test currency in integer minor units and empty-cart behavior.

### 4 · Expert

Profile rebuilds on a long product list. Limit subscriptions to the values that matter and demonstrate recovery after a simulated restart.

## What to show

Record what happens before, during and after an interruption. Label any untested platform assumptions.

## Check your understanding

Why does the summary show an old quantity after navigation?

<details>
<summary>Compare your reasoning</summary>

A second local copy can drift from the cart. Read the same state owner from both screens and derive displayed totals during rendering.

</details>

## Read further

- [Flutter team · state management](https://docs.flutter.dev/data-and-backend/state-mgmt/simple)
- [USWDS team · design tokens](https://designsystem.digital.gov/design-tokens/)

**Continue with** [Android](android.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
