[A–Z](../README.md) · [Choose a route](../START.md) · Design & leadership

# Software Design and Architecture

## A pricing rule that can change without breaking checkout

**Start here**  
Give a 10% discount at 1,000 cents or more. Compare 999, 1,000 and 1,001 cents before and after extracting the rule.

Choose an audience, the decision they face and one constraint. Rehearse it with fictional examples or paper screens.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/software-design-and-architecture) · [View PDF](../docs/print/software-design-and-architecture.pdf) · [Full-size diagram](../docs/charts/software-design-and-architecture.svg)

![Software Design and Architecture flowchart with twelve modules and four checkpoints](../docs/charts/software-design-and-architecture.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Trace one fictional invoice from quantities to discounts. Identify a calculation that should work without a database.

- **Trace pricing** — Quantity · Unit amount · Subtotal
- **Mark boundaries** — Inputs · Pure calculation · External effects
- **Define the rule** — Threshold · Rate · Rounding

**Checkpoint** Do 999 and 1,000 cents fall on the correct sides of the rule?

### 2 · Intermediate

Extract a pure pricing function. Capture current behavior with examples for zero quantities, thresholds and rounding.

- **Capture behavior** — Example tests · Boundary values · Zero case
- **Extract logic** — Pure function · Named inputs · Return value
- **Separate output** — Formatting · Storage · Receipt

**Checkpoint** Do all original invoice totals remain identical?

### 3 · Advanced

Introduce a second discount rule behind a small interface. Separate rule selection from calculation and receipt formatting.

- **Add a second rule** — Strategy interface · Rule selection · Priority
- **Reduce coupling** — Dependency direction · Small modules · Explicit inputs
- **Test combinations** — Overlapping rules · Rounding order · Conflicting offers

**Checkpoint** Can a new discount be added without editing receipt layout?

### 4 · Expert

Replace the old path gradually. Run both implementations on generated baskets and investigate every difference before switching.

- **Compare implementations** — Parallel calculation · Generated baskets · Diff report
- **Control changes** — Feature switch · Gradual rollout · Return path
- **Review design** — Cohesion · Complexity · Maintenance cost

**Checkpoint** Can every changed total be traced to an approved rule change?

## What to show

Share a before-and-after example, the decision you made and one piece of evidence that would change it.

## Check your understanding

Is changing the rounding rule while extracting the function a refactor?

<details>
<summary>Compare your reasoning</summary>

Changing a visible total changes behavior. First extract with the existing results intact, then introduce the approved rounding change with its own tests.

</details>

## Read further

- [Martin Fowler · refactoring](https://martinfowler.com/bliki/DefinitionOfRefactoring.html)
- [C4 model · Simon Brown](https://c4model.com/)

**Continue with** [System Design](system-design.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
