# Keeping Work Moving

"Never sit idle" is a wish, not a control. A build can follow every other protocol here and still lose a night: one test fails, every
line of work waits for it, a permission prompt appears that nobody is awake to answer, and the owner finds out in the morning. The
rules below put a limit or a check on each of those, so lost time is caught while it is happening.

None of them removes, shortens or loosens a test. They decide what the **rest** of the work does while a test is red.

A **lane** is one line of work with its own session, subagent or machine: a build lane, a test machine, a design lane.

## 1. One failure stops one thing

- A failed test holds **the delivery it guards** (the install, release or merge that needs it green) and nothing else. One exception: a UAT
  build may go out with a small known failure that the owner has accepted for that build ([Release Testing](Release-Testing.md) §2–3).
- **One lane chases it.** The finding is logged and classified by [QA Triage](QA-Triage-Protocol.md), and the lane that owns it is
  named. The other lanes carry on with the next approved work.
- Other lanes branch from the **last green commit**, never from the red one, so they don't inherit the failure.
- Two things do stop everyone: a finding that is losing data, and a broken shared contract that the other lanes are building on.
- If the machine must stay quiet for a timing gate, the other lanes take work that doesn't compile: specs, wireframes, reviews.

## 2. One hour to find the cause

The clock starts when the failure is first seen. At one hour without a **proven** cause (you can turn the failure on and off):

1. **Take the suspect out.** Build a delivery candidate from the last green commit plus the finished work, without the suspect change.
   With no clear suspect, add the finished changes back in halves until the failure returns.
2. **Start its full tests right away.** The same suites, the same limits. A candidate is delivered only when they pass. The
   UAT rules in [Release Testing](Release-Testing.md) §3 apply here too.
3. **Keep chasing on the side.** The suspect change stays on its own branch with its finding open, and joins a later delivery once it
   is fixed and has its regression test.
4. **Say what was left out,** by name, in the next report.

If the failure returns without the suspect, the suspect was wrong: put it back in line and halve again. If the test also fails on the
last green commit, look at the machine or the test's setup before the code. Rerunning until it passes proves nothing and isn't a cause.

One hour is a default. Set the project's own limit in its plan, shorter than its longest full test run if you can.

## 3. Merge small, merge often

- Finished work joins the **integration branch** within hours of passing its own tests, one to three changes at a time, and the merged
  result is tested before the next batch goes in. A failure then points at one change, not a day's worth.
- Record the last green commit after each batch. Rules 1 and 2 both start from it.
- The heaviest suites may still run once for a scheduled window. If one fails, the batch history says where to start halving.
- This is about the integration branch. Merging into the default branch still follows the project's Never list.

## 4. An idle alarm

[`scripts/idle-check.py`](../scripts/idle-check.py) reads a small list of lanes and the files each one writes to, and reports any lane
that says it is working but has written nothing for 30 minutes. It only reads: it never starts, stops or kills anything.

1. Copy [`templates/lanes.json`](../templates/lanes.json) and list each lane with the folders or logs that change while it works. Give
   a long, quiet test run a log that it writes to, or it will look idle.
2. Run it every 30 minutes from something that starts itself (cron, a login agent, a scheduled agent session), not from the session
   it is watching: `python3 scripts/idle-check.py lanes.json --history idle-history.jsonl`
   Keep the history file outside every watched folder, or the alarm's own writing will look like work.
3. **Exit 1 means act now.** Whoever the schedule wakes looks at why the lane stopped, then restarts it, gives it the next approved
   item, or marks it `waiting` with what it waits on. Look first: a gate that is still running is never stopped for being quiet.
4. A lane may be `waiting` only when no approved work is left that it could do. One unanswered question is not that.

The alarm can fail too: a sleeping machine runs no checks. The report in rule 6 lists gaps between checks for that reason.

## 5. No surprise steps for the owner

Before the owner leaves for the night, or for any long stretch:

- **Rehearse the run.** Go through the whole path once, up to the last step that can be undone, on the machine and account it will
  really use: sign-ins, signing keys, permission prompts, device connections, disk space. What prompts now would have prompted later.
- **Ask everything in one message,** while they are still there: each approval the run could need, and each step that needs their hands.
  Template: [`templates/AWAY_CHECKLIST.md`](../templates/AWAY_CHECKLIST.md).
- **Never widen access to avoid a question.** A narrow permission is proposed with what it allows, and the owner may say no. No
  password goes into a script, a file or a message.
- **If a prompt appears anyway,** that one step waits, the lane takes other approved work, and the step goes on the next checklist.
- Silence is not a yes. A Tier A decision ([Process Efficiencies](Process-Efficiencies.md) §1) waits for the owner, however late it is.

## 6. The morning report

Short, exceptions first: what was finished, what was delivered and where the owner can open it, what was left out and why, the idle
time, and anything that needs them. Take the idle time from the record, not from memory:

`python3 scripts/idle-check.py lanes.json --history idle-history.jsonl --report 12`

If the same cause of idle time shows up twice, change the process or the script that let it through. Adding another reminder to
"keep going" is what this protocol replaces.

## Lite tier

One person, one lane: keep rules 2, 3 and 5. The alarm earns its place once something runs while you are away.
