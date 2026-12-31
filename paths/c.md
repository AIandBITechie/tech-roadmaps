[A–Z](../README.md) · [Choose a route](../START.md) · Languages & foundations

# C

## A bounded sensor buffer

**Start here**  
Insert 3, 6, 9, 12 and 15 into four slots. Retain 6, 9, 12 and 15 in logical order even if the physical order differs.

Use a local toolchain or trace variables in a table by hand. Start with one normal input, one boundary and one empty case.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/c) · [View PDF](../docs/print/c.pdf) · [Full-size diagram](../docs/charts/c.svg)

![C flowchart with twelve modules and four checkpoints](../docs/charts/c.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Draw four integer slots and mark valid indexes. Track capacity and the number of initialized samples separately.

- **Represent data** — Integer widths · Signedness · Limits
- **Draw memory** — Array slots · Index zero · Initialization
- **Pass inputs** — Pointer · Count · Capacity

**Checkpoint** Can you mark every valid index of four slots?

### 2 · Intermediate

Write a function that accepts a pointer and a length. Compute the minimum and report an empty input explicitly.

- **Write functions** — Parameters · Return status · Output value
- **Scan readings** — Loop bounds · Minimum · Empty input
- **Check builds** — Compiler warnings · Assertions · Small fixtures

**Checkpoint** Does an empty input avoid reading the first element?

### 3 · Advanced

Turn the array into a circular buffer. Trace which slot is overwritten by the fifth sample and test wrapping twice.

- **Create a ring** — Head index · Logical size · Wraparound
- **Handle limits** — Zero capacity · Full buffer · Replacement
- **Track lifetime** — Stack storage · Allocation · Release

**Checkpoint** Do five inserts retain readings 6 through 15 in order?

### 4 · Expert

Specify ownership and lifetime at the interface. Exercise zero capacity, boundary lengths and arithmetic limits with warnings and runtime checks enabled.

- **Define ownership** — Borrowed buffer · Mutation rules · Error contract
- **Inspect execution** — Debugger · Runtime checks · Boundary tests
- **Measure cost** — Fixed footprint · Insert cost · Traversal

**Checkpoint** Can you justify the lifetime and space bound of the buffer?

## What to show

Include inputs, outputs and a short explanation of how the work grows as the input increases.

## Check your understanding

Why can a helper lose the array length?

<details>
<summary>Compare your reasoning</summary>

An array parameter is adjusted to a pointer. Its size describes the pointer there. Calculate the element count where the array is defined and pass it explicitly.

</details>

## Read further

- [Brian Hall (Beej) · C programming guide](https://beej.us/guide/bgc/html/split/arrays.html)
- [Harvard CS50 · David J. Malan and team](https://cs50.harvard.edu/x/)

**Continue with** [C++](cpp.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
