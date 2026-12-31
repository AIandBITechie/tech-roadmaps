[A–Z](../README.md) · [Choose a route](../START.md) · Data & BI

# Redis

## A disposable cache for event availability

**Start here**  
An event has one seat. Its cached view says two. Try two bookings through the authoritative store and permit at most one success.

Start with a small sample. Name what each row means, the key that identifies it and the totals you expect before transforming anything.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/redis) · [View PDF](../docs/print/redis.pdf) · [Full-size diagram](../docs/charts/redis.svg)

![Redis flowchart with twelve modules and four checkpoints](../docs/charts/redis.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Sketch which data is authoritative and which can be rebuilt. Give a cached event a key and a freshness limit.

- **Classify data** — Source of truth · Cache entry · Freshness limit
- **Design keys** — Namespace · Record ID · Version
- **Trace lookups** — Hit · Miss · Expired key

**Checkpoint** Can you identify the authority for the last available seat?

### 2 · Intermediate

Trace cache-aside reads on a hit, miss and expiry. Invalidate after a confirmed update.

- **Add cache-aside** — Read through · Populate · Set TTL
- **Handle updates** — Database commit · Invalidation · Refetch
- **Inspect outcomes** — Hit rate · Miss rate · Stale response

**Checkpoint** Does an absent key trigger a safe source read?

### 3 · Advanced

Simulate memory pressure and compare eviction with expiration. Count misses when many readers request one expired event.

- **Plan memory** — Max memory · Eviction policy · Hot key
- **Control bursts** — Expiry jitter · Single refresh · Request limit
- **Check correctness** — Concurrent checkout · Stale view · Conditional write

**Checkpoint** Can only one sale succeed even if cached availability says two?

### 4 · Expert

Coordinate refreshes for hot keys and introduce staggered expirations. Test cache loss against an origin with limited capacity.

- **Rehearse loss** — Cold cache · Origin overload · Load shedding
- **Track health** — Evictions · Latency · Memory pressure
- **Tune the policy** — TTL comparison · Hit benefit · Recovery cost

**Checkpoint** Can the origin recover without accepting unlimited cache misses?

## What to show

Keep the raw sample, one transformation and a reconciliation table. Explain the difference between missing data and zero.

## Check your understanding

Can a 60-second expiry guarantee a key stays for 60 seconds?

<details>
<summary>Compare your reasoning</summary>

Memory pressure can evict it sooner under an eviction policy. Treat every lookup as potentially missing and keep a safe path to the source of truth.

</details>

## Read further

- [Redis · eviction](https://redis.io/docs/latest/develop/reference/eviction/)
- [MDN contributors · HTTP caching](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching)

**Continue with** [System Design](system-design.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
