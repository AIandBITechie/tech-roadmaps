[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# Vue

## A filterable inventory with a live subtotal

**Start here**  
Apples cost 120 and pears 180 cents. Filter to pears. The displayed subtotal should be 180, with the original item order unchanged.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

### 1 · Beginner

Create reactive records for three items and a search term. Decide which values are inputs and which are derived.

### 2 · Intermediate

Compute the visible items and subtotal from the same filtered collection. Use stable keys when rendering rows.

### 3 · Advanced

Keep computed getters free of writes. Use a watcher for an external side effect and cancel obsolete work when input changes.

### 4 · Expert

Profile a large list and test a late response after filters change. Show that displayed rows and totals always describe the same snapshot.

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
