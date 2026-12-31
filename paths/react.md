[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# React

## An editable reading list that preserves the right selection

**Start here**  
Select book 7, change its title, then move it from third to first. The side panel should track the same ID and updated title.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/react) · [View PDF](../docs/print/react.pdf) · [Full-size diagram](../docs/charts/react.svg)

![React flowchart with twelve modules and four checkpoints](../docs/charts/react.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Render three books with stable keys. Select by ID and derive the selected title from the current list.

- **Learn components** — JSX · Props · Events
- **Render collections** — Map · Stable key · Empty list
- **Identify state** — Selected ID · Source list · Derived title

**Checkpoint** Can you explain which value owns the selected book?

### 2 · Intermediate

Lift the selected ID to the nearest shared parent. Keep an unsaved draft separate and define when to discard it.

- **Lift state** — Common parent · Callbacks · Controlled input
- **Update immutably** — Array update · Object copy · Functional setter
- **Manage an edit** — Draft · Save · Cancel

**Checkpoint** Does the panel reflect a renamed book immediately?

### 3 · Advanced

Reorder, filter and delete while editing. Test what happens when the selected item is absent and when results arrive out of order.

- **Test identity** — Sort · Filter · Delete
- **Manage effects** — External sync · Dependency list · Cleanup
- **Handle races** — Request ID · Abort signal · Missing item

**Checkpoint** Does selecting book 7 survive moving it to the first row?

### 4 · Expert

Profile a long list before adding memoization. Compare commit times and confirm the optimized view never shows a stale draft.

- **Inspect rendering** — Profiler · Commit time · Re-render reason
- **Optimize work** — Memoization · Stable props · Windowing
- **Protect experience** — Focus · Unsaved changes · Regression test

**Checkpoint** Can the optimized list preserve drafts and correct selection?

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
