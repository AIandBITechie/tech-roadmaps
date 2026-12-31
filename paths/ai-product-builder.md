[A–Z](../README.md) · [Choose a route](../START.md) · AI & automation

# AI Product Builder

## A suggestion box that groups repeated requests

**Start here**  
Compare “Need CSV download” with “Export rows to a spreadsheet” and “Delete downloaded files.” Which pair deserves a human look?

Write a sample input and a correct answer before using a model. Play the role of the model with response cards if you have no account.

## Roadmap

### 1 · Beginner

Pick a decision a person makes, such as merging duplicate suggestions. Write down the cost of an incorrect merge.

### 2 · Intermediate

Try normalized title matching first. Show the proposed pair and keep a visible decline action.

### 3 · Advanced

Prepare ambiguous pairs and compare a model with the simple rule. Record accepted, rejected and later reversed suggestions.

### 4 · Expert

Set a launch threshold for wrongful merges, design an undo log and estimate review minutes saved per 100 requests.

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
