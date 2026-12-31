[A–Z](../README.md) · [Choose a route](../START.md)

# Frontend questions

Answer without the notes first. Give yourself one point for a correct decision and one for explaining why. Use a missed answer to choose the next experiment.

## 1 · Should opening a new page use a link or a button?

<details>
<summary>Reveal the answer</summary>

A link with a real destination preserves navigation behaviors such as opening in another tab. Buttons suit actions performed on the current view.

</details>

## 2 · How should a form call attention to several errors?

<details>
<summary>Reveal the answer</summary>

Keep entered values, describe errors in text, provide a navigable summary and associate each message with its field.

</details>

## 3 · A request returns HTTP 404. Will fetch always reject the promise?

<details>
<summary>Reveal the answer</summary>

A received HTTP error can still produce a fulfilled Response. Check the status or ok flag before handling the body as a success.

</details>

## 4 · After closing a modal, where should focus usually go?

<details>
<summary>Reveal the answer</summary>

Return it to the control that opened the modal if it still exists. Otherwise choose the next logical place in the task.

</details>

## 5 · A phone user sees an empty screen whenever the connection drops. What states are missing?

<details>
<summary>Reveal the answer</summary>

Provide loading, empty, error and recovery states. Show preserved content with a freshness cue where appropriate and offer a safe retry.

</details>

**Score out of 10**  
At 0–4, repeat the first two roadmap stages. At 5–8, reproduce each missed case. At 9–10, design a counterexample and teach the fix.

## Reading and credits

- [W3C Web Accessibility Initiative · forms · Eric Eggert, Shadi Abou-Zahra and Brian Elton](https://www.w3.org/WAI/tutorials/forms/)
- [MDN contributors · Fetch](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch)
- [web.dev · Philip Walton, Web Vitals](https://web.dev/articles/vitals)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
