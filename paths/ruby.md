[A–Z](../README.md) · [Choose a route](../START.md) · Languages & foundations

# Ruby

## A readable expense summary from a stream

**Start here**  
Use tea 250, travel 500 and tea 75 cents. Expect tea 325 and travel 500. Add a blank amount and report its line number.

Use a local toolchain or trace variables in a table by hand. Start with one normal input, one boundary and one empty case.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/ruby) · [View PDF](../docs/print/ruby.pdf) · [Full-size diagram](../docs/charts/ruby.svg)

![Ruby flowchart with twelve modules and four checkpoints](../docs/charts/ruby.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Represent an expense with a category and integer cents. Use a block to select valid records.

- **Model an expense** — Symbol key · String label · Integer cents
- **Use blocks** — Each · Select · Map
- **Check records** — Blank field · Type conversion · Line number

**Checkpoint** Can you distinguish a blank amount from zero cents?

### 2 · Intermediate

Use Enumerable operations to compute totals. Compare grouping full records with updating one running amount per category.

- **Explore Enumerable** — Group by · Tally · Reduce
- **Accumulate totals** — Hash default · Category key · Running sum
- **Write examples** — Minitest · Empty source · One category

**Checkpoint** Do tea and travel total 325 and 500 cents?

### 3 · Advanced

Add a lazy parsing step and surface line numbers for invalid input. Test an empty source and a category that appears only once.

- **Read lazily** — Enumerator · Lazy map · Take
- **Handle failures** — Exception type · Rejected line · Error message
- **Control memory** — Grouping cost · Accumulator size · Terminal operation

**Checkpoint** Can you explain why converting to an array retains every result?

### 4 · Expert

Profile a full grouping versus one-pass accumulation. Explain which terminal operations still force the entire sequence.

- **Benchmark designs** — Input size · Allocation count · Elapsed time
- **Refine the API** — Block contract · Return object · Error policy
- **Verify reuse** — Second pass · New iterator · Fixture parity

**Checkpoint** Does the one-pass version preserve totals and error locations?

## What to show

Include inputs, outputs and a short explanation of how the work grows as the input increases.

## Check your understanding

Does using lazy automatically make a final to_a cheap?

<details>
<summary>Compare your reasoning</summary>

Converting the whole result to an array still stores every output. Limit the sequence first or reduce it to the small summary you need.

</details>

## Read further

- [Ruby community · Enumerable](https://docs.ruby-lang.org/en/master/Enumerable.html)
- [Ruby community · testing with Minitest](https://docs.seattlerb.org/minitest/)
- [Rails contributors · database queries](https://guides.rubyonrails.org/active_record_querying.html)

**Continue with** [Ruby on Rails](ruby-on-rails.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
