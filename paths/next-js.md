[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# Next.js

## A catalog with a tiny interactive shortlist

**Start here**  
A catalog row holds title, price and internal margin. Only title and price belong in the public shortlist control.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/next-js) · [View PDF](../docs/print/next-js.pdf) · [Full-size diagram](../docs/charts/next-js.svg)

![Next.js flowchart with twelve modules and four checkpoints](../docs/charts/next-js.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Draw a product page and mark which parts need browser events. Keep static descriptions distinct from selections.

- **Read the app tree** — Routes · Layouts · Pages
- **Draw boundaries** — Server rendering · Client interaction · Serializable props
- **Model products** — Public title · Display price · Internal margin

**Checkpoint** Can you classify every field before sending data to the browser?

### 2 · Intermediate

Load product data in a Server Component. Pass a small serializable view to a Client Component for the shortlist button.

- **Fetch on the server** — Async component · Data selection · Error state
- **Add interactions** — Client boundary · State · Event handler
- **Navigate pages** — Dynamic route · Link · Loading UI

**Checkpoint** Does the browser receive only the shortlist fields it needs?

### 3 · Advanced

Add a slow review panel with a loading fallback. Check that private fields never appear in client props or rendered data.

- **Stream content** — Suspense · Slow panel · Fallback
- **Manage freshness** — Cache scope · Revalidation · Personalized view
- **Protect private data** — Authorization · DTO shape · Markup review

**Checkpoint** Can a delayed review load without blocking the product summary?

### 4 · Expert

Compare transferred JavaScript and data freshness before and after moving the client boundary. Test a public listing and a personalized view separately.

- **Measure delivery** — Bundle size · Hydration · First response
- **Test boundaries** — Two readers · Stale catalog · Failed request
- **Plan rollout** — Build output · Cache invalidation · Recovery

**Checkpoint** Can you shrink client code without serving private data to another reader?

## What to show

Keep a successful example and one failure with the visible recovery step. Include a reproduction checklist.

## Check your understanding

A database call ran on the server. Does that make every returned field private?

<details>
<summary>Compare your reasoning</summary>

Fields serialized into client props or visible markup cross the boundary. Select and pass only fields this reader may see.

</details>

## Read further

- [Next.js team · server and client components](https://nextjs.org/docs/app/getting-started/server-and-client-components)
- [React team · state structure](https://react.dev/learn/choosing-the-state-structure)

**Continue with** [Cloudflare](cloudflare.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
