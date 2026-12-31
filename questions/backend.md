[A–Z](../README.md) · [Choose a route](../START.md)

# Backend questions

Answer without the notes first. Give yourself one point for a correct decision and one for explaining why. Use a missed answer to choose the next experiment.

## 1 · A partial update omits the phone field. Must the stored phone be cleared?

<details>
<summary>Reveal the answer</summary>

Only if the contract defines that behavior. Many partial-update formats distinguish absence from an explicit null. Test both and document the choice.

</details>

## 2 · One insert succeeds and its companion insert fails. What keeps the database consistent?

<details>
<summary>Reveal the answer</summary>

A shared transaction can roll back both changes. Effects outside that database need a separate delivery or reconciliation strategy.

</details>

## 3 · Where does offset pagination struggle?

<details>
<summary>Reveal the answer</summary>

New records inserted ahead of the current offset can make items repeat or disappear between pages. Use a stable ordered cursor where appropriate.

</details>

## 4 · When is a cache entry safe to share?

<details>
<summary>Reveal the answer</summary>

Only when the returned representation is authorized and equivalent for every recipient sharing the key. Account and locale can both affect that decision.

</details>

## 5 · A worker sent a notification but never marked the job complete. How should a retry behave?

<details>
<summary>Reveal the answer</summary>

Check a durable delivery identity or reconcile with the provider first. Retrying a non-idempotent side effect blindly can send a second message.

</details>

**Score out of 10**  
At 0–4, repeat the first two roadmap stages. At 5–8, reproduce each missed case. At 9–10, design a counterexample and teach the fix.

## Reading and credits

- [Microsoft Azure Architecture Center · API design](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design)
- [PostgreSQL Global Development Group · transactions](https://www.postgresql.org/docs/current/tutorial-transactions.html)
- [AWS · retry and idempotency, Malcolm Featonby](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
