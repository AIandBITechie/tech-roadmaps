[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# Backend for Beginners

## Your first request and response

**Start here**  
Write GET /books/7 and a response with title “Small Skies”. Repeat with /books/8 and no matching entry.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

### 1 · Beginner

On two cards write a request for book 7 and the matching book. Label the method, path and returned data.

### 2 · Intermediate

Write a second response for a missing book. Use 200 for the existing record and 404 for one that cannot be found.

### 3 · Advanced

Use a dictionary to simulate the handler. Reject a malformed identifier separately from a valid but missing one.

### 4 · Expert

Design a tiny contract test that another learner can run by hand. Extend it to distinguish an empty collection from an absent individual book.

## What to show

Keep a successful example and one failure with the visible recovery step. Include a reproduction checklist.

## Check your understanding

An existing library contains no books. Should its book list be a 404?

<details>
<summary>Compare your reasoning</summary>

An existing collection with no entries can return a successful response with an empty array. A missing individual book is a different case.

</details>

## Read further

- [MDN contributors · HTTP messages](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Messages)
- [MDN contributors · server-side programming](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/First_steps/Introduction)

**Continue with** [Backend](backend.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
