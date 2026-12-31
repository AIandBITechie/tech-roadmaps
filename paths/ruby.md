[A–Z](../README.md) · [Choose a route](../START.md) · Languages & foundations

# Ruby

## A readable expense summary from a stream

**Start here**  
Use tea 250, travel 500 and tea 75 cents. Expect tea 325 and travel 500. Add a blank amount and report its line number.

Use a local toolchain or trace variables in a table by hand. Start with one normal input, one boundary and one empty case.

## Roadmap

### 1 · Beginner

Represent an expense with a category and integer cents. Use a block to select valid records.

### 2 · Intermediate

Use Enumerable operations to compute totals. Compare grouping full records with updating one running amount per category.

### 3 · Advanced

Add a lazy parsing step and surface line numbers for invalid input. Test an empty source and a category that appears only once.

### 4 · Expert

Profile a full grouping versus one-pass accumulation. Explain which terminal operations still force the entire sequence.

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
