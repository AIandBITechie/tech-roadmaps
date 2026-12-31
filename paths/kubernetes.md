[A–Z](../README.md) · [Choose a route](../START.md) · Cloud & operations

# Kubernetes

## A rollout with a slow-starting service

**Start here**  
Startup takes 70 seconds and normal responses take 80 ms. Draw a probe timeline that allows initial warm-up and removes an unready Pod from service.

Draw components and trace a request on paper. Simulate timing, cost and failure with a table. No cloud subscription is required.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/kubernetes) · [View PDF](../docs/print/kubernetes.pdf) · [Full-size diagram](../docs/charts/kubernetes.svg)

![Kubernetes flowchart with twelve modules and four checkpoints](../docs/charts/kubernetes.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Sketch how a Deployment, Pods and a Service fit together. Draw which instances currently receive requests.

- **Identify resources** — Pod · Deployment · Service
- **Route traffic** — Labels · Selectors · Endpoints
- **Map lifecycle** — Pending · Running · Ready

**Checkpoint** Can you tell which Pods actually receive requests?

### 2 · Intermediate

Write a local manifest with a startup check and a readiness check. Trace a slow warm-up without creating a cluster.

- **Describe a workload** — Manifest · Image · Resource requests
- **Configure health** — Startup probe · Readiness probe · Liveness probe
- **Test timing** — Period · Timeout · Failure threshold

**Checkpoint** Can a 70-second warm-up finish before restart?

### 3 · Advanced

Simulate a live process with an unavailable dependency. Decide what should affect traffic and what warrants a container restart.

- **Roll out changes** — Replica count · Max surge · Max unavailable
- **Handle failures** — Dependency loss · Unavailable Pod · Rollback
- **Observe health** — Events · Logs · Service metrics

**Checkpoint** Can a database outage avoid a cascade of container restarts?

### 4 · Expert

Walk a rolling update through lost capacity and a failed readiness check. Set availability limits and specify the condition for rollback.

- **Protect capacity** — Limits · Autoscaling · Disruption budget
- **Constrain access** — Service account · Role binding · Network policy
- **Rehearse recovery** — Failed rollout · Old revision · Availability check

**Checkpoint** Can you keep enough ready replicas during rollback?

## What to show

Show a normal trace, a failure timeline and a recovery check. Label estimates separately from real measurements.

## Check your understanding

Should every database timeout fail a liveness check?

<details>
<summary>Compare your reasoning</summary>

Restarting otherwise healthy processes may amplify a shared outage. Use liveness for conditions a restart can fix and decide readiness according to which requests the service can still handle.

</details>

## Read further

- [Kubernetes contributors · container probes](https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/)
- [Docker · multi-stage builds](https://docs.docker.com/build/building/multi-stage/)
- [Google SRE · Chris Jones, John Wilkes, Niall Murphy and Cody Smith, edited by Betsy Beyer](https://sre.google/sre-book/service-level-objectives/)

**Continue with** [DevOps](devops.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
