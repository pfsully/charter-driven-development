# /build-capability

**STATUS: stub — implement in the next build session. See README.md Part 2, "The one-capability-at-a-time discipline," and Part 3.2/3.3.**

## Intended behavior
Build exactly one screen, endpoint, or flow per invocation, matched exactly against its wireframe (web/mobile) or its spec (backend-only capability). Never chain multiple capabilities in one pass. End every invocation by prompting `/dod-check` before moving to the next capability — don't let momentum skip the checkpoint.

## To implement
Platform-specific variants may be worth splitting out (a web version matching Part 3.2's backend+frontend pairing, a mobile version matching Part 3.3's SwiftUI screen/flow pairing) rather than one command trying to cover both.
