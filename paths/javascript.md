[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# JavaScript

## A dependable quote comparison widget

**Start here**  
Use prices of 0, 450 and one rejected request. A free offer must display as zero and remain distinguishable from unavailable.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/javascript) · [View PDF](../docs/print/javascript.pdf) · [Full-size diagram](../docs/charts/javascript.svg)

![JavaScript flowchart with twelve modules and four checkpoints](../docs/charts/javascript.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Represent three fictional suppliers as objects. Filter unavailable offers without changing the original data.

- **Represent offers** — Objects · Arrays · Numeric prices
- **Transform data** — Map · Filter · Reduce
- **Manage events** — DOM listener · Input value · Render

**Checkpoint** Can you distinguish a free offer from a missing price?

### 2 · Intermediate

Wrap each quote in a promise and render results after settlement. Keep failures distinguishable from zero prices.

- **Load quotes** — Promises · Async functions · Await
- **Handle outcomes** — Rejection · Status check · Error display
- **Combine suppliers** — Promise.all · allSettled · Result order

**Checkpoint** Can two quotes remain visible when a third fails?

### 3 · Advanced

Test one rejection and one delayed result. Compare all-or-nothing aggregation with showing partial results.

- **Trace scheduling** — Call stack · Microtasks · Timers
- **Avoid stale data** — Abort signal · Request ID · Finally block
- **Test timing** — Slow response · Rejected promise · Repeated input

**Checkpoint** Does an older completion leave the new loading state intact?

### 4 · Expert

Add cancellation and a monotonically increasing search ID. Exercise rapid edits and verify that an old completion never clears the current loading state.

- **Protect the UI** — Input validation · Text rendering · Event cleanup
- **Profile latency** — Network timing · Long tasks · Render cost
- **Check resilience** — Offline mode · Retry limit · Integration tests

**Checkpoint** Do rapid edits always leave the correct prices and units visible?

## What to show

Keep a successful example and one failure with the visible recovery step. Include a reproduction checklist.

## Check your understanding

Two suppliers answer and the third rejects. How can you show both successes?

<details>
<summary>Compare your reasoning</summary>

Promise.allSettled gives one outcome per input. Inspect each status, render fulfilled prices and mark the failed supplier unavailable. Preserve the original units.

</details>

## Read further

- [MDN contributors · promises](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises)
- [MDN contributors · core web skills](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core)
- [Jest contributors · asynchronous tests](https://jestjs.io/docs/asynchronous)

**Continue with** [TypeScript](typescript.md) · [Five more questions](../questions/javascript.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
