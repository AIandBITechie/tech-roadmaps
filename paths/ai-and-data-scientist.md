[A–Z](../README.md) · [Choose a route](../START.md) · AI & automation

# AI and Data Scientist

## Forecasting attendance before sign-up closes

**Start here**  
Recent headcounts are 24, 28, 32 and 60. The median forecast is 30. If 35 attend, the absolute error is 5 seats.

Write a sample input and a correct answer before using a model. Play the role of the model with response cards if you have no account.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/ai-and-data-scientist) · [View PDF](../docs/print/ai-and-data-scientist.pdf) · [Full-size diagram](../docs/charts/ai-and-data-scientist.svg)

![AI and Data Scientist flowchart with twelve modules and four checkpoints](../docs/charts/ai-and-data-scientist.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

List what is known seven days before a workshop. Draw a line separating those facts from information recorded later.

- **Frame a forecast** — Prediction cutoff · Attendance target · Decision owner
- **Inspect the sample** — Missing records · Venue mix · Capacity limits
- **Build a baseline** — Median forecast · Absolute error · Residual plot

**Checkpoint** Can you recover the forecast of 30 seats and the five-seat miss?

### 2 · Intermediate

Estimate attendance with the previous four events’ median. Compare absolute errors for small and large venues.

- **Construct features** — Lagged attendance · Calendar effects · Venue capacity
- **Split by time** — Training window · Validation month · Future holdout
- **Fit a model** — Linear baseline · Tree model · Preprocessing pipeline

**Checkpoint** Are all inputs observable seven days before the event?

### 3 · Advanced

Train a model on earlier dates. Fit transformations only on training rows and evaluate on later dates.

- **Diagnose errors** — Error by venue · Holiday bias · Outliers
- **Measure uncertainty** — Quantile forecasts · Prediction intervals · Coverage
- **Audit leakage** — Future fields · Group overlap · Training-only transforms

**Checkpoint** Does the advantage survive removal of event-day information?

### 4 · Expert

Repeat across several cutoff dates. Publish error ranges, a leakage audit and the extra seats needed under an asymmetric shortage cost.

- **Backtest the policy** — Rolling cutoffs · Season changes · Naive comparison
- **Value decisions** — Overflow costs · Unused capacity · Booking threshold
- **Track drift** — Input shifts · Delayed outcomes · Retraining rule

**Checkpoint** Can you justify the extra seats under two different shortage costs?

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
