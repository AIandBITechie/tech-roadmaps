[A–Z](../README.md) · [Choose a route](../START.md) · Cloud & operations

# Network Engineer

## A request journey from hostname to response

**Start here**  
One cache saved yesterday’s address at 09:55 for 15 minutes. The address changed at 10:00. It may still return the old answer at 10:04.

Draw components and trace a request on paper. Simulate timing, cost and failure with a table. No cloud subscription is required.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/network-engineer) · [View PDF](../docs/print/network-engineer.pdf) · [Full-size diagram](../docs/charts/network-engineer.svg)

![Network Engineer flowchart with twelve modules and four checkpoints](../docs/charts/network-engineer.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Draw a client, resolver, router and web server. Separate a hostname, an IP address and a port.

- **Identify endpoints** — Host name · IP address · Port
- **Sketch a path** — Client · Router · Server
- **Separate layers** — Link · Transport · Application

**Checkpoint** Can you explain why a hostname and a port serve different purposes?

### 2 · Intermediate

Trace a fictional lookup through resolver caches to an authoritative answer. Record a time to live for each response.

- **Resolve names** — Resolver · Authoritative server · TTL
- **Open a connection** — Route · TCP handshake · TLS identity
- **Read a response** — HTTP status · Headers · Timing

**Checkpoint** Can you calculate when the 09:55 cached address expires?

### 3 · Advanced

Study synthetic logs for name resolution failure, connection timeout and an HTTP error. Identify the last successful step in each case.

- **Read sample logs** — DNS failure · Connection timeout · HTTP error
- **Compare locations** — Cache age · Path delay · Origin state
- **Check dependencies** — Routing table · Approved rules · Service availability

**Checkpoint** Can you identify the last successful layer for each failure?

### 4 · Expert

Plan a service move with earlier TTL reduction, overlap and rollback. Explain which cached records may remain during the transition.

- **Plan a move** — Lower TTL · Overlap period · New address
- **Validate service** — Synthetic request · Error rate · Latency
- **Prepare rollback** — Earlier address · Cache expiry · Monitoring window

**Checkpoint** Can both locations keep reaching a healthy service during propagation?

## What to show

Show a normal trace, a failure timeline and a recovery check. Label estimates separately from real measurements.

## Check your understanding

Two offices resolve the same name differently after a move. Is one server necessarily down?

<details>
<summary>Compare your reasoning</summary>

Their resolvers may hold answers from different times. Compare cache ages and authoritative data before drawing a conclusion about the application.

</details>

## Read further

- [Cloudflare Learning Center · DNS](https://www.cloudflare.com/learning/dns/what-is-dns/)
- [MDN contributors · HTTP caching](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching)

**Continue with** [Cloudflare](cloudflare.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
