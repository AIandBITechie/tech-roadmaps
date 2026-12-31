[A–Z](../README.md) · [Choose a route](../START.md) · Design & leadership

# System Design

## A ticketing service that survives opening minute

**Start here**  
Begin with 100 seats and 120 requests in one second. Track queued, rejected and completed requests separately from confirmed sales.

Choose an audience, the decision they face and one constraint. Rehearse it with fictional examples or paper screens.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/system-design) · [View PDF](../docs/print/system-design.pdf) · [Full-size diagram](../docs/charts/system-design.svg)

![System Design flowchart with twelve modules and four checkpoints](../docs/charts/system-design.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Estimate peak arrivals, service time and the number of seats. State the invariant that a seat has at most one owner.

- **Estimate demand** — Arrivals · Service time · Seat count
- **Define invariants** — One owner · Hold expiry · Confirmed sale
- **Set objectives** — Latency · Availability · Fairness

**Checkpoint** Can you separate accepted requests from confirmed bookings?

### 2 · Intermediate

Sketch an admission queue, reservation operation and expiry process. Draw the exact moment a hold becomes a sale.

- **Draw components** — Admission queue · Reservation service · Data store
- **Manage holds** — Expiry time · Conditional change · Release
- **Define responses** — Pending · Sold out · Confirmed

**Checkpoint** Can you name the instant a temporary hold becomes a sale?

### 3 · Advanced

Model timeouts, retries and stale availability displays. Limit retries and give the authoritative store the final decision.

- **Control overload** — Rate limit · Bounded queue · Backpressure
- **Survive retries** — Idempotency key · Timeout · Duplicate response
- **Protect correctness** — Atomic update · Stale view · Reconciliation

**Checkpoint** Can you derive 1,800 queued requests after one overloaded minute?

### 4 · Expert

Run a tabletop surge above capacity. Compare early rejection with longer queues using completion rate, tail latency and fairness.

- **Compare policies** — Early rejection · Longer queues · Wait estimate
- **Simulate faults** — Slow dependency · Lost worker · Delayed expiry
- **Defend tradeoffs** — Throughput · Tail delay · Equal access

**Checkpoint** Can you recover without overselling or hiding the true wait?

## What to show

Share a before-and-after example, the decision you made and one piece of evidence that would change it.

## Check your understanding

Requests arrive at 120 per second but only 90 complete per second. What happens after a minute?

<details>
<summary>Compare your reasoning</summary>

With an empty starting queue, no exits and steady rates, 1,800 extra requests accumulate. A queue absorbs a burst but cannot correct a sustained capacity deficit.

</details>

## Read further

- [Google SRE · Alejandro Forero Cuervo, edited by Sarah Chavis](https://sre.google/sre-book/handling-overload/)
- [Google SRE · Chris Jones, John Wilkes, Niall Murphy and Cody Smith, edited by Betsy Beyer](https://sre.google/sre-book/service-level-objectives/)

**Continue with** [Cloud Computing](cloud-computing.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
