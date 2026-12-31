[A–Z](../README.md) · [Choose a route](../START.md) · Cloud & operations

# Cloudflare

## A cache policy for a club website

**Start here**  
Compare /poster-v2.png, /calendar and /me. Mark which response may contain a reader’s name and must stay out of shared caches.

Draw components and trace a request on paper. Simulate timing, cost and failure with a table. No cloud subscription is required.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/cloudflare) · [View PDF](../docs/print/cloudflare.pdf) · [Full-size diagram](../docs/charts/cloudflare.svg)

![Cloudflare flowchart with twelve modules and four checkpoints](../docs/charts/cloudflare.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Classify a public poster, event calendar and member page. Write down who may see each response.

- **Trace a visit** — Browser · Edge · Origin
- **Classify content** — Static poster · Calendar · Member page
- **Read HTTP** — Method · Status · Headers

**Checkpoint** Can you flag the response that must remain private?

### 2 · Intermediate

Design cache headers for versioned images and a short-lived public calendar. Explicitly bypass shared caching for private views.

- **Choose lifetimes** — Browser TTL · Edge TTL · Revalidation
- **Design keys** — Path · Query string · Locale
- **Set cache rules** — Eligibility · Bypass · Priority

**Checkpoint** Do two languages receive distinct public copies?

### 3 · Advanced

Trace a simulated request through browser, edge and origin. Vary the locale and verify the cache distinguishes localized responses.

- **Inspect freshness** — Age · Cache status · ETag
- **Handle revisions** — Asset version · Targeted purge · Origin check
- **Test separation** — Signed-in view · Anonymous view · Personalized data

**Checkpoint** Can you explain why an edge purge leaves some old images visible?

### 4 · Expert

Plan a correction during a traffic spike. Compare purging one asset with issuing a versioned URL and estimate origin load.

- **Manage demand** — Cache hit rate · Origin requests · Peak load
- **Simulate failure** — Stale policy · Error response · Recovery
- **Roll back rules** — Test URL · Staged change · Rule history

**Checkpoint** Can you update a poster during a spike without caching member data?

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
