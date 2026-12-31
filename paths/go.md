[A–Z](../README.md) · [Choose a route](../START.md) · Languages & foundations

# Go

## A cancellable file-counting pipeline

**Start here**  
Count two files with 3 and 5 lines, then add an unreadable file. Return an explicit error or partial result according to a written policy.

Use a local toolchain or trace variables in a table by hand. Start with one normal input, one boundary and one empty case.

## Roadmap

### 1 · Beginner

Count lines in one small file and handle the open and read errors. Draw who owns the file handle.

### 2 · Intermediate

Split discovery and counting into goroutines joined by a channel. Use a fixed worker limit and one owner for closing results.

### 3 · Advanced

Cancel after the first match. Make blocked sends observe cancellation and wait for all workers before returning.

### 4 · Expert

Exercise early errors, slow readers and empty input. Compare throughput and peak open files at three worker limits.

## What to show

Include inputs, outputs and a short explanation of how the work grows as the input increases.

## Check your understanding

The consumer stops after one result. Why might the program hang?

<details>
<summary>Compare your reasoning</summary>

A producer can stay blocked on a send that nobody receives. Signal cancellation, let senders exit and close shared output only when all producers are done.

</details>

## Read further

- [Go authors · pipelines and cancellation, Sameer Ajmani](https://go.dev/blog/pipelines)
- [Google SRE · Alejandro Forero Cuervo, edited by Sarah Chavis](https://sre.google/sre-book/handling-overload/)

**Continue with** [Rust](rust.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
