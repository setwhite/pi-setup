---
name: benchmark
description: Design, run, or evaluate benchmarks for quality, performance, and cost.
---

## Test plan

Use representative end-to-end workloads to choose between options.
To measure the effect of one change, hold other variables constant.

Define the baseline, minimum acceptable quality, and gain needed to justify switching.
Measure user-visible costs that the main metric misses.

## Validation

- Set sampling, scoring, and stopping rules in advance.
- Split the data by user, session, or other independent unit.
- Don't validate on cases used to select candidates, tune code, or adjust scoring.
- Match budgets. Use identical inputs where possible. Randomize or alternate the run order.
- Count failures, timeouts, retries, and resource costs. Repeated runs aren't independent samples.
- Document any errors in test cases or scoring. After a correction, rerun all candidates.

## Results

Describe the setup. Report the independent sample size, measurements, and variability.
Show the distribution of paired differences or, for unpaired data, each group's distribution.
For small samples, list the raw values.

Report the total gain, typical change, and fraction of cases that improved. Identify regressions.
If a few cases dominate, show results with and without them.

If variability could reverse the ranking, report the result as inconclusive.
Treat metrics and subgroups chosen after the test as exploratory.
Don't generalize beyond the sample without independent validation.
