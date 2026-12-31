[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# Node.js

## A bounded-memory export of event history

**Start here**  
Deliver “west,1” in one chunk and “25” followed by a newline in the next. The row’s numeric value is 125.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/node-js) · [View PDF](../docs/print/node-js.pdf) · [Full-size diagram](../docs/charts/node-js.svg)

![Node.js flowchart with twelve modules and four checkpoints](../docs/charts/node-js.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Read a short file in chunks. Explain why a chunk might end in the middle of a record.

- **Understand runtime** — Event loop · Callbacks · Promises
- **Read a stream** — Readable · Chunks · End event
- **Decode text** — Encoding · Line boundary · Partial record

**Checkpoint** Can you reconstruct the West amount of 125 across two chunks?

### 2 · Intermediate

Connect a readable source, a transforming stage and a writable destination using a stream pipeline. Preserve partial lines.

- **Build a pipeline** — Source · Transform · Destination
- **Handle records** — CSV quoting · Line breaks · Invalid row
- **Manage errors** — Rejected pipeline · Cleanup · Exit status

**Checkpoint** Does a malformed row lead to a clear failure rather than a partial success?

### 3 · Advanced

Slow the destination and observe buffering. Compare the pipeline with a manual writer that respects the drain signal.

- **Control buffering** — High-water mark · Write result · Drain event
- **Cancel work** — Abort signal · File close · Partial output
- **Simulate demand** — Slow consumer · Fast input · Memory graph

**Checkpoint** Can a full buffer drain without writing the same chunk twice?

### 4 · Expert

Cancel a large export midway. Check that files close and incomplete results are never advertised as complete. Graph peak memory across file sizes.

- **Scale exports** — Concurrency cap · Worker threads · CPU profile
- **Publish safely** — Staged output · Final rename · Row reconciliation
- **Benchmark behavior** — File size · Peak memory · Tail duration

**Checkpoint** Can memory remain bounded as input grows at fixed concurrency?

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
