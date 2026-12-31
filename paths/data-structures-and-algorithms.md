[A–Z](../README.md) · [Choose a route](../START.md) · Languages & foundations

# Data Structures and Algorithms

## The shortest walk between classrooms

**Start here**  
Connect A–B, B–D, A–C and C–D. Add isolated E. From A, D takes two hops and E has no route.

Use a local toolchain or trace variables in a table by hand. Start with one normal input, one boundary and one empty case.

## Roadmap

### 1 · Beginner

Draw six rooms and seven two-way corridors. Store a neighbor list per room and trace a queue by hand.

### 2 · Intermediate

Implement breadth-first search, marking rooms when enqueued. Record parents so the route can be reconstructed.

### 3 · Advanced

Add disconnected rooms, cycles and two equally short paths. Account separately for vertices and edges visited.

### 4 · Expert

Give corridors nonnegative travel times and switch to a priority queue with distance relaxation. Explain when the simpler method remains valid.

## What to show

Include inputs, outputs and a short explanation of how the work grows as the input increases.

## Check your understanding

A one-edge path costs 10 minutes and a two-edge path costs 4. Why did breadth-first search choose 10?

<details>
<summary>Compare your reasoning</summary>

It minimizes the number of edges in an unweighted graph. Use a weighted shortest-path algorithm such as Dijkstra’s for nonnegative times.

</details>

## Read further

- [MIT OpenCourseWare · Erik Demaine, Jason Ku and Justin Solomon](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/)
- [Harvard CS50 · David J. Malan and team](https://cs50.harvard.edu/x/)

**Continue with** [LeetCode Practice](leetcode-practice.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
