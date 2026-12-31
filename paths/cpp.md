[A–Z](../README.md) · [Choose a route](../START.md) · Languages & foundations

# C++

## A movable batch of imported readings

**Start here**  
Begin with two readings and reserve space for two. Record capacity before each append and mark the first change that invalidates existing views.

Use a local toolchain or trace variables in a table by hand. Start with one normal input, one boundary and one empty case.

## Roadmap

### 1 · Beginner

Use a vector to own readings. Draw when its elements are created and destroyed.

### 2 · Intermediate

Implement a loader with automatic resource cleanup. Return an owning result and distinguish an empty batch from a failed read.

### 3 · Advanced

Compare references, values and non-owning views. Test the effect of vector growth on references held by a consumer.

### 4 · Expert

Replace an unnecessary copy only after benchmarking. Audit exceptional exits and show why the proposed ownership model remains safe.

## What to show

Include inputs, outputs and a short explanation of how the work grows as the input increases.

## Check your understanding

A view worked before another push. What changed?

<details>
<summary>Compare your reasoning</summary>

Vector growth can reallocate the backing storage. The old view can dangle. Reacquire it after mutation or design a phase in which storage remains stable.

</details>

## Read further

- [C++ Core Guidelines · Bjarne Stroustrup and Herb Sutter, editors](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- [Brian Hall (Beej) · C programming guide](https://beej.us/guide/bgc/html/split/arrays.html)

**Continue with** [Rust](rust.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
