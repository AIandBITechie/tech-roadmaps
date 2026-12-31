[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# Vue

## A filterable inventory with a live subtotal

**Start here**  
Apples cost 120 and pears 180 cents. Filter to pears. The displayed subtotal should be 180, with the original item order unchanged.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/vue) · [View PDF](../docs/print/vue.pdf) · [Full-size diagram](../docs/charts/vue.svg)

![Vue flowchart with twelve modules and four checkpoints](../docs/charts/vue.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Create reactive records for three items and a search term. Decide which values are inputs and which are derived.

- **Build a view** — Template · Reactive record · Event binding
- **Model inventory** — Item ID · Price · Search term
- **Identify derived data** — Visible list · Subtotal · Empty state

**Checkpoint** Can you separate the source records from the views calculated from them?

### 2 · Intermediate

Compute the visible items and subtotal from the same filtered collection. Use stable keys when rendering rows.

- **Use reactivity** — ref · reactive · Computed getter
- **Render items** — v-for · Stable key · Conditional output
- **Connect inputs** — v-model · Reset action · Shared state

**Checkpoint** Does filtering to pears show exactly 180 cents?

### 3 · Advanced

Keep computed getters free of writes. Use a watcher for an external side effect and cancel obsolete work when input changes.

- **Separate effects** — Computed value · Watcher · Cleanup
- **Avoid mutation** — Copied array · Sorted view · Source order
- **Manage async work** — Search token · Request cancel · Latest response

**Checkpoint** Can a delayed response leave the current filtered subtotal intact?

### 4 · Expert

Profile a large list and test a late response after filters change. Show that displayed rows and totals always describe the same snapshot.

- **Profile updates** — Render trace · Computed dependency · List size
- **Optimize the list** — Stable props · Pagination · Windowing
- **Validate behavior** — Rapid inputs · Removed items · Refresh

**Checkpoint** Do display rows and totals still come from one consistent snapshot?

## What to show

Keep a successful example and one failure with the visible recovery step. Include a reproduction checklist.

## Check your understanding

Why should a computed getter avoid sorting the original array in place?

<details>
<summary>Compare your reasoning</summary>

It mutates shared state while deriving a view. Sort a copy or use a nonmutating operation so other consumers retain the intended order.

</details>

## Read further

- [Vue team · computed properties](https://vuejs.org/guide/essentials/computed.html)
- [MDN contributors · promises](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises)

**Continue with** [React](react.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
