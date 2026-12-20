# Runbook: a second machine for tests

1. **Accounts and access:** a dedicated user that stays logged in; remote login (SSH) on; key-based login from the build machine.
2. **Same toolchain:** match the build machine's compiler/IDE version; record both versions in the plan.
3. **Never sleep during runs:** keep the display awake only for the length of an unattended run, then restore normal sleep. Turn off
   the screen saver and screen lock on the test user, with the owner's yes.
4. **GUI-session work:** code signing and UI tests often need the logged-in GUI session; use a login agent rather than SSH for those.
5. **Preflight:** before each suite, check for open system dialogs, lock state and free disk; stop and ask instead of answering a dialog.
6. **One suite at a time:** nothing else compiles or tests while a timing gate runs.
7. **Report:** each run names the commit it tested, so a reviewer can sign from that run if nothing changed since.
