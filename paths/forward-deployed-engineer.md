[A–Z](../README.md) · [Choose a route](../START.md) · Design & leadership

# Forward Deployed Engineer

## A pilot for routing maintenance requests

**Start here**  
Route “heater broken” to facilities and “keycard expired” to access support. Send “help needed” to manual triage. Record the reason beside each decision.

Choose an audience, the decision they face and one constraint. Rehearse it with fictional examples or paper screens.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/forward-deployed-engineer) · [View PDF](../docs/print/forward-deployed-engineer.pdf) · [Full-size diagram](../docs/charts/forward-deployed-engineer.svg)

![Forward Deployed Engineer flowchart with twelve modules and four checkpoints](../docs/charts/forward-deployed-engineer.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Interview a fictional dispatcher through a written scenario. Map one request from intake to assignment and identify a measurable delay.

- **Discover the work** — Operator interview · Intake steps · Decision delay
- **Map constraints** — Access · Data quality · Approval owner
- **Choose a metric** — Routing accuracy · Handoff time · Rework

**Checkpoint** Can you describe a real operator decision the pilot would improve?

### 2 · Intermediate

Connect a mock form to a routing rule using five synthetic tickets. Keep a manual review queue for incomplete fields.

- **Build a pilot** — Mock form · Ticket schema · Routing rule
- **Integrate safely** — Field mapping · Validation · Manual queue
- **Provide context** — Reason · Confidence · Correction

**Checkpoint** Does an ambiguous help request reach manual review?

### 3 · Advanced

Observe a shadow run with no real dispatch. Compare routing disagreements, handoff time and missing data with the original process.

- **Run in shadow** — Parallel decisions · Disagreement · No dispatch
- **Measure impact** — Retyping time · Exception volume · Time saved
- **Refine boundaries** — Configurable rules · Shared adapter · Client policy

**Checkpoint** Does the pilot reduce end-to-end effort rather than only prediction time?

### 4 · Expert

Deliver an operator guide, an exit condition and a rollback rehearsal. Separate customer-specific rules from the reusable integration.

- **Prepare rollout** — Acceptance tests · Owner sign-off · Rollback
- **Transfer knowledge** — Operator guide · Training sample · Support path
- **Scale lessons** — Reusable library · Client-specific config · Exit criteria

**Checkpoint** Can an operator recover the original workflow without an engineer?

## What to show

Share a before-and-after example, the decision you made and one piece of evidence that would change it.

## Check your understanding

The routing demo is fast but nobody uses it. What evidence do you need?

<details>
<summary>Compare your reasoning</summary>

Observe where dispatchers actually work. If they must retype every decision, measure that cost and prototype an integrated handoff before changing the model.

</details>

## Read further

- [OpenAI · forward deployed engineering](https://openai.com/business/forward-deployed-engineering/)
- [OpenAI · evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices/)

**Continue with** [Product Manager](product-manager.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
