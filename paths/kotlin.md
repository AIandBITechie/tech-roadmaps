[A–Z](../README.md) · [Choose a route](../START.md) · Languages & foundations

# Kotlin

## A cancelable trip preview

**Start here**  
A route takes 80 ms and weather takes 200 ms. Close the screen after 100 ms and list which work remains and how it should end.

Use a local toolchain or trace variables in a table by hand. Start with one normal input, one boundary and one empty case.

## Roadmap

### 1 · Beginner

Model an immutable trip and nullable arrival time. Handle an absent time without substituting midnight.

### 2 · Intermediate

Load route and weather using two child coroutines in one scope. Return an explicit state for loading, success or failure.

### 3 · Advanced

Simulate a screen closing and a slow computation. Add cooperative cancellation checks and release resources on exit.

### 4 · Expert

Decide whether weather failure should cancel routing. Compare ordinary and supervised child jobs with explicit error handling and tests.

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
