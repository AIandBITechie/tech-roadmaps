[A–Z](../README.md) · [Choose a route](../START.md) · Cloud & operations

# Cloudflare

## A cache policy for a club website

**Start here**  
Compare /poster-v2.png, /calendar and /me. Mark which response may contain a reader’s name and must stay out of shared caches.

Draw components and trace a request on paper. Simulate timing, cost and failure with a table. No cloud subscription is required.

## Roadmap

### 1 · Beginner

Classify a public poster, event calendar and member page. Write down who may see each response.

### 2 · Intermediate

Design cache headers for versioned images and a short-lived public calendar. Explicitly bypass shared caching for private views.

### 3 · Advanced

Trace a simulated request through browser, edge and origin. Vary the locale and verify the cache distinguishes localized responses.

### 4 · Expert

Plan a correction during a traffic spike. Compare purging one asset with issuing a versioned URL and estimate origin load.

## What to show

Show a normal trace, a failure timeline and a recovery check. Label estimates separately from real measurements.

## Check your understanding

The image was purged at the edge. Why does one reader still see it?

<details>
<summary>Compare your reasoning</summary>

The browser may have a separate fresh copy. Use a new asset URL for the correction and update the page that points to it.

</details>

## Read further

- [Cloudflare · cache behavior](https://developers.cloudflare.com/cache/concepts/default-cache-behavior/)
- [MDN contributors · HTTP caching](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching)

**Continue with** [Network Engineer](network-engineer.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
