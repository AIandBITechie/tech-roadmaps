[A–Z](../README.md) · [Choose a route](../START.md) · Design & leadership

# Software Design and Architecture

## A pricing rule that can change without breaking checkout

**Start here**  
Give a 10% discount at 1,000 cents or more. Compare 999, 1,000 and 1,001 cents before and after extracting the rule.

Choose an audience, the decision they face and one constraint. Rehearse it with fictional examples or paper screens.

## Roadmap

### 1 · Beginner

Trace one fictional invoice from quantities to discounts. Identify a calculation that should work without a database.

### 2 · Intermediate

Extract a pure pricing function. Capture current behavior with examples for zero quantities, thresholds and rounding.

### 3 · Advanced

Introduce a second discount rule behind a small interface. Separate rule selection from calculation and receipt formatting.

### 4 · Expert

Replace the old path gradually. Run both implementations on generated baskets and investigate every difference before switching.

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
