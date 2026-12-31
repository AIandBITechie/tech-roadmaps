[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# Frontend

## A course finder that behaves on a slow connection

**Start here**  
The input changes at 0 and 30 ms. The second request finishes at 80 ms and the first at 200 ms. The second result must remain visible.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

### 1 · Beginner

Create a landmark, search label and list. Make every action available with a keyboard before adding styling.

### 2 · Intermediate

Fetch a local catalog and render loading, empty, success and failure states. Keep the current search in the URL.

### 3 · Advanced

Reverse the order of two responses in a test. Ignore stale results and announce the updated count without moving focus.

### 4 · Expert

Profile typing on a long list and compare approaches to rendering fewer rows. Check keyboard navigation and browser history after optimization.

## What to show

Keep a successful example and one failure with the visible recovery step. Include a reproduction checklist.

## Check your understanding

The field shows “SQL” but the list shows results for “S”. What happened?

<details>
<summary>Compare your reasoning</summary>

The older request finished last and replaced the current state. Match responses to the latest search identifier and ignore outdated results.

</details>

## Read further

- [MDN contributors · core web skills](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core)
- [web.dev · Philip Walton, Web Vitals](https://web.dev/articles/vitals)
- [MDN contributors · Fetch](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch)

**Continue with** [React](react.md) · [Five more questions](../questions/frontend.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
