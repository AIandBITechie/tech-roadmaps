[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# PHP

## A searchable library catalog with safe sorting

**Start here**  
Accept sort labels title and newest. Map newest to a predefined date column in descending order. Reject unknown labels before building the query.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/php) · [View PDF](../docs/print/php.pdf) · [Full-size diagram](../docs/charts/php.svg)

![PHP flowchart with twelve modules and four checkpoints](../docs/charts/php.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Trace query parameters from a form into a handler. Give blank, absent and invalid input distinct outcomes.

- **Trace a request** — GET parameters · Server handler · Response
- **Describe input** — Missing title · Blank query · Invalid value
- **Render safely** — Template · Text escaping · Error state

**Checkpoint** Can you explain how a missing query differs from an empty search?

### 2 · Intermediate

Use a prepared PDO statement with a bound title value. Encode text appropriately when rendering the results in HTML.

- **Connect with PDO** — Connection · Prepared statement · Bound value
- **List results** — Fetch mode · Result count · Empty page
- **Sort deliberately** — Allowed field · Direction · Tie-breaker

**Checkpoint** Can newest select the correct expression without inserting arbitrary SQL?

### 3 · Advanced

Map requested sort options to a fixed set of known columns and directions. Cover pagination and empty results with tests.

- **Page results** — Cursor · Stable order · Page size
- **Handle faults** — Exceptions · Generic response · Private log
- **Test input** — Unicode text · Unknown label · Repeated title

**Checkpoint** Does each title appear once while paging a stable catalog?

### 4 · Expert

Profile repeated page requests, add a stable tie-breaker and compare query plans. Keep raw database errors out of responses.

- **Profile queries** — Execution plan · Index fit · Round trips
- **Control output** — Data minimization · URL encoding · HTML context
- **Prepare release** — Config separation · Integration tests · Rollback

**Checkpoint** Can the faster query preserve ordering and private diagnostics?

## What to show

Keep a successful example and one failure with the visible recovery step. Include a reproduction checklist.

## Check your understanding

Can a placeholder represent a column name in an ORDER BY clause?

<details>
<summary>Compare your reasoning</summary>

A bound value represents data, not SQL structure. Choose a complete sort expression from a small trusted mapping and bind only the data values.

</details>

## Read further

- [PHP documentation team · PDO prepared statements](https://www.php.net/manual/en/pdo.prepared-statements.php)
- [OWASP · REST security](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html)

**Continue with** [Laravel](laravel.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
