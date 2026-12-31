[A–Z](../README.md) · [Choose a route](../START.md) · Languages & foundations

# C

## A bounded sensor buffer

**Start here**  
Insert 3, 6, 9, 12 and 15 into four slots. Retain 6, 9, 12 and 15 in logical order even if the physical order differs.

Use a local toolchain or trace variables in a table by hand. Start with one normal input, one boundary and one empty case.

## Roadmap

### 1 · Beginner

Draw four integer slots and mark valid indexes. Track capacity and the number of initialized samples separately.

### 2 · Intermediate

Write a function that accepts a pointer and a length. Compute the minimum and report an empty input explicitly.

### 3 · Advanced

Turn the array into a circular buffer. Trace which slot is overwritten by the fifth sample and test wrapping twice.

### 4 · Expert

Specify ownership and lifetime at the interface. Exercise zero capacity, boundary lengths and arithmetic limits with warnings and runtime checks enabled.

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
