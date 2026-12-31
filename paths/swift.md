[A–Z](../README.md) · [Choose a route](../START.md) · Languages & foundations

# Swift

## A concurrent download coordinator using fake responses

**Start here**  
Two callers want the same cover art. Suspend the first load, then start the second. Decide how many transfers should be in flight.

Use a local toolchain or trace variables in a table by hand. Start with one normal input, one boundary and one empty case.

## Roadmap

### 1 · Beginner

Represent a request and a result using a struct and enum. Distinguish a missing item from a failed operation.

### 2 · Intermediate

Write an async function that returns a small fake response. Combine two independent loads and handle a thrown error.

### 3 · Advanced

Use an actor to own shared cache state. Trace what can change while an operation is suspended at await.

### 4 · Expert

Coalesce simultaneous requests for one key and test cancellation of a waiting caller. Keep UI changes isolated to the main actor.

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
