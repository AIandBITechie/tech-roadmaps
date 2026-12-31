[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# Node.js

## A bounded-memory export of event history

**Start here**  
Deliver “west,1” in one chunk and “25” followed by a newline in the next. The row’s numeric value is 125.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

### 1 · Beginner

Read a short file in chunks. Explain why a chunk might end in the middle of a record.

### 2 · Intermediate

Connect a readable source, a transforming stage and a writable destination using a stream pipeline. Preserve partial lines.

### 3 · Advanced

Slow the destination and observe buffering. Compare the pipeline with a manual writer that respects the drain signal.

### 4 · Expert

Cancel a large export midway. Check that files close and incomplete results are never advertised as complete. Graph peak memory across file sizes.

## What to show

Keep a successful example and one failure with the visible recovery step. Include a reproduction checklist.

## Check your understanding

When a writable stream returns false from write, should the same chunk be sent again?

<details>
<summary>Compare your reasoning</summary>

It has already been accepted into the buffer. Pause additional writes until drain or handle the error. Resending the chunk would duplicate output.

</details>

## Read further

- [Node.js contributors · stream backpressure](https://nodejs.org/en/learn/modules/backpressuring-in-streams)
- [MDN contributors · promises](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises)
- [Google SRE · Rob Ewaschuk, edited by Betsy Beyer](https://sre.google/sre-book/monitoring-distributed-systems/)

**Continue with** [Backend](backend.md) · [Five more questions](../questions/node-js.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
