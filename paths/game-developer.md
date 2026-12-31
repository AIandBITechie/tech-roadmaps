[A–Z](../README.md) · [Choose a route](../START.md) · Mobile & games

# Game Developer

## A paper-plane landing challenge

**Start here**  
A plane moves at 60 units per second. After two seconds its displacement should be 120 units at both 30 and 60 display frames per second.

Sketch each screen or frame. If a device or development kit is unavailable, use paper snapshots and a timeline of events.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/game-developer) · [View PDF](../docs/print/game-developer.pdf) · [Full-size diagram](../docs/charts/game-developer.svg)

![Game Developer flowchart with twelve modules and four checkpoints](../docs/charts/game-developer.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Sketch an original landing strip, a moving plane and a scoring zone. Define position, velocity and the start state.

- **Design a loop** — Start state · Input · Win condition
- **Represent motion** — Position · Velocity · Time step
- **Draw the world** — Coordinates · Camera · Landing zone

**Checkpoint** Can you predict the plane’s position after two seconds?

### 2 · Intermediate

Implement a fixed physics update and a separate drawing step. Use elapsed time for motion and make restart deterministic.

- **Simulate physics** — Fixed tick · Acceleration · Collision bound
- **Render frames** — Interpolation · Sprite origin · Display rate
- **Give feedback** — Landing cue · Score · Restart

**Checkpoint** Is displacement 120 units at both display rates?

### 3 · Advanced

Test landing at two display rates and add collision checks for a narrow strip. Record a short sequence of player inputs.

- **Handle collisions** — Swept path · Contact point · Narrow runway
- **Stabilize inputs** — Tick number · Input buffer · Replay
- **Test playability** — Difficulty · Control latency · Accessible cues

**Checkpoint** Can a fast plane cross the strip without the landing check missing it?

### 4 · Expert

Replay the inputs under simulated frame stalls. Bound catch-up work and explain any tradeoff between smooth rendering and simulation time.

- **Bound frame cost** — Catch-up limit · Work per tick · Frame budget
- **Verify replay** — Initial state · Recorded input · Final score
- **Tune behavior** — Frame stalls · Motion smoothness · Physics drift

**Checkpoint** Do repeat runs produce the same score under controlled stalls?

## What to show

Record what happens before, during and after an interruption. Label any untested platform assumptions.

## Check your understanding

Why does the plane travel twice as far on a faster display?

<details>
<summary>Compare your reasoning</summary>

Moving a fixed distance per displayed frame ties speed to refresh rate. Advance motion using time or fixed simulation ticks and interpolate visuals as needed.

</details>

## Read further

- [Godot community · physics and idle processing](https://docs.godotengine.org/en/stable/tutorials/scripting/idle_and_physics_processing.html)
- [MIT OpenCourseWare · Erik Demaine, Jason Ku and Justin Solomon](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/)

**Continue with** [Server-Side Game Developer](server-side-game-developer.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
