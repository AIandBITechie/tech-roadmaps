[A–Z](../README.md) · [Choose a route](../START.md) · Languages & foundations

# Computer Science

## A tiny interpreter for a desk calculator

**Start here**  
Push 2, 5 and 3. Apply subtraction, then addition. The stack should finish with a single 4.

Use a local toolchain or trace variables in a table by hand. Start with one normal input, one boundary and one empty case.

## Roadmap

### 1 · Beginner

Represent a number as bits and trace one expression on paper. Separate the text of a digit from its numeric value.

### 2 · Intermediate

Split a space-separated expression into tokens and evaluate postfix addition with a stack.

### 3 · Advanced

Add subtraction and invalid-input checks. Trace memory use on nested expressions and explain operand order.

### 4 · Expert

Prove a stack-depth rule for valid input. Generate short expressions and compare your interpreter with a separate reference evaluator.

## What to show

Include inputs, outputs and a short explanation of how the work grows as the input increases.

## Check your understanding

What should the postfix expression 8 3 − produce?

<details>
<summary>Compare your reasoning</summary>

The first value popped is the right operand. Remove 3, then 8, and compute 8 minus 3 to get 5. Reversing the pops changes subtraction.

</details>

## Read further

- [Harvard CS50 · David J. Malan and team](https://cs50.harvard.edu/x/)
- [MIT OpenCourseWare · Erik Demaine, Jason Ku and Justin Solomon](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/)

**Continue with** [C](c.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
