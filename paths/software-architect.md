[A–Z](../README.md) · [Choose a route](../START.md) · Design & leadership

# Software Architect

## A decision record for a shared booking system

**Start here**  
A campus serves 200 readers a day but opens 100 popular bookings in one minute. Compare the normal day with the one-minute burst.

Choose an audience, the decision they face and one constraint. Rehearse it with fictional examples or paper screens.

## Roadmap

### 1 · Beginner

Draw users, external dependencies and a boundary around the system. Write the primary quality goal as an observable scenario.

### 2 · Intermediate

Create a container diagram showing the interface, service and data store. Give each a clear responsibility and owner.

### 3 · Advanced

Compare a modular service with two independently deployed components. Analyze change frequency, failure isolation and operational cost.

### 4 · Expert

Write an architecture decision with a reversible first step and a trigger for revisiting it. Walk a failed dependency through both options.

## What to show

Share a before-and-after example, the decision you made and one piece of evidence that would change it.

## Check your understanding

Does one diagram serve a sponsor and an on-call engineer equally well?

<details>
<summary>Compare your reasoning</summary>

A sponsor needs scope and business dependencies. An operator needs runtime boundaries and failure paths. Use views at appropriate detail with consistent names.

</details>

## Read further

- [C4 model · Simon Brown](https://c4model.com/)
- [Microsoft · cloud design patterns](https://learn.microsoft.com/en-us/azure/architecture/patterns/)

**Continue with** [Software Design and Architecture](software-design-and-architecture.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
