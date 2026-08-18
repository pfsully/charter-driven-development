# /dod-check

**STATUS: stub — implement in the next build session. See README.md Part 1 and Part 4, item 6.**

## Intended behavior
Walk `specs/06-Definition-of-Done/definition-of-done.md` line by line for the capability just built. For each of the six (or seven, if a model is in scope) signature checkboxes:
- Require a concrete piece of evidence, not an assertion — a passing test, a diff, a screenshot, a specific line in a standards file the change conforms to.
- Refuse to check a box on "looks right" or "should be fine."
- If a box can't be checked, stop and name what's missing in the relevant squad's gap log — don't silently mark it done anyway.

## To implement
Consider having this command actually append to the gap log automatically when a box fails, so the record updates as part of running the check rather than as a separate manual step someone might skip.
