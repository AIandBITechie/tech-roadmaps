[A–Z](../README.md) · [Choose a route](../START.md) · Languages & foundations

# Java

## A waiting list with repeat sign-ups

**Start here**  
Two people named Jo have IDs 21 and 32. A second sign-up by 21 uses the name Joseph. Preserve two places in the original order.

Use a local toolchain or trace variables in a table by hand. Start with one normal input, one boundary and one empty case.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/java) · [View PDF](../docs/print/java.pdf) · [Full-size diagram](../docs/charts/java.svg)

![Java flowchart with twelve modules and four checkpoints](../docs/charts/java.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Compare a list, a set and a map using five names, two of them identical. Choose an ID independent of display name.

- **Learn values** — Classes · Records · Immutable IDs
- **Explore collections** — List · Set · Map
- **Model arrival** — Registration · Sequence · Status

**Checkpoint** Can two people named Jo keep separate positions?

### 2 · Intermediate

Keep arrival order and deduplicate by immutable participant ID. Write tests for renames, withdrawal and rejoining.

- **Choose a collection** — LinkedHashMap · Insertion order · Key lookup
- **Implement operations** — Join · Withdraw · Rejoin
- **Write tests** — Repeated ID · Changed name · Empty queue

**Checkpoint** Does a rename preserve both identity and original order?

### 3 · Advanced

Explain the equality and hash-code contract. Replace mutable map keys with stable values and trace lookup behavior.

- **Define equality** — equals · hashCode · Immutable key
- **Manage failures** — Exceptions · Validation · Optional result
- **Coordinate state** — Critical section · Lock · Atomic rule

**Checkpoint** Can a participant be found after their display name changes?

### 4 · Expert

Simulate concurrent offers for one seat. Protect the entire admission rule and verify only one confirmation across repeated trials.

- **Test concurrency** — Simultaneous offers · Seat limit · Repeat trials
- **Profile alternatives** — Lookup cost · Memory · Contention
- **Maintain contracts** — Invariants · API documentation · Regression suite

**Checkpoint** Can only one request confirm the last place under load?

## What to show

Include inputs, outputs and a short explanation of how the work grows as the input increases.

## Check your understanding

A key is still in the map but lookup fails after a rename. Why?

<details>
<summary>Compare your reasoning</summary>

If the changed field participates in equality or hashing, the key can no longer be found in its original bucket. Use stable identity for keys.

</details>

## Read further

- [Dev.java · values in maps](https://dev.java/learn/api/collections-framework/maps-and-lambdas/)
- [Oracle · Java Map interface](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Map.html)
- [Harvard CS50 · David J. Malan and team](https://cs50.harvard.edu/x/)

**Continue with** [Spring Boot](spring-boot.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
