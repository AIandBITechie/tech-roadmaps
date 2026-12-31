[A–Z](../README.md) · [Choose a route](../START.md) · Languages & foundations

# Scala

## An order lifecycle expressed as types

**Start here**  
Replay create, submit, cancel, submit. Reject the last event if cancellation is terminal and identify the failing event position.

Use a local toolchain or trace variables in a table by hand. Start with one normal input, one boundary and one empty case.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/scala) · [View PDF](../docs/print/scala.pdf) · [Full-size diagram](../docs/charts/scala.svg)

![Scala flowchart with twelve modules and four checkpoints](../docs/charts/scala.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

List Draft, Submitted and Canceled states. Write the allowed transitions before choosing a data representation.

- **Model an order** — Case class · Immutable value · Identifier
- **Define states** — Draft · Submitted · Canceled
- **Describe events** — Create · Submit · Cancel

**Checkpoint** Can you list every allowed transition before coding?

### 2 · Intermediate

Use an enum or sealed hierarchy and pattern matching to turn a state and event into a new state or an error.

- **Represent alternatives** — Enum · Sealed trait · Case object
- **Apply a transition** — Pattern match · Guard · New state
- **Return errors** — Either · Failure reason · Event position

**Checkpoint** Does a repeated submission have an explicit outcome?

### 3 · Advanced

Fold an immutable list of events to reconstruct an order. Test repeated submissions and unexpected event order.

- **Replay history** — FoldLeft · Initial state · Ordered events
- **Test rules** — Terminal state · Out-of-order event · Repeated input
- **Extend types** — New case · Exhaustiveness · Compiler warning

**Checkpoint** Does the final submit after cancellation fail at the expected position?

### 4 · Expert

Introduce a new state and review every match for completeness. Compare replaying a long history with restoring a versioned snapshot.

- **Manage long histories** — Snapshot · Version · Replay suffix
- **Test properties** — Determinism · Invariant · Equivalent replay
- **Evolve schemas** — Old event · Migration · Compatibility

**Checkpoint** Can both snapshot and full replay produce the same final state?

## What to show

Include inputs, outputs and a short explanation of how the work grows as the input increases.

## Check your understanding

Why avoid a catch-all case when the set of states is closed?

<details>
<summary>Compare your reasoning</summary>

A catch-all can silently accept a later state. Explicit cases let exhaustiveness checks flag decisions that need revisiting as the model evolves.

</details>

## Read further

- [Scala community · pattern matching](https://docs.scala-lang.org/tour/pattern-matching.html)
- [MIT OpenCourseWare · Erik Demaine, Jason Ku and Justin Solomon](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/)

**Continue with** [Java](java.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
