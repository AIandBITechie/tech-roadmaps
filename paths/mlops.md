[A–Z](../README.md) · [Choose a route](../START.md) · AI & automation

# MLOps

## A release register for a prediction service

**Start here**  
Run A uses minutes, run B uses seconds. Replaying B with A’s conversion can silently change a 2-minute feature into 120.

Write a sample input and a correct answer before using a model. Play the role of the model with response cards if you have no account.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/mlops) · [View PDF](../docs/print/mlops.pdf) · [Full-size diagram](../docs/charts/mlops.svg)

![MLOps flowchart with twelve modules and four checkpoints](../docs/charts/mlops.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Record a model ID, dataset snapshot, feature recipe and evaluation score for two fictional runs.

- **Inventory a run** — Model ID · Data snapshot · Feature recipe
- **Define outcomes** — Target · Score · Baseline
- **Track dependencies** — Environment · Code revision · Units

**Checkpoint** Can you identify exactly which units each model expects?

### 2 · Intermediate

Build a repeatable validation checklist for missing values, expected ranges and performance against a baseline.

- **Validate data** — Schema · Range checks · Missing rate
- **Automate training** — Repeatable split · Feature pipeline · Evaluation
- **Register artifacts** — Version · Metrics · Approval

**Checkpoint** Can you reconstruct run A from its register entry?

### 3 · Advanced

Simulate a shadow release. Log prediction distributions separately from quality metrics that require delayed labels.

- **Test a candidate** — Shadow traffic · Prediction difference · Latency
- **Watch shifts** — Inputs · Prediction distribution · Delayed labels
- **Gate release** — Quality floor · Error budget · Fallback

**Checkpoint** Can you distinguish an input shift from confirmed quality loss?

### 4 · Expert

Rehearse rollback when a new feature disappears. Restore compatible preprocessing and model versions together and verify the baseline can still serve.

- **Roll back together** — Feature version · Model version · Serving config
- **Rehearse failure** — Missing field · Unit change · Incompatible schema
- **Plan retraining** — Trigger · Review · Retirement

**Checkpoint** Can the previous model serve correct inputs after a rollback?

## What to show

Save the cases, a baseline result, a changed result and one failure that still needs review.

## Check your understanding

The feature distribution changed yesterday. Does that prove the predictions got worse?

<details>
<summary>Compare your reasoning</summary>

Distribution drift is a warning. Check data capture and the affected segments immediately, then compare actual outcomes when labels arrive before declaring accuracy loss.

</details>

## Read further

- [Google Cloud · ML automation](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning)
- [scikit-learn contributors · leakage and common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html)
- [Google · Rules of ML, Martin Zinkevich](https://developers.google.com/machine-learning/guides/rules-of-ml)

**Continue with** [Inference Engineering](inference-engineering.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
