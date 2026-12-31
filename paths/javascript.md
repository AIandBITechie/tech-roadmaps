[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# JavaScript

## A dependable quote comparison widget

**Start here**  
Use prices of 0, 450 and one rejected request. A free offer must display as zero and remain distinguishable from unavailable.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

### 1 · Beginner

Represent three fictional suppliers as objects. Filter unavailable offers without changing the original data.

### 2 · Intermediate

Wrap each quote in a promise and render results after settlement. Keep failures distinguishable from zero prices.

### 3 · Advanced

Test one rejection and one delayed result. Compare all-or-nothing aggregation with showing partial results.

### 4 · Expert

Add cancellation and a monotonically increasing search ID. Exercise rapid edits and verify that an old completion never clears the current loading state.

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
