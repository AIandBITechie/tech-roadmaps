[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# Ruby on Rails

## A reading club page without repeated queries

**Start here**  
Create ten books across two authors. Compare the number of author reads when walking the list with and without preloading.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/ruby-on-rails) · [View PDF](../docs/print/ruby-on-rails.pdf) · [Full-size diagram](../docs/charts/ruby-on-rails.svg)

![Ruby on Rails flowchart with twelve modules and four checkpoints](../docs/charts/ruby-on-rails.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Model authors and titles with associations. Predict the SQL requests needed to display ten book rows.

- **Define records** — Active Record · Migration · Foreign key
- **Model links** — Belongs to · Has many · Association
- **Read requests** — Route · Controller · View

**Checkpoint** Can you predict how a view reaches an author’s name?

### 2 · Intermediate

Capture query counts while rendering a list. Compare accessing each author separately with preloading the association.

- **Query a list** — Where · Order · Limit
- **Inspect execution** — SQL log · Lazy load · Query count
- **Load associations** — Includes · Preload · Eager load

**Checkpoint** Does query count remain bounded as the list grows?

### 3 · Advanced

Add pagination and filtering on a related table. Verify both unique book IDs and displayed author data.

- **Add filters** — Join · Related condition · Distinct IDs
- **Paginate safely** — Stable order · Page boundary · Repeated author
- **Test the page** — Empty list · Missing relation · Correct names

**Checkpoint** Do joins preserve the intended number of distinct books?

### 4 · Expert

Set a query-count regression test across different page sizes. Compare join fan-out with separate preloads and record memory use.

- **Compare cost** — Rows transferred · Object allocation · Round trips
- **Prevent regression** — Query budget · Strict loading · Integration test
- **Release safely** — Index migration · Load check · Rollback

**Checkpoint** Can you defend preloading versus a join for this page size?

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
