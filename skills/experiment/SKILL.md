---
name: experiment
description: Compare options with controlled experiments. Use for benchmarks, A/B tests, ablations, and measuring quality, performance, or cost.
---

**What decision will this settle?** If no result would change it, don't run it.

Before running:

- Use real tasks and include a simple baseline.
- Set the scoring, the gain worth switching for, and the stopping rule.
- Hold out cases that you won't use for tuning.

While running:

- Change one factor at a time. Match inputs and budgets, and alternate the order.
- Count failures, retries, and cost. Repeating one case doesn't add samples.
- If a case or scoring rule is wrong, fix it and rerun every option.

When reading results:

- Read individual outputs before averages.
- Look at the distribution. Who gains, who loses, and do a few cases drive the total?
- If normal variation could flip the ranking, call it inconclusive.
- Patterns found afterward are hypotheses, not results.

Report the decision, the evidence, and how to reproduce it.
