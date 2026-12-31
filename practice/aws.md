[A–Z](../README.md) · [Choose a route](../START.md)

# AWS practice

A photo pipeline receives repeat notifications, a corrupt file and an evening traffic burst. Choose a response at each step, then open the explanation.

## 1 · The same version arrives twice. Which key helps make processing repeatable?

A. A new random key for every attempt

B. The input version plus the transformation identity and object key

<details>
<summary>Reveal the answer</summary>

**B** — A stable key groups retries of one logical operation. Record outcomes durably so the second delivery can reuse the first result.

</details>

## 2 · An invalid image keeps coming back. What should happen?

A. Limit attempts and isolate it for inspection

B. Let the worker retry it indefinitely

<details>
<summary>Reveal the answer</summary>

**A** — Permanent failures consume healthy capacity. Save a reason, route the item to review and define safe replay after correction.

</details>

## 3 · Which recovery check is stronger?

A. Confirm a backup exists

B. Restore a fictional input and verify its output within the target time

<details>
<summary>Reveal the answer</summary>

**B** — A restore drill tests data, permissions, instructions and elapsed time together. A successful copy alone tests only one step.

</details>

**Your result**  
Count one point for each correct choice. Revisit every missed decision and describe one example where your original answer would fail.

## Reading and credits

- [AWS · Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html)
- [AWS · handling duplicate messages](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues-at-least-once-delivery.html)
- [AWS · reliability pillar](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/welcome.html)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
