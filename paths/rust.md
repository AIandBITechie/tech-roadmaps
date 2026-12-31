[A–Z](../README.md) · [Choose a route](../START.md) · Languages & foundations

# Rust

## A parser that borrows input safely

**Start here**  
Parse the text “Málaga,7”. Keep the name while you load the next record. Decide whether the source bytes will still be alive.

Use a local toolchain or trace variables in a table by hand. Start with one normal input, one boundary and one empty case.

## Roadmap

### 1 · Beginner

Mark which scope owns an input string. Borrow a slice to read a field without allocating a second string.

### 2 · Intermediate

Return a parsed value or a descriptive Result. Test empty fields and non-ASCII text with safe string operations.

### 3 · Advanced

Compare a structure holding borrowed slices with one owning strings. Explain what must remain alive in each design.

### 4 · Expert

Process a stream that reuses its input buffer. Measure allocations and decide when selected values must be copied into owned storage.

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
