[A–Z](../README.md) · [Choose a route](../START.md) · AI & automation

# AI Product Builder

## A suggestion box that groups repeated requests

**Start here**  
Compare “Need CSV download” with “Export rows to a spreadsheet” and “Delete downloaded files.” Which pair deserves a human look?

Write a sample input and a correct answer before using a model. Play the role of the model with response cards if you have no account.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/ai-product-builder) · [View PDF](../docs/print/ai-product-builder.pdf) · [Full-size diagram](../docs/charts/ai-product-builder.svg)

![AI Product Builder flowchart with twelve modules and four checkpoints](../docs/charts/ai-product-builder.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Pick a decision a person makes, such as merging duplicate suggestions. Write down the cost of an incorrect merge.

- **Find the decision** — Duplicate requests · Review owner · Merge consequences
- **Study examples** — True duplicates · Similar wording · Distinct requests
- **Set the baseline** — Title cleanup · Exact matches · Missed pairs

**Checkpoint** Can you explain why deletion and download requests belong apart?

### 2 · Intermediate

Try normalized title matching first. Show the proposed pair and keep a visible decline action.

- **Prototype suggestions** — Similarity score · Reason preview · Confidence range
- **Design controls** — Accept or decline · Undo action · Activity record
- **Plan measurement** — Review time · Merge errors · Missed matches

**Checkpoint** Can a reviewer undo a mistaken merge without losing either suggestion?

### 3 · Advanced

Prepare ambiguous pairs and compare a model with the simple rule. Record accepted, rejected and later reversed suggestions.

- **Test blind pairs** — Hidden labels · Independent review · Disagreement
- **Pick a threshold** — Precision and recall · Capacity limits · Error costs
- **Protect users** — Data minimization · Consent · Manual fallback

**Checkpoint** Did you audit both accepted suggestions and cases the system skipped?

### 4 · Expert

Set a launch threshold for wrongful merges, design an undo log and estimate review minutes saved per 100 requests.

- **Run a pilot** — Shadow mode · Cohort rollout · Stop criteria
- **Calculate benefit** — Minutes saved · Review expense · Repair costs
- **Learn from feedback** — Reversed merges · Label updates · Drift review

**Checkpoint** Is the time saved worth the cost of wrong merges under peak load?

## What to show

Save the cases, a baseline result, a changed result and one failure that still needs review.

## Check your understanding

Reviewers accept 90% of suggestions. Is that enough to launch?

<details>
<summary>Compare your reasoning</summary>

Acceptance can reflect haste. Audit a random sample of accepted pairs and a sample of unflagged items. Measure harmful merges and missed duplicates before launch.

</details>

## Read further

- [Google · Rules of ML, Martin Zinkevich](https://developers.google.com/machine-learning/guides/rules-of-ml)
- [OpenAI · evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices/)
- [Google · classification metrics](https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall)

**Continue with** [Product Manager](product-manager.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
