[A–Z](../README.md) · [Choose a route](../START.md) · Cloud & operations

# Kubernetes

## A rollout with a slow-starting service

**Start here**  
Startup takes 70 seconds and normal responses take 80 ms. Draw a probe timeline that allows initial warm-up and removes an unready Pod from service.

Draw components and trace a request on paper. Simulate timing, cost and failure with a table. No cloud subscription is required.

## Roadmap

### 1 · Beginner

Sketch how a Deployment, Pods and a Service fit together. Draw which instances currently receive requests.

### 2 · Intermediate

Write a local manifest with a startup check and a readiness check. Trace a slow warm-up without creating a cluster.

### 3 · Advanced

Simulate a live process with an unavailable dependency. Decide what should affect traffic and what warrants a container restart.

### 4 · Expert

Walk a rolling update through lost capacity and a failed readiness check. Set availability limits and specify the condition for rollback.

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
