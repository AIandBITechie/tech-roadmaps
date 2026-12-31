[A–Z](../README.md) · [Choose a route](../START.md) · Cloud & operations

# Docker

## A small container for a report generator

**Start here**  
List a compiler, a runtime library, a private build note and an executable. Choose which belong in the final image and justify each inclusion.

Draw components and trace a request on paper. Simulate timing, cost and failure with a table. No cloud subscription is required.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/docker) · [View PDF](../docs/print/docker.pdf) · [Full-size diagram](../docs/charts/docker.svg)

![Docker flowchart with twelve modules and four checkpoints](../docs/charts/docker.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Explain the roles of an image, a container and a mounted output directory. Sketch where each file should live.

- **Learn objects** — Image · Container · Registry
- **Plan storage** — Writable layer · Bind mount · Volume
- **Run locally** — Entrypoint · Arguments · Exit code

**Checkpoint** Can you predict which files survive replacing a container?

### 2 · Intermediate

Use a build stage for tools and copy only the runtime artifact into a final stage. Run with a non-root identity.

- **Build an image** — Dockerfile · Build context · Ignore rules
- **Separate stages** — Builder · Runtime · Artifact copy
- **Limit privileges** — Non-root user · File ownership · Output path

**Checkpoint** Does the runtime image exclude compilers and private notes?

### 3 · Advanced

Check that a clean build works without local leftovers. Compare image contents and test writes to the designated output path.

- **Trace dependencies** — Shared libraries · Architecture · Path lookup
- **Improve caching** — Layer order · Dependency inputs · Cache invalidation
- **Test isolation** — Clean build · Read-only inputs · Explicit output

**Checkpoint** Can a new machine run the exported artifact?

### 4 · Expert

Measure cold and warm builds after changing one source file. Document base-image updates and reproduce a previous release from recorded inputs.

- **Control versions** — Base digest · Update review · Image labels
- **Compare builds** — Cold timing · Warm timing · Image size
- **Plan recovery** — Earlier tag · Recorded inputs · Smoke test

**Checkpoint** Can you reproduce and run yesterday’s working release?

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
