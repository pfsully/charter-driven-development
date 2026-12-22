# Testing Personas

**TEMPLATE: fill one block per persona. Keep it short; the tests are the point.**

A green suite can still fail in a real user's hands. Usually that's because the tests exercise what the code
*can* do, one screen at a time, under default settings, rather than what a real person *does*, end to end,
on their real setup. A testing persona fixes that. It names a kind of user, their real setup, and the way they
actually work, and turns each of those into a scripted, automated test suite.

Testing personas sit beside the UX personas in `ux-standards.md`. UX personas shape the design; testing
personas prove the build survives contact with those people.

## Rules

1. **One suite per persona.** Name each test with a persona prefix and number (`G1`, `G2`, `H1`, …), so a
   failure says whose workflow broke.
2. **Mark one persona as the launch gate.** It's the persona early users will make or break the product on,
   which isn't always the one the founder most wants to be. Its suite must pass on real target hardware before
   any release. The other suites gate only the features they cover.
3. **Use the persona's real setup, not defaults:** their device, inputs, accessibility settings (larger and
   bold text), orientation, and connected hardware.
4. **Drive the real controls.** Tap the actual button, press the actual switch, then check the result by
   quitting and reopening. Calling the model directly doesn't count.
5. **Check across screens.** Wherever two screens show the same fact, a test asserts they agree.
6. **Measure what the user would notice:** timing, level, glitches, layout overlap and clipping. "The call
   returned" isn't enough.
7. **Every field bug becomes a persona test** that recreates the exact steps and fails without the fix.
8. **A feature the persona needs that doesn't exist yet is listed as a gap,** not tested, until it's approved.
9. **No real brands, people or private data** in personas or fixtures (see `test-data-strategy.md`).

## Persona block

```markdown
## <Prefix>. <Persona name> (<one-line description>)

<Who they are and how they work, in two sentences.> Launch gate: yes | no.

- **Setup:** <device, settings, inputs, hardware>
- **Workflow:** <what they do, in the order they do it>
- **Supported today:** <capabilities that cover it>
- **Gaps:** <what they need that doesn't exist; each goes to the owner as a proposal>

| # | Test | Passes when |
| --- | --- | --- |
| <P>1 | <the real steps> | <a measurable limit> |
```

## Comparison

| Persona | How they work | Main controls | Launch gate | Test order |
| --- | --- | --- | --- | --- |
| | | | | |
