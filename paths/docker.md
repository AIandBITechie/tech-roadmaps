[A–Z](../README.md) · [Choose a route](../START.md) · Cloud & operations

# Docker

## A small container for a report generator

**Start here**  
List a compiler, a runtime library, a private build note and an executable. Choose which belong in the final image and justify each inclusion.

Draw components and trace a request on paper. Simulate timing, cost and failure with a table. No cloud subscription is required.

## Roadmap

### 1 · Beginner

Explain the roles of an image, a container and a mounted output directory. Sketch where each file should live.

### 2 · Intermediate

Use a build stage for tools and copy only the runtime artifact into a final stage. Run with a non-root identity.

### 3 · Advanced

Check that a clean build works without local leftovers. Compare image contents and test writes to the designated output path.

### 4 · Expert

Measure cold and warm builds after changing one source file. Document base-image updates and reproduce a previous release from recorded inputs.

## What to show

Show a normal trace, a failure timeline and a recovery check. Label estimates separately from real measurements.

## Check your understanding

The program runs in the build stage but fails in the final image. What should you inspect?

<details>
<summary>Compare your reasoning</summary>

Check its runtime libraries, entry point, architecture and permissions. Copying the executable alone may omit a required runtime dependency.

</details>

## Read further

- [Docker · multi-stage builds](https://docs.docker.com/build/building/multi-stage/)
- [Google SRE · Dinah McNutt, edited by Betsy Beyer and Tim Harvey](https://sre.google/sre-book/release-engineering/)

**Continue with** [Kubernetes](kubernetes.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
