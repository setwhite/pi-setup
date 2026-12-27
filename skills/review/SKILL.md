---
name: review
description: Find bugs and regressions introduced by a patch, commit, or pull request.
---

Don't edit code unless the user asks for changes.

Default scope:

- Pull request: `git diff <base>...<head>`
- Local changes: staged and unstaged diffs, plus relevant untracked files

Trace each suspected bug through a real call path. Check existing data and runtime conditions.
Verify that upstream or downstream checks don't already prevent the failure.
Compare against the base revision under the same conditions.

Report one finding per root cause, highest impact first.
Include the location, trigger, expected and actual behavior, impact, and suggested fix.
List unconfirmed concerns separately.
