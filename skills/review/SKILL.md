---
name: review
description: Find bugs and regressions introduced by a change. Use to review a patch, commit, branch, or pull request.
---

**How could this change fail?** Report findings only. Don't edit code unless asked.

Default scope:

- Pull request: `git diff <base>...<head>`
- Local changes: staged, unstaged, and relevant untracked files

For each suspected bug:

- Trace it through a real call path, beyond the diff if needed.
- Try to disprove it. Look for checks that already prevent it.
- Confirm that the base revision doesn't have it.

Report one finding per root cause, highest impact first.
Give the location, trigger, impact, and suggested fix. List unconfirmed concerns separately.
If you find no bugs, say so.
