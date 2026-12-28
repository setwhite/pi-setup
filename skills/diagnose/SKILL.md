---
name: diagnose
description: Find the root cause of unexpected behavior. Use for bugs, regressions, intermittent failures, and problems that persist after a fix.
---

**What did you observe, and what are you only assuming?**

- Compare a failing case with the closest working one. Find where they first diverge.
- Consider several causes. Run the test that best tells them apart.
- Change one thing at a time and predict the result first.
- For intermittent failures, record timing, order, and environment. A successful retry proves nothing.
- If earlier fixes failed, question the assumption they shared.

Fix the cause, not the symptom. Confirm under the original conditions and keep the failing case as a regression test.
If the cause is still unknown, say what to measure next.
