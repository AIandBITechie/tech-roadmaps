[A–Z](../README.md) · [Choose a route](../START.md) · Languages & foundations

# Kotlin

## A cancelable trip preview

**Start here**  
A route takes 80 ms and weather takes 200 ms. Close the screen after 100 ms and list which work remains and how it should end.

Use a local toolchain or trace variables in a table by hand. Start with one normal input, one boundary and one empty case.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/kotlin) · [View PDF](../docs/print/kotlin.pdf) · [Full-size diagram](../docs/charts/kotlin.svg)

![Kotlin flowchart with twelve modules and four checkpoints](../docs/charts/kotlin.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Model an immutable trip and nullable arrival time. Handle an absent time without substituting midnight.

- **Model a trip** — Data class · Nullable time · Default values
- **Handle absence** — Safe call · Elvis operator · Smart cast
- **Express UI state** — Sealed types · When expression · Immutable update

**Checkpoint** Can you represent unknown arrival without inventing midnight?

### 2 · Intermediate

Load route and weather using two child coroutines in one scope. Return an explicit state for loading, success or failure.

- **Load results** — Suspend function · Coroutine scope · Async and await
- **Assign work** — Dispatchers · Child jobs · Parent scope
- **Show progress** — Loading · Content · Failure

**Checkpoint** Can route and weather be requested at the same time?

### 3 · Advanced

Simulate a screen closing and a slow computation. Add cooperative cancellation checks and release resources on exit.

- **Cancel cleanly** — Job cancellation · isActive · Finally block
- **Manage deadlines** — Timeout · Resource cleanup · Failure mapping
- **Test ordering** — Virtual time · Slow weather · Closed screen

**Checkpoint** Does unused work stop after the 100 ms close event?

### 4 · Expert

Decide whether weather failure should cancel routing. Compare ordinary and supervised child jobs with explicit error handling and tests.

- **Isolate failures** — Supervisor scope · Child error · Partial result
- **Expose updates** — Flow · StateFlow · Collector lifetime
- **Define guarantees** — Retry policy · Error precedence · Scope owner

**Checkpoint** Can routing succeed when optional weather fails?

## What to show

Include inputs, outputs and a short explanation of how the work grows as the input increases.

## Check your understanding

Why can a canceled computation still consume CPU?

<details>
<summary>Compare your reasoning</summary>

Cancellation is cooperative. A tight loop may never reach a suspension point. Check cancellation at sensible intervals and avoid swallowing the cancellation signal.

</details>

## Read further

- [JetBrains · cancellation and timeouts](https://kotlinlang.org/docs/coroutines-tutorial-cancel-coroutines.html)
- [Android Developers · architecture](https://developer.android.com/topic/architecture)

**Continue with** [Swift](swift.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
