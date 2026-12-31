[A–Z](../README.md) · [Choose a route](../START.md)

# React questions

Answer without the notes first. Give yourself one point for a correct decision and one for explaining why. Use a missed answer to choose the next experiment.

## 1 · Why is an array index a risky key for an editable list?

<details>
<summary>Reveal the answer</summary>

Reordering can associate state with a different item at the same position. Use an ID that persists with the item.

</details>

## 2 · A displayed total is always derived from cart items. Where should it be computed?

<details>
<summary>Reveal the answer</summary>

Derive it from the current items during rendering. Cache an expensive calculation only when measured cost justifies it.

</details>

## 3 · Two increments depend on the prior counter value. How can both updates be preserved?

<details>
<summary>Reveal the answer</summary>

Queue functional updates that each receive the previous result. Two replacements based on the same rendered snapshot can collapse to one change.

</details>

## 4 · How can switching documents intentionally discard a form draft?

<details>
<summary>Reveal the answer</summary>

Associate the editing component with the document identity using a key. Confirm that discarding is expected before remounting it.

</details>

## 5 · When does an effect need cleanup?

<details>
<summary>Reveal the answer</summary>

When it establishes a lasting relationship such as a subscription or timer. Undo the prior setup on dependency changes and unmount.

</details>

**Score out of 10**  
At 0–4, repeat the first two roadmap stages. At 5–8, reproduce each missed case. At 9–10, design a counterexample and teach the fix.

## Reading and credits

- [React team · state structure](https://react.dev/learn/choosing-the-state-structure)
- [React team · preserving state](https://react.dev/learn/preserving-and-resetting-state)
- [W3C WAI · accessible UI patterns](https://www.w3.org/WAI/ARIA/apg/patterns/)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
