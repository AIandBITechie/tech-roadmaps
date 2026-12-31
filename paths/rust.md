[A–Z](../README.md) · [Choose a route](../START.md) · Languages & foundations

# Rust

## A parser that borrows input safely

**Start here**  
Parse the text “Málaga,7”. Keep the name while you load the next record. Decide whether the source bytes will still be alive.

Use a local toolchain or trace variables in a table by hand. Start with one normal input, one boundary and one empty case.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/rust) · [View PDF](../docs/print/rust.pdf) · [Full-size diagram](../docs/charts/rust.svg)

![Rust flowchart with twelve modules and four checkpoints](../docs/charts/rust.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Mark which scope owns an input string. Borrow a slice to read a field without allocating a second string.

- **Trace ownership** — String owner · Move · Drop
- **Borrow data** — Reference · Mutable borrow · Slice
- **Inspect text** — UTF-8 · Byte length · Character boundary

**Checkpoint** Can you explain who owns Málaga after parsing?

### 2 · Intermediate

Return a parsed value or a descriptive Result. Test empty fields and non-ASCII text with safe string operations.

- **Parse a record** — Split once · Trim · Number parsing
- **Handle errors** — Result · Error type · Question mark operator
- **Test inputs** — Empty name · Invalid value · Accented text

**Checkpoint** Can an invalid reading return an error without panicking?

### 3 · Advanced

Compare a structure holding borrowed slices with one owning strings. Explain what must remain alive in each design.

- **Compare lifetimes** — Input borrow · Returned reference · Owned value
- **Reuse storage** — Buffer clearing · Slice lifetime · Copy selected text
- **Enforce safety** — Compiler diagnostic · Scope · Mutation boundary

**Checkpoint** Does the name remain valid after the buffer is reused?

### 4 · Expert

Process a stream that reuses its input buffer. Measure allocations and decide when selected values must be copied into owned storage.

- **Measure costs** — Allocation count · Throughput · Peak memory
- **Design a parser** — Iterator interface · Borrowed result · Owned fallback
- **Stress the boundary** — Long record · Truncated input · Error context

**Checkpoint** Can you justify exactly where copying is necessary?

## What to show

Include inputs, outputs and a short explanation of how the work grows as the input increases.

## Check your understanding

Can a function return a borrowed slice of a local String it created?

<details>
<summary>Compare your reasoning</summary>

The local owner is dropped when the function returns. Return owned data or borrow from an input whose lifetime covers the returned slice.

</details>

## Read further

- [Steve Klabnik, Carol Nichols and Chris Krycho · Rust book](https://doc.rust-lang.org/book/ch04-02-references-and-borrowing.html)
- [C++ Core Guidelines · Bjarne Stroustrup and Herb Sutter, editors](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

**Continue with** [Go](go.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
