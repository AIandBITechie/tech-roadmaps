[A–Z](../README.md) · [Choose a route](../START.md) · Languages & foundations

# Data Structures and Algorithms

## The shortest walk between classrooms

**Start here**  
Connect A–B, B–D, A–C and C–D. Add isolated E. From A, D takes two hops and E has no route.

Use a local toolchain or trace variables in a table by hand. Start with one normal input, one boundary and one empty case.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/data-structures-and-algorithms) · [View PDF](../docs/print/data-structures-and-algorithms.pdf) · [Full-size diagram](../docs/charts/data-structures-and-algorithms.svg)

![Data Structures and Algorithms flowchart with twelve modules and four checkpoints](../docs/charts/data-structures-and-algorithms.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Draw six rooms and seven two-way corridors. Store a neighbor list per room and trace a queue by hand.

- **Describe the graph** — Vertices · Edges · Neighbors
- **Choose storage** — Adjacency list · Matrix · Space cost
- **Trace a queue** — First in · First out · Visited set

**Checkpoint** Can you distinguish a disconnected room from one nearby?

### 2 · Intermediate

Implement breadth-first search, marking rooms when enqueued. Record parents so the route can be reconstructed.

- **Implement BFS** — Enqueue · Mark visited · Distance
- **Recover paths** — Parent link · Backtrack · Reverse order
- **Test routes** — Cycle · Equal paths · Missing vertex

**Checkpoint** Can you return a two-hop path from A to D and no path to E?

### 3 · Advanced

Add disconnected rooms, cycles and two equally short paths. Account separately for vertices and edges visited.

- **Analyze complexity** — Vertex visits · Edge scans · Queue size
- **Introduce weights** — Travel time · Nonnegative cost · Relaxation
- **Use a priority queue** — Minimum key · Distance update · Stale entry

**Checkpoint** Can the cheapest walk contain more edges than the shortest-hop walk?

### 4 · Expert

Give corridors nonnegative travel times and switch to a priority queue with distance relaxation. Explain when the simpler method remains valid.

- **Choose the algorithm** — Unit weights · Dijkstra assumptions · Negative edge limits
- **Prove correctness** — Frontier · Settled distance · Termination
- **Measure behavior** — Sparse graph · Dense graph · Memory

**Checkpoint** Can you defend the algorithm for the actual corridor costs?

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
