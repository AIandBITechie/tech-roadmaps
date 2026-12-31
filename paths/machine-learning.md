[A–Z](../README.md) · [Choose a route](../START.md) · AI & automation

# Machine Learning

## A classifier for workshop no-shows

**Start here**  
Start with 9 true positives, 3 false positives, 6 false negatives and 82 true negatives. Verify that all 100 visits are accounted for.

Write a sample input and a correct answer before using a model. Play the role of the model with response cards if you have no account.

## Roadmap

### 1 · Beginner

Define the positive class and a prediction time. Calculate the accuracy of always predicting attendance.

### 2 · Intermediate

Split by time, train a simple baseline and fill out a confusion matrix from held-out examples.

### 3 · Advanced

Change the threshold and calculate missed no-shows and unnecessary reminders. Compare two attendance groups separately.

### 4 · Expert

Choose a threshold under a fixed reminder budget. Check calibration over time and specify when to retire the model.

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
