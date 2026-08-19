#!/usr/bin/env bash
#
# cross-model-verify.sh — optional cross-model reinforcement for /dod-check.
#
# What this is: a second, independent opinion on a diff from a model
# trained by a different vendor than whatever's building the code. It's
# an *addition* to the QA/Verification signature's independent pass, not
# a replacement for it — see README.md Part 1 and
# docs/Cross-Model-Verification.md for the full argument.
#
# This script is deliberately dumb: it reads two files, sends one request,
# prints a verdict, and exits. It does not modify anything in the repo,
# does not retry silently, and does not hang — every failure mode below
# exits non-zero with a clear message on stderr, on the theory that a
# visible skip is always better than an invisible hang or a false pass.
#
# Usage:
#   scripts/cross-model-verify.sh <diff-file> <dod-checklist-file> [capability-name]
#
# Requires:
#   - OPENAI_API_KEY set in the environment (never printed, never logged)
#   - curl, jq
#
# Optional environment overrides:
#   CDD_VERIFY_MODEL     Model to call. Default: gpt-5
#   CDD_VERIFY_TIMEOUT    Max seconds to wait before giving up. Default: 300
#
# Exit codes:
#   0  verdict returned (PASS or FAIL — check output, this is not "script succeeded")
#   1  usage error (missing args, missing files)
#   2  environment not ready (missing OPENAI_API_KEY, missing curl/jq)
#   3  the API call itself failed, timed out, or returned something unparseable
#
# A non-zero exit here is a signal to skip cross-model verification for
# this run, note that plainly in the Definition of Done, and move on —
# never a reason to fail the rest of the Definition-of-Done check.

set -euo pipefail

usage() {
  echo "Usage: $0 <diff-file> <dod-checklist-file> [capability-name]" >&2
  exit 1
}

[ "$#" -ge 2 ] || usage

DIFF_FILE="$1"
DOD_FILE="$2"
CAPABILITY_NAME="${3:-unnamed capability}"

MODEL="${CDD_VERIFY_MODEL:-gpt-5}"
TIMEOUT="${CDD_VERIFY_TIMEOUT:-300}"

[ -f "$DIFF_FILE" ] || { echo "cross-model-verify: diff file not found: $DIFF_FILE" >&2; exit 1; }
[ -f "$DOD_FILE" ]  || { echo "cross-model-verify: DoD checklist file not found: $DOD_FILE" >&2; exit 1; }

if [ -z "${OPENAI_API_KEY:-}" ]; then
  echo "cross-model-verify: OPENAI_API_KEY not set — skipping cross-model verification (this is expected and fine if you haven't opted into it)." >&2
  exit 2
fi

for bin in curl jq; do
  if ! command -v "$bin" >/dev/null 2>&1; then
    echo "cross-model-verify: required tool '$bin' not found — skipping cross-model verification." >&2
    exit 2
  fi
done

SYSTEM_PROMPT='You are an independent verification pass for a software change, operating under the Charter-Driven Development framework. You did not write this code and you have no stake in it being accepted. Your only job: read the Definition-of-Done checklist and the diff, and report, item by item, whether the diff provides concrete evidence that item is satisfied.

Rules:
- Never rewrite, patch, or suggest specific code changes. You are a verifier, not a builder.
- Never mark an item satisfied on "looks reasonable" — require the diff to show the actual evidence (a check, a guard, a test, a specific handled case).
- If an item cannot be assessed from the diff alone (e.g. it depends on a manual test or a screenshot not included here), say so explicitly rather than guessing.
- Be skeptical by default. The point of this pass is to catch what a same-model self-review would miss, not to rubber-stamp it.

Output format, plain text, no markdown headers:
CAPABILITY: <name>
For each Definition-of-Done item in the checklist, on its own line:
  [PASS|FAIL|CANNOT-ASSESS] <item> — <one-sentence reason citing specific evidence or its absence>
Then a final line:
OVERALL: <PASS|FAIL|NEEDS-HUMAN-REVIEW>'

DIFF_CONTENT="$(cat "$DIFF_FILE")"
DOD_CONTENT="$(cat "$DOD_FILE")"

USER_PROMPT=$(jq -n \
  --arg capability "$CAPABILITY_NAME" \
  --arg dod "$DOD_CONTENT" \
  --arg diff "$DIFF_CONTENT" \
  '"Capability: " + $capability + "\n\n--- Definition of Done checklist ---\n" + $dod + "\n\n--- Diff under review ---\n" + $diff')

PAYLOAD=$(jq -n \
  --arg model "$MODEL" \
  --arg system "$SYSTEM_PROMPT" \
  --argjson user "$USER_PROMPT" \
  '{model: $model, messages: [{role: "system", content: $system}, {role: "user", content: $user}], temperature: 0}')

HTTP_STATUS=$(mktemp)
RESPONSE_BODY=$(mktemp)
trap 'rm -f "$HTTP_STATUS" "$RESPONSE_BODY"' EXIT

set +e
STATUS_CODE=$(curl --silent --show-error --max-time "$TIMEOUT" \
  --write-out "%{http_code}" \
  --output "$RESPONSE_BODY" \
  https://api.openai.com/v1/chat/completions \
  -H "Authorization: Bearer ${OPENAI_API_KEY}" \
  -H "Content-Type: application/json" \
  -d "$PAYLOAD")
CURL_EXIT=$?
set -e

if [ "$CURL_EXIT" -ne 0 ]; then
  echo "cross-model-verify: request failed or timed out after ${TIMEOUT}s (curl exit ${CURL_EXIT}) — skipping cross-model verification for this run." >&2
  exit 3
fi

if [ "$STATUS_CODE" != "200" ]; then
  echo "cross-model-verify: API returned HTTP ${STATUS_CODE} — skipping cross-model verification for this run. Response:" >&2
  jq -r '.error.message // .' "$RESPONSE_BODY" >&2 2>/dev/null || cat "$RESPONSE_BODY" >&2
  exit 3
fi

VERDICT=$(jq -r '.choices[0].message.content // empty' "$RESPONSE_BODY")

if [ -z "$VERDICT" ]; then
  echo "cross-model-verify: got a 200 response but couldn't parse a verdict out of it — skipping cross-model verification for this run." >&2
  exit 3
fi

echo "$VERDICT"
