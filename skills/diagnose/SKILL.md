---
name: diagnose
description: Debug unexpected behavior, intermittent failures, and bugs that persist after a fix.
---

State what you observed, what you expected, and why.
Compare a failing run with the closest passing run.
Trace both from the input to the first difference in data or state that explains the failure.

Choose a test that distinguishes between plausible causes.
When safe, vary one factor and check whether the failure appears or disappears as predicted.

For intermittent failures, capture timing, event order, and environment.
Check whether logging or debugging changes the behavior. A successful retry doesn't confirm a fix.

If earlier fixes failed, revisit their shared assumptions.
Distinguish the trigger from the root cause. State whether a fix removes the cause or only masks the symptom.
If the cause is still unclear, specify what to measure next and where.
