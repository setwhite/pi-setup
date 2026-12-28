---
description: Check a deliverable from the user's perspective.
argument-hint: "[requirements path] [deliverable path]"
---

Audit: ${@:-the current deliverable}

Work out what to expect from the original request before reading the tests.
Then use the deliverable as a real user would, in an isolated environment. Don't fix anything.

Tell me:

1. Can the user do what they set out to do?
2. Is each requirement met, unmet, or unverified? Show the evidence.
3. What would still be wrong if every check passed?

If you helped build it, label this a self-test.
