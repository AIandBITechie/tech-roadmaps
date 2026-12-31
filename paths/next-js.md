[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# Next.js

## A catalog with a tiny interactive shortlist

**Start here**  
A catalog row holds title, price and internal margin. Only title and price belong in the public shortlist control.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

### 1 · Beginner

Draw a product page and mark which parts need browser events. Keep static descriptions distinct from selections.

### 2 · Intermediate

Load product data in a Server Component. Pass a small serializable view to a Client Component for the shortlist button.

### 3 · Advanced

Add a slow review panel with a loading fallback. Check that private fields never appear in client props or rendered data.

### 4 · Expert

Compare transferred JavaScript and data freshness before and after moving the client boundary. Test a public listing and a personalized view separately.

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
