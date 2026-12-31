[A–Z](../README.md) · [Choose a route](../START.md) · Languages & foundations

# LeetCode Practice

## An original interview notebook for finding missing tickets

**Start here**  
For 1, 2, 3, 5, 6 the missing value is 4. For 1, 2, 3 it is 4 too. Compare the first mismatching index with the array length.

Use a local toolchain or trace variables in a table by hand. Start with one normal input, one boundary and one empty case.

## Roadmap

### 1 · Beginner

Write down a sorted list of distinct positive ticket numbers starting at 1 with one omission. Find the first missing number by direct comparison.

### 2 · Intermediate

Describe a linear scan that also works if the gap comes after the last ticket. Test an empty list and a missing first ticket.

### 3 · Advanced

Use binary search to locate the first index where the value exceeds index plus one. State why the condition stays true after the gap.

### 4 · Expert

Generate small valid lists and compare both solutions. Remove the sorted-input guarantee and explain the new time or space tradeoff.

## What to show

Include inputs, outputs and a short explanation of how the work grows as the input increases.

## Check your understanding

What fails for the input 1, 2, 2, 4?

<details>
<summary>Compare your reasoning</summary>

The duplicate cancels the expected offset after the missing 3. The monotone test depends on strictly increasing values. Validate the premise or choose a set-based solution.

</details>

## Read further

- [LeetCode · study plans](https://leetcode.com/studyplan/)
- [MIT OpenCourseWare · Erik Demaine, Jason Ku and Justin Solomon](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/)

**Continue with** [Computer Science](computer-science.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
