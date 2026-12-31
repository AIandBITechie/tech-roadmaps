[A–Z](../README.md) · [Choose a route](../START.md)

# JavaScript questions

Answer without the notes first. Give yourself one point for a correct decision and one for explaining why. Use a missed answer to choose the next experiment.

## 1 · What is the output order for a synchronous A, a resolved promise callback B and a synchronous C?

<details>
<summary>Reveal the answer</summary>

A, C, B. The current synchronous work completes before the queued promise reaction executes.

</details>

## 2 · Why can a chain finish before a nested request?

<details>
<summary>Reveal the answer</summary>

The callback may have started the request without returning its promise. Return or await the work so failures and completion reach the caller.

</details>

## 3 · What is the difference between zero and a missing price when applying defaults?

<details>
<summary>Reveal the answer</summary>

A truthiness fallback replaces zero too. A nullish fallback preserves zero and substitutes only for null or undefined.

</details>

## 4 · A copied array contains an object from the original. Does changing that object affect both arrays?

<details>
<summary>Reveal the answer</summary>

A shallow copy keeps the same nested object reference. Create a new object for the changed entry if the original must stay intact.

</details>

## 5 · Why might a test of an asynchronous calculation pass before its assertion runs?

<details>
<summary>Reveal the answer</summary>

The test can finish before the work settles. Return the promise or await the assertion so the runner observes success or failure.

</details>

**Score out of 10**  
At 0–4, repeat the first two roadmap stages. At 5–8, reproduce each missed case. At 9–10, design a counterexample and teach the fix.

## Reading and credits

- [MDN contributors · promises](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises)
- [MDN contributors · Fetch](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch)
- [Jest contributors · asynchronous tests](https://jestjs.io/docs/asynchronous)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
