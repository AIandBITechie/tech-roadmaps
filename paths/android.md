[A–Z](../README.md) · [Choose a route](../START.md) · Mobile & games

# Android

## A field notebook that survives rotation

**Start here**  
Save “Birch”, type “Maple” without saving, then rotate. Specify what the reader should see after rotation and after reopening.

Sketch each screen or frame. If a device or development kit is unavailable, use paper snapshots and a timeline of events.

## Roadmap

### 1 · Beginner

Draw a screen with a draft and a saved entry. Label which values belong to the view and which must survive app restart.

### 2 · Intermediate

Expose screen state from a ViewModel and send edits upward as events. Render a list from a fake repository.

### 3 · Advanced

Persist saved entries locally. Test rotation, a newly created process and an interrupted save separately.

### 4 · Expert

Queue offline changes with stable IDs. Reconcile a second edit from another device without silently replacing the first.

## What to show

Record what happens before, during and after an interruption. Label any untested platform assumptions.

## Check your understanding

A draft survives rotation. Is it durable?

<details>
<summary>Compare your reasoning</summary>

Rotation can preserve a ViewModel. A terminated process is a different test. Restore small transient values from saved state and durable notes from storage.

</details>

## Read further

- [Android Developers · architecture](https://developer.android.com/topic/architecture)
- [JetBrains · cancellation and timeouts](https://kotlinlang.org/docs/coroutines-tutorial-cancel-coroutines.html)

**Continue with** [Flutter](flutter.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
