[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# Backend for Beginners

## Your first request and response

**Start here**  
Write GET /books/7 and a response with title “Small Skies”. Repeat with /books/8 and no matching entry.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/backend-for-beginners) · [View PDF](../docs/print/backend-for-beginners.pdf) · [Full-size diagram](../docs/charts/backend-for-beginners.svg)

![Backend for Beginners flowchart with twelve modules and four checkpoints](../docs/charts/backend-for-beginners.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

On two cards write a request for book 7 and the matching book. Label the method, path and returned data.

- **Name the parties** — Browser · Server · Message
- **Choose a resource** — Library · Book · Number
- **Draw the exchange** — Request · Lookup · Response

**Checkpoint** Can you point to the part that identifies book 7?

### 2 · Intermediate

Write a second response for a missing book. Use 200 for the existing record and 404 for one that cannot be found.

- **Ask for a book** — GET · Path · Identifier
- **Describe a reply** — Status code · Headers · Body
- **Try two cards** — Existing title · Missing title · Empty list

**Checkpoint** Can you explain when to use 200 and when to use 404?

### 3 · Advanced

Use a dictionary to simulate the handler. Reject a malformed identifier separately from a valid but missing one.

- **Build a paper handler** — Dictionary · Key lookup · Return value
- **Check input** — Number · Missing ID · Wrong shape
- **Write examples** — Book 7 · Book 8 · Bad identifier

**Checkpoint** Can a malformed request be distinguished from a valid missing record?

### 4 · Expert

Design a tiny contract test that another learner can run by hand. Extend it to distinguish an empty collection from an absent individual book.

- **Prepare a test** — Request card · Expected status · Expected body
- **Try an empty catalog** — Existing collection · Zero records · Empty array
- **Share the exercise** — Instructions · Test table · Correction

**Checkpoint** Can a classmate predict all replies with no extra hints?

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
