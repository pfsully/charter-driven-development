# /dod-check

Walk `specs/06-Definition-of-Done/definition-of-done.md` line by line for the capability just built. Refuse to check anything off on an assertion — every item needs a concrete piece of evidence, or it stays open.

## What to do, in order

1. **Identify the capability.** Use the current branch name, the most recent commit(s), or ask directly if it's ambiguous. Don't guess generously — if it's not clear which capability is under review, stop and ask.

2. **Walk the checklist, one item at a time.** For each of the eight function items in `definition-of-done.md` (nine if `ai-model-standards.md` is in scope for this capability):
   - Require a concrete piece of evidence — a passing test, a specific diff, a screenshot or recording for a UI change, a cited line in the relevant standards file the change conforms to.
   - Refuse to check a box on "looks right," "should be fine," or any other unverified assertion — including your own.
   - If a box can't be checked, stop, record it as open, and add or update an entry in the owning squad's gap log (`specs/gap-logs/<squad>-gap-log.md`) describing exactly what's missing. Never silently mark it done anyway, and never leave it uncounted for either — an unchecked item with no gap-log entry is worse than an honestly open one.

3. **Run the QA/Verification signature's check as a genuinely independent pass.** This is not the same reasoning process that just built the capability rubber-stamping its own work from a fresh prompt. Re-read the capability spec (and its wireframe, if real screens are involved) from a clean context, and confirm the implementation matches it exactly — no undocumented behavior added, no scope quietly expanded beyond what was specified.

4. **Optional: offer cross-model verification.** Check whether `scripts/cross-model-verify.sh` exists and `OPENAI_API_KEY` is set in the environment (check for its presence, e.g. `[ -n "$OPENAI_API_KEY" ]` — never print or log the key itself). If both are true, offer to run it:

   ```
   scripts/cross-model-verify.sh <path-to-diff> specs/06-Definition-of-Done/definition-of-done.md "<capability name>"
   ```

   Treat this as a reinforcement of step 3, never a replacement for it — run it in addition to the independent pass above, not instead of it. See `docs/Cross-Model-Verification.md` for the full reasoning. If the script is missing, the environment isn't configured, or the call fails or times out, skip this step, note plainly in the recorded output that it was skipped and why, and continue with the rest of the Definition of Done — a missing cross-model pass is never a reason to fail the check, and a cross-model PASS is never a substitute for missing evidence elsewhere in the checklist.

5. **Record the result.** Append the outcome to `definition-of-done.md` (or wherever this build records DoD history) with a date, which items passed with what evidence, which items are still open with a pointer to their gap-log entry, and — if step 4 ran — the cross-model verdict alongside the rest, clearly labeled as an additional check rather than folded silently into "QA passed."

## Why this command matters

This is the command that turns "done" from a self-report into an evidence requirement. Every item it walks traces to a specific line in a specific standards file — never an assertion, and never certified by the same reasoning pass that built the thing being certified.
