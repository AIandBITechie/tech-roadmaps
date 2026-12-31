[A–Z](../README.md) · [Choose a route](../START.md)

# Node.js questions

Answer without the notes first. Give yourself one point for a correct decision and one for explaining why. Use a missed answer to choose the next experiment.

## 1 · A stream chunk ends halfway through a CSV record. Is it safe to parse the chunk as a complete row?

<details>
<summary>Reveal the answer</summary>

Chunk boundaries reflect transport. Preserve partial input and use a CSV-aware parser that handles quotes and embedded line breaks.

</details>

## 2 · Why does a long synchronous computation delay unrelated requests?

<details>
<summary>Reveal the answer</summary>

It occupies the event loop thread that runs callbacks. Limit work per turn or use a bounded worker pool for sufficiently heavy computation.

</details>

## 3 · A writer signals backpressure. What happens to the next chunk?

<details>
<summary>Reveal the answer</summary>

Wait until the destination is ready before producing more. A stream pipeline can coordinate this and forward errors.

</details>

## 4 · How should a server respond to a client disconnect during a large export?

<details>
<summary>Reveal the answer</summary>

Propagate cancellation to the underlying work, close resources and prevent a partial output from being marked as successful.

</details>

## 5 · Why compare memory at different file sizes?

<details>
<summary>Reveal the answer</summary>

A tool that buffers the whole input may look fine on a small file. Measure peak use at fixed concurrency and include a slow destination.

</details>

**Score out of 10**  
At 0–4, repeat the first two roadmap stages. At 5–8, reproduce each missed case. At 9–10, design a counterexample and teach the fix.

## Reading and credits

- [Node.js contributors · stream backpressure](https://nodejs.org/en/learn/modules/backpressuring-in-streams)
- [MDN contributors · promises](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises)
- [Google SRE · Rob Ewaschuk, edited by Betsy Beyer](https://sre.google/sre-book/monitoring-distributed-systems/)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
