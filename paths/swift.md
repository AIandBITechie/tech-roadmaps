[A–Z](../README.md) · [Choose a route](../START.md) · Languages & foundations

# Swift

## A concurrent download coordinator using fake responses

**Start here**  
Two callers want the same cover art. Suspend the first load, then start the second. Decide how many transfers should be in flight.

Use a local toolchain or trace variables in a table by hand. Start with one normal input, one boundary and one empty case.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/swift) · [View PDF](../docs/print/swift.pdf) · [Full-size diagram](../docs/charts/swift.svg)

![Swift flowchart with twelve modules and four checkpoints](../docs/charts/swift.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Represent a request and a result using a struct and enum. Distinguish a missing item from a failed operation.

- **Create types** — Struct · Enum · Optional
- **Model output** — Request ID · Response · Error
- **Understand ownership** — Value semantics · Reference type · Capture

**Checkpoint** Can you distinguish a missing cover from a failed request?

### 2 · Intermediate

Write an async function that returns a small fake response. Combine two independent loads and handle a thrown error.

- **Start async work** — Async function · Await · Throws
- **Combine requests** — Async let · Task group · Result order
- **Handle cancellation** — Task status · Deadline · Cleanup

**Checkpoint** Do separate covers load independently and report individual failures?

### 3 · Advanced

Use an actor to own shared cache state. Trace what can change while an operation is suspended at await.

- **Protect shared data** — Actor · Isolation · Sendable
- **Coordinate UI** — Main actor · Loading state · Error display
- **Inspect suspension** — Await boundary · Reentrancy · State recheck

**Checkpoint** Can a second request observe an unfinished first request?

### 4 · Expert

Coalesce simultaneous requests for one key and test cancellation of a waiting caller. Keep UI changes isolated to the main actor.

- **Share pending work** — Task registry · Cache key · Waiters
- **Choose cancellation** — Caller lifetime · Shared task · Cleanup
- **Verify behavior** — Simulated delay · Transfer count · Concurrency tests

**Checkpoint** Can one canceled waiter leave another caller’s download working?

## What to show

Include inputs, outputs and a short explanation of how the work grows as the input increases.

## Check your understanding

Does actor isolation make a multi-step method atomic across await?

<details>
<summary>Compare your reasoning</summary>

An actor may serve other work while a task is suspended. Recheck assumptions after the suspension or record an in-flight operation before yielding.

</details>

## Read further

- [Swift project · concurrency](https://docs.swift.org/swift-book/LanguageGuide/Concurrency.html)
- [Apple Developer · managing app state](https://developer.apple.com/documentation/swiftui/managing-user-interface-state)

**Continue with** [SwiftUI](swiftui.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
