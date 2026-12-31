[A–Z](../README.md) · [Choose a route](../START.md) · Design & leadership

# Design System

## A shared status badge that works without color

**Start here**  
Create Reserved, Waitlisted and Closed badges. Remove color. Ask whether each state is still obvious in a narrow table cell.

Choose an audience, the decision they face and one constraint. Rehearse it with fictional examples or paper screens.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/design-system) · [View PDF](../docs/print/design-system.pdf) · [Full-size diagram](../docs/charts/design-system.svg)

![Design System flowchart with twelve modules and four checkpoints](../docs/charts/design-system.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Collect three statuses and write the message each must convey. Draw text and icon variants in grayscale.

- **Inventory patterns** — Status meaning · Audience · Usage frequency
- **Define language** — Action wording · Icon meaning · Text alternative
- **Sketch variants** — Reserved · Waitlisted · Closed

**Checkpoint** Can each badge be understood without color?

### 2 · Intermediate

Name semantic tokens such as status-warning-text. Map them to physical colors for light and dark surfaces.

- **Create tokens** — Base palette · Semantic role · Theme value
- **Build anatomy** — Label · Icon · Container
- **Set constraints** — Padding · Text scale · Wrapping

**Checkpoint** Does the same meaning survive a dark theme?

### 3 · Advanced

Specify sizes, wrapping, icon labels and when an update should be announced. Test long translations and zoom.

- **Audit interaction** — Focus handling · Live updates · Screen reader
- **Check visual states** — Contrast · Zoom · High contrast
- **Test variation** — Long labels · RTL · Small table

**Checkpoint** Can a user hear a status change once without losing focus?

### 4 · Expert

Plan a token rename across two sample applications. Provide a migration table and compare screenshots and accessible names before removal.

- **Publish a contract** — Props · Usage example · Exceptions
- **Migrate tokens** — Alias · Deprecation · Version bump
- **Verify adoption** — Visual comparison · Accessible names · Consumer audit

**Checkpoint** Can two applications migrate without changing the meaning of a badge?

## What to show

Share a before-and-after example, the decision you made and one piece of evidence that would change it.

## Check your understanding

Why is a token named orange-500 insufficient for an app team?

<details>
<summary>Compare your reasoning</summary>

It describes a palette value but leaves the meaning undecided. A semantic token records the intent and can map to a different palette value in another theme.

</details>

## Read further

- [USWDS team · design tokens](https://designsystem.digital.gov/design-tokens/)
- [W3C WAI · accessible UI patterns](https://www.w3.org/WAI/ARIA/apg/patterns/)
- [W3C WAI · page structure · Eric Eggert, Shadi Abou-Zahra and Brian Elton](https://www.w3.org/WAI/tutorials/page-structure/)

**Continue with** [Product Design](product-design.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
