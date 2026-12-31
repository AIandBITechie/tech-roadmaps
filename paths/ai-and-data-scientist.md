[A–Z](../README.md) · [Choose a route](../START.md) · AI & automation

# AI and Data Scientist

## Forecasting attendance before sign-up closes

**Start here**  
Recent headcounts are 24, 28, 32 and 60. The median forecast is 30. If 35 attend, the absolute error is 5 seats.

Write a sample input and a correct answer before using a model. Play the role of the model with response cards if you have no account.

## Roadmap

### 1 · Beginner

List what is known seven days before a workshop. Draw a line separating those facts from information recorded later.

### 2 · Intermediate

Estimate attendance with the previous four events’ median. Compare absolute errors for small and large venues.

### 3 · Advanced

Train a model on earlier dates. Fit transformations only on training rows and evaluate on later dates.

### 4 · Expert

Repeat across several cutoff dates. Publish error ranges, a leakage audit and the extra seats needed under an asymmetric shortage cost.

## What to show

Save the cases, a baseline result, a changed result and one failure that still needs review.

## Check your understanding

A model using badges printed on event day looks excellent. Why remove it?

<details>
<summary>Compare your reasoning</summary>

At prediction time the printer has not run. That field leaks future information. Rebuild a snapshot as of the actual decision date and score again.

</details>

## Read further

- [scikit-learn contributors · leakage and common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html)
- [OpenIntro Statistics · David Diez, Mine Çetinkaya-Rundel and Christopher Barr](https://www.openintro.org/book/os/)

**Continue with** [Machine Learning](machine-learning.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
