[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# Ruby on Rails

## A reading club page without repeated queries

**Start here**  
Create ten books across two authors. Compare the number of author reads when walking the list with and without preloading.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

### 1 · Beginner

Model authors and titles with associations. Predict the SQL requests needed to display ten book rows.

### 2 · Intermediate

Capture query counts while rendering a list. Compare accessing each author separately with preloading the association.

### 3 · Advanced

Add pagination and filtering on a related table. Verify both unique book IDs and displayed author data.

### 4 · Expert

Set a query-count regression test across different page sizes. Compare join fan-out with separate preloads and record memory use.

## What to show

Keep a successful example and one failure with the visible recovery step. Include a reproduction checklist.

## Check your understanding

Ten books become fifty and database calls rise almost one for one. What pattern fits?

<details>
<summary>Compare your reasoning</summary>

Lazy association loading can create one lookup per displayed record. Preload the data needed by the view and prove the count stays bounded as the page grows.

</details>

## Read further

- [Rails contributors · database queries](https://guides.rubyonrails.org/active_record_querying.html)
- [PostgreSQL Global Development Group · SQL tutorial](https://www.postgresql.org/docs/current/tutorial-sql.html)

**Continue with** [Ruby](ruby.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
