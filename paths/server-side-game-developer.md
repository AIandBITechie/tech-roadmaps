[A–Z](../README.md) · [Choose a route](../START.md) · Mobile & games

# Server-Side Game Developer

## An authoritative relay race for two players

**Start here**  
Player A sends input 8 twice, then 10 before 9. Draw the accepted sequence under your chosen ordering policy and count each checkpoint once.

Sketch each screen or frame. If a device or development kit is unavailable, use paper snapshots and a timeline of events.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/server-side-game-developer) · [View PDF](../docs/print/server-side-game-developer.pdf) · [Full-size diagram](../docs/charts/server-side-game-developer.svg)

![Server-Side Game Developer flowchart with twelve modules and four checkpoints](../docs/charts/server-side-game-developer.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Draw a server clock, two clients and a checkpoint. Decide who owns official race time and score.

- **Define authority** — Server clock · Client input · Official score
- **Model a race** — Player ID · Checkpoint · Finish rule
- **Draw packets** — Sequence · Timestamp · Input

**Checkpoint** Can you explain who awards a finish bonus?

### 2 · Intermediate

Simulate numbered input messages. Apply each valid input once on the server and return a position snapshot.

- **Simulate ticks** — Input collection · State update · Snapshot
- **Handle messages** — Order · Duplicate filter · Acknowledgment
- **Synchronize views** — Player position · Velocity · Tick ID

**Checkpoint** Does input 8 change position only once?

### 3 · Advanced

Reorder and duplicate packets in a local trace. Reconcile client prediction with the latest acknowledged input and smooth small display corrections.

- **Reduce visible delay** — Local prediction · Reconciliation · Interpolation
- **Simulate faults** — Jitter · Missing input · Late packet
- **Resolve ties** — Finish time · Tie policy · Event ID

**Checkpoint** Can both clients agree on a single winning result?

### 4 · Expert

Replay a race with packet loss and variable latency. Compare bandwidth, visible correction size and scoring fairness at two snapshot rates.

- **Tune the network** — Snapshot rate · Packet size · Bandwidth
- **Replay a match** — Starting state · Input log · Final score
- **Protect fairness** — Server validation · Latency range · Correction size

**Checkpoint** Can you lower traffic while keeping scoring consistent?

## What to show

Record what happens before, during and after an interruption. Label any untested platform assumptions.

## Check your understanding

Both clients claim the same finish bonus. Which value should win?

<details>
<summary>Compare your reasoning</summary>

The server resolves the event from its authoritative race state and a documented tie rule. Broadcast the result with an event ID so a replay cannot award it twice.

</details>

## Read further

- [Godot community · multiplayer](https://docs.godotengine.org/en/stable/tutorials/networking/high_level_multiplayer.html)
- [Godot community · physics and idle processing](https://docs.godotengine.org/en/stable/tutorials/scripting/idle_and_physics_processing.html)

**Continue with** [Network Engineer](network-engineer.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
