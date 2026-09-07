# Cross-Model Verification (optional)

*Referenced from README.md Part 1, the QA/Verification standards skeleton (Part 4, item 4), and `.claude/commands/dod-check.md`. Not required to run this process — see "When to use this" below.*

## What this is

The QA/Verification signature's core discipline is a genuinely independent pass: whoever checks a change is not the same reasoning process that just built it, even when it's literally the same person or the same model wearing a different hat. Cross-model verification takes that one step further. Instead of a second pass from the same model that did the build — Claude reviewing Claude, from a fresh context — the verification pass runs on a model from a different vendor entirely, trained on different data, with different failure modes. Two independently-trained models converging on "this is correct" is stronger evidence than one model checking its own output twice, however genuinely separate that second look is.

This is a reinforcement of the independence guarantee this framework already makes, not a new signature and not a requirement. A build that never sets this up still gets the real benefit of the eight-function model. This exists for teams that want to go one step further, and have the tooling to do it cheaply.

## How it's wired

`scripts/cross-model-verify.sh` is a small, deliberately dumb bridge script. It takes a diff and the relevant `definition-of-done.md` checklist, sends both to a configured model (GPT-5 by default, via the OpenAI API) with a system prompt that instructs the model to act only as a skeptical, independent verifier — never to rewrite or patch code, never to mark an item satisfied without citing concrete evidence in the diff — and prints a structured verdict: pass/fail/cannot-assess per Definition-of-Done item, plus an overall verdict.

`.claude/commands/dod-check.md` calls this script as an optional step, after the standard per-signature evidence walk and the QA/Verification signature's own independent pass. If the script isn't present, `OPENAI_API_KEY` isn't set, or the call fails or times out, the command skips this step, says so plainly in the recorded output, and continues with the rest of the Definition of Done — a missing or failed cross-model check is never a reason to fail the whole check, and never a substitute for the evidence the rest of the checklist already requires.

This is why the script is built the way it is: hard timeout, no retries, no silent hang, exits non-zero with a clear stderr message on every failure path. A visible skip is always better than an agentic session waiting indefinitely on a stuck network call, or — worse — treating a failed call as a pass by default.

## Why Claude Code specifically needs a bridge, and other tools might not

Claude Code's subagents support a `model` field, but as of this writing it only accepts Anthropic model aliases and IDs (`sonnet`, `opus`, `haiku`, or a full ID like `claude-sonnet-5`) — there's no built-in way to point a subagent directly at a non-Anthropic model. That's why this pattern needs an external bridge (this script, called via the Bash tool) rather than a one-line `model:` change. Other tools may support cross-vendor model assignment natively — a working implementation of this same framework, built against GitHub Copilot's custom-agent configuration, assigns Claude Sonnet to the build task and GPT-5 to the DoD-check task directly, per file, with no bridge script required. If your tooling supports that natively, use its native mechanism instead of this script — the goal is the independent second model, not this specific implementation of getting one.

## Setting it up

1. Set `OPENAI_API_KEY` in your environment. Never commit it, never put it in a spec file, never log it.
2. Confirm `curl` and `jq` are available (`command -v curl jq`).
3. Optionally set `CDD_VERIFY_MODEL` (default `gpt-5`) or `CDD_VERIFY_TIMEOUT` (default `300` seconds) to override defaults.
4. Run `/dod-check` as normal. If the environment above is present, the command will offer the cross-model pass as part of its normal walk; if not, it skips that step and proceeds.

## When to use this

Worth setting up once a build's Definition of Done is being checked by regulators, auditors, or anyone outside the immediate team — the "did two independently-trained models agree" property is exactly the kind of evidence that lands well in the traceability chain `docs/Regulatory-Assessment.md` describes. Not worth the setup cost for early Lite-tier exploration, where the standard independent pass already does the job.
