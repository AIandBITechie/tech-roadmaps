[A–Z](../README.md) · [Choose a route](../START.md) · Design & leadership

# Product Design

## A booking cancellation without surprises

**Start here**  
A reservation for Thursday is open next to one for Friday. Make it possible to identify the date and venue before confirming cancellation.

Choose an audience, the decision they face and one constraint. Rehearse it with fictional examples or paper screens.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/product-design) · [View PDF](../docs/print/product-design.pdf) · [Full-size diagram](../docs/charts/product-design.svg)

![Product Design flowchart with twelve modules and four checkpoints](../docs/charts/product-design.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Draw the user’s goal and the cost of a mistaken cancellation. Write the decision the final screen must support.

- **Understand intent** — User goal · Impact · Decision moment
- **Map the journey** — Entry · Review · Confirmation
- **Distinguish bookings** — Day · Venue · Booking ID

**Checkpoint** Can a reader tell Thursday’s reservation from Friday’s?

### 2 · Intermediate

Sketch a review page showing the event, time and consequences. Add a safe way to leave without changing anything.

- **Sketch alternatives** — Inline undo · Review screen · Exit path
- **Write clear copy** — Action label · Consequence · Recovery
- **Prototype states** — Ready · Submitting · Complete

**Checkpoint** Can a person safely leave without changing a booking?

### 3 · Advanced

Prototype slow confirmation, repeated taps and a failed response. Include a clear action for checking the current booking state.

- **Handle uncertainty** — Timeout · Status lookup · Retry
- **Support access** — Focus order · Readable contrast · Announcements
- **Test mistakes** — Repeated tap · Wrong selection · Lost connection

**Checkpoint** Does the design avoid claiming failure when the outcome is unknown?

### 4 · Expert

Compare a reversible cancellation with an explicit confirmation step. Assess accidental actions, completion and recovery under the same scenarios.

- **Compare approaches** — Accidental actions · Completion time · Successful recovery
- **Interpret results** — Task success · Confidence · Observed friction
- **Hand off design** — State diagram · Acceptance checks · Open questions

**Checkpoint** Can you defend confirmation or undo for this specific cancellation?

## What to show

Share a before-and-after example, the decision you made and one piece of evidence that would change it.

## Check your understanding

The confirmation request timed out. Should the screen say “Cancellation failed”?

<details>
<summary>Compare your reasoning</summary>

The server may already have applied the change. Show an uncertain state, check the authoritative booking and avoid encouraging duplicate actions.

</details>

## Read further

- [GOV.UK Service Manual · prototyping](https://www.gov.uk/service-manual/design/making-prototypes)
- [GOV.UK Service Manual · usability testing](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing)

**Continue with** [Design System](design-system.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
