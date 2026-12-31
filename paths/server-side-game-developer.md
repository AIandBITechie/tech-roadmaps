[A–Z](../README.md) · [Choose a route](../START.md) · Mobile & games

# Server-Side Game Developer

## An authoritative relay race for two players

**Start here**  
Player A sends input 8 twice, then 10 before 9. Draw the accepted sequence under your chosen ordering policy and count each checkpoint once.

Sketch each screen or frame. If a device or development kit is unavailable, use paper snapshots and a timeline of events.

## Roadmap

### 1 · Beginner

Draw a server clock, two clients and a checkpoint. Decide who owns official race time and score.

### 2 · Intermediate

Simulate numbered input messages. Apply each valid input once on the server and return a position snapshot.

### 3 · Advanced

Reorder and duplicate packets in a local trace. Reconcile client prediction with the latest acknowledged input and smooth small display corrections.

### 4 · Expert

Replay a race with packet loss and variable latency. Compare bandwidth, visible correction size and scoring fairness at two snapshot rates.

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
