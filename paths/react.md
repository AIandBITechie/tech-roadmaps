[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# React

## An editable reading list that preserves the right selection

**Start here**  
Select book 7, change its title, then move it from third to first. The side panel should track the same ID and updated title.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

### 1 · Beginner

Render three books with stable keys. Select by ID and derive the selected title from the current list.

### 2 · Intermediate

Lift the selected ID to the nearest shared parent. Keep an unsaved draft separate and define when to discard it.

### 3 · Advanced

Reorder, filter and delete while editing. Test what happens when the selected item is absent and when results arrive out of order.

### 4 · Expert

Profile a long list before adding memoization. Compare commit times and confirm the optimized view never shows a stale draft.

## What to show

Keep a successful example and one failure with the visible recovery step. Include a reproduction checklist.

## Check your understanding

Why might the edited title stay old in a side panel?

<details>
<summary>Compare your reasoning</summary>

Keeping a second copy of the selected object creates a synchronization problem. Store its identity and look up the current object when rendering.

</details>

## Read further

- [React team · state structure](https://react.dev/learn/choosing-the-state-structure)
- [MDN contributors · promises](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises)
- [React team · preserving state](https://react.dev/learn/preserving-and-resetting-state)

**Continue with** [Next.js](next-js.md) · [Five more questions](../questions/react.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
