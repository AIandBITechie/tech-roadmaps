[A–Z](../README.md) · [Choose a route](../START.md) · Mobile & games

# Android

## A field notebook that survives rotation

**Start here**  
Save “Birch”, type “Maple” without saving, then rotate. Specify what the reader should see after rotation and after reopening.

Sketch each screen or frame. If a device or development kit is unavailable, use paper snapshots and a timeline of events.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/android) · [View PDF](../docs/print/android.pdf) · [Full-size diagram](../docs/charts/android.svg)

![Android flowchart with twelve modules and four checkpoints](../docs/charts/android.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Draw a screen with a draft and a saved entry. Label which values belong to the view and which must survive app restart.

- **Set up a screen** — Kotlin values · Compose layouts · Preview data
- **Describe note state** — Draft text · Stored note · Selection ID
- **Trace lifecycle** — Creation · Rotation · Process loss

**Checkpoint** Can you name the state that should survive each interruption?

### 2 · Intermediate

Expose screen state from a ViewModel and send edits upward as events. Render a list from a fake repository.

- **Route events** — User intent · ViewModel · StateFlow
- **Render updates** — State collection · Recomposition · Stable keys
- **Save local notes** — Room entities · DAO queries · Transactions

**Checkpoint** Does editing Maple leave saved Birch intact until Save?

### 3 · Advanced

Persist saved entries locally. Test rotation, a newly created process and an interrupted save separately.

- **Restore work** — SavedStateHandle · Draft recovery · Durable storage
- **Coordinate tasks** — Coroutine scopes · Cancellation · WorkManager
- **Test transitions** — Rotation · Cold start · Interrupted write

**Checkpoint** Does a cold start restore the saved note independently of the ViewModel?

### 4 · Expert

Queue offline changes with stable IDs. Reconcile a second edit from another device without silently replacing the first.

- **Design offline sync** — Local queue · Version stamps · Retry policy
- **Resolve conflicts** — Stable identifiers · Concurrent edits · Merge UI
- **Verify usability** — TalkBack · Large text · Startup trace

**Checkpoint** Do two conflicting edits stay recoverable after a repeated sync?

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
