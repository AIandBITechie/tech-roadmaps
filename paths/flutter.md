[A–Z](../README.md) · [Choose a route](../START.md) · Mobile & games

# Flutter

## A cart shared by two screens

**Start here**  
Add two items at 125 cents and one at 275. Expect 525 cents, then 400 after removing a single 125-cent item.

Sketch each screen or frame. If a device or development kit is unavailable, use paper snapshots and a timeline of events.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/flutter) · [View PDF](../docs/print/flutter.pdf) · [Full-size diagram](../docs/charts/flutter.svg)

![Flutter flowchart with twelve modules and four checkpoints](../docs/charts/flutter.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Draw a product list and a summary. Separate short-lived visual state from the cart both screens need.

- **Learn Dart** — Types · Collections · Null safety
- **Sketch screens** — Widget tree · Layout constraints · Navigation
- **Represent a cart** — Product ID · Integer cents · Quantity

**Checkpoint** Can you compute the sample total of 525 cents?

### 2 · Intermediate

Place one state owner above both widgets. Derive the total from quantities and prices and rebuild after a change.

- **Own state** — StatefulWidget · Parent scope · Change notification
- **Render updates** — List builder · Item key · Derived total
- **Test actions** — Add · Remove · Back

**Checkpoint** Does deleting one unit show 400 cents on both screens?

### 3 · Advanced

Write widget tests for add, remove and navigate back. Test currency in integer minor units and empty-cart behavior.

- **Persist changes** — Local store · Load states · Recovery
- **Improve the UI** — Semantics · Large text · Empty state
- **Test widgets** — Pump · Tap · Expected text

**Checkpoint** Does reopening the app restore the latest confirmed cart?

### 4 · Expert

Profile rebuilds on a long product list. Limit subscriptions to the values that matter and demonstrate recovery after a simulated restart.

- **Profile rebuilds** — DevTools · Frame duration · Widget rebuilds
- **Limit work** — Selectors · Const widgets · Lazy lists
- **Test failure** — Slow read · Interrupted write · Schema change

**Checkpoint** Can you reduce rebuilds without allowing the totals to diverge?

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
