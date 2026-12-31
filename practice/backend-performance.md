[A–Z](../README.md) · [Choose a route](../START.md)

# Backend Performance practice

A catalog endpoint feels slow while the average response time looks normal. Choose a response at each step, then open the explanation.

## 1 · Which measurement should you request first?

A. The slowest request ever recorded

B. Latency percentiles by route, error rate and load over the same interval

<details>
<summary>Reveal the answer</summary>

**B** — A single outlier is hard to interpret. The distribution and traffic level reveal whether the problem affects a meaningful group.

</details>

## 2 · Fetching 50 results triggers 51 database calls. What experiment isolates the issue?

A. Batch the related reads and compare both output and query count

B. Add more application workers first

<details>
<summary>Reveal the answer</summary>

**A** — Repeated lookups grow with result count. Compare equivalent payloads at several sizes before and after combining the reads.

</details>

## 3 · A dependency slows during a peak. How do you keep the backlog bounded?

A. Set deadlines, limit concurrency and reject excess work predictably

B. Allow unlimited retries on every request

<details>
<summary>Reveal the answer</summary>

**A** — Retries add load exactly when capacity is scarce. Compare useful completions and tail latency under a controlled burst.

</details>

**Your result**  
Count one point for each correct choice. Revisit every missed decision and describe one example where your original answer would fail.

## Reading and credits

- [Google SRE · Rob Ewaschuk, edited by Betsy Beyer](https://sre.google/sre-book/monitoring-distributed-systems/)
- [PostgreSQL Global Development Group · query plans](https://www.postgresql.org/docs/current/using-explain.html)
- [Google SRE · Chris Jones, John Wilkes, Niall Murphy and Cody Smith, edited by Betsy Beyer](https://sre.google/sre-book/service-level-objectives/)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
