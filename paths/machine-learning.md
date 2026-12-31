[A–Z](../README.md) · [Choose a route](../START.md) · AI & automation

# Machine Learning

## A classifier for workshop no-shows

**Start here**  
Start with 9 true positives, 3 false positives, 6 false negatives and 82 true negatives. Verify that all 100 visits are accounted for.

Write a sample input and a correct answer before using a model. Play the role of the model with response cards if you have no account.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/machine-learning) · [View PDF](../docs/print/machine-learning.pdf) · [Full-size diagram](../docs/charts/machine-learning.svg)

![Machine Learning flowchart with twelve modules and four checkpoints](../docs/charts/machine-learning.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Define the positive class and a prediction time. Calculate the accuracy of always predicting attendance.

- **Define prediction** — Positive class · Label window · Decision time
- **Explore inputs** — Class balance · Nulls · Useful signals
- **Set a baseline** — Majority class · Accuracy · Error count

**Checkpoint** Can you explain why high accuracy may miss every no-show?

### 2 · Intermediate

Split by time, train a simple baseline and fill out a confusion matrix from held-out examples.

- **Split samples** — Past training · Later validation · Final holdout
- **Build a pipeline** — Imputation · Encoding · Classifier
- **Measure performance** — Confusion matrix · Precision · Recall

**Checkpoint** Can you recover precision of 75% and recall of 60%?

### 3 · Advanced

Change the threshold and calculate missed no-shows and unnecessary reminders. Compare two attendance groups separately.

- **Tune the decision** — Threshold · Reminder budget · Missed visits
- **Compare models** — Logistic model · Trees · Validation score
- **Check groups** — Sample size · False positives · Recall gaps

**Checkpoint** Can you choose a cutoff without looking at the final test labels?

### 4 · Expert

Choose a threshold under a fixed reminder budget. Check calibration over time and specify when to retire the model.

- **Calibrate scores** — Probability bands · Observed frequency · Calibration curve
- **Watch production** — Delayed labels · Data drift · Feature freshness
- **Retire responsibly** — Fallback rule · Rollback threshold · Owner

**Checkpoint** Can you identify when reminders no longer justify their cost?

## What to show

Save the cases, a baseline result, a changed result and one failure that still needs review.

## Check your understanding

Of 12 flagged visits, 9 were true no-shows. There were 15 no-shows in all. What are precision and recall?

<details>
<summary>Compare your reasoning</summary>

Precision is 9 divided by 12, or 75%. Recall is 9 divided by 15, or 60%. One measures the quality of flags and the other measures coverage.

</details>

## Read further

- [Google · Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course)
- [Google · classification metrics](https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall)

**Continue with** [MLOps](mlops.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
