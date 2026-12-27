---
description: Run an acceptance test from the user's perspective.
argument-hint: "[requirements path] [deliverable path]"
---

Scope: ${@:-the current deliverable}

Derive expected behavior from the original request before reading existing tests.
Run the user's workflow against the delivered version in an isolated environment.
Check outputs and side effects. Don't make fixes.

Report whether the user can complete the task. Separately, mark each explicit requirement as met, unmet, or unverified.
Include reproduction steps, evidence, and what's missing for any unverified result.

Apply the criteria as written. Flag any that would accept an unusable result or reject a valid one.

Label the report as a self-test if you helped build the deliverable or the developer's conclusions influenced your assessment.
