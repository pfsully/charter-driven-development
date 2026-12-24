#!/usr/bin/env python3
"""Find approved work that nobody scheduled.

Reads the status line of every spec, wireframe and ADR, and looks for each approved one in the live plan, the backlog, or the
done records. It reads files and prints a list; it never changes anything. The protocol it serves: docs/Backlog-Review.md.

  python3 scripts/backlog-check.py --plan PROJECT_PLAN.md --backlog QA_BACKLOG.md \\
      --done specs/01-Business-Capabilities/business-capabilities.md --specs specs/03-User-Experience/wireframes specs/07-Feature-Specs

Exit code: 0 every approval is in the plan or claimed done, 1 something approved is not, 2 the check could not run.
"""
import argparse
import datetime
import pathlib
import re
import sys

ID = re.compile(r"(?<![\w-])([A-Z]{1,6}(?:-[A-Z]{1,3})?[- ]?)(\d+)([a-z]?)(?:\s?[–-]\s?(?:\1)?(\d+)\b)?(?![\w])")
STATUS = re.compile(r"^\W*(?:status\b|(?:approved|accepted|proposed|draft|built|superseded|withdrawn)\b)", re.I)
# The first of these words on the status line is the state: "Approved ... Was a draft" is approved.
STATE = re.compile(r"\b(not (?:yet )?(?:approved|accepted)|approved|accepted|proposed|draft|waiting|built|done|superseded|withdrawn|rejected)\b", re.I)
STATES = {"approved": "approved", "accepted": "approved", "proposed": "waiting", "draft": "waiting", "waiting": "waiting",
          "built": "built", "done": "built", "superseded": "closed", "withdrawn": "closed", "rejected": "closed"}
DATE = re.compile(r"\b(20\d\d-\d\d-\d\d)\b")
CLOSED_ROW = re.compile(r"\b(done|built|fixed|closed|won't do|signed)\b", re.I)
NEGATED = re.compile(r"\b(?:not|never|isn't|aren't|wasn't)\s+(?:yet\s+)?(?:been\s+)?(?:done|built|fixed|closed|signed)\b", re.I)
PARTLY = re.compile(r"^\W*(?:partly|partially|partial|engine only|in part)\b", re.I)
LIVE = re.compile(r"<!--\s*live\s*-->(.*?)<!--\s*/live\s*-->", re.I | re.S)


def ids(text):
    """Every ID in the text, ranges expanded: "W7–W9" is W7, W8 and W9."""
    found = []
    text = re.sub(r"\b([A-Z]{2,6})s(?=[ -]?\d)", r"\1", text)  # "ADRs 0050–0052" is ADR 0050–0052
    for prefix, first, suffix, last in ID.findall(text):
        prefix = prefix.replace(" ", "-")
        numbers = [first]
        if last and int(first) < int(last) <= int(first) + 50:
            numbers = [str(n).zfill(len(first)) for n in range(int(first), int(last) + 1)]
        for n in numbers:
            name = prefix + n + (suffix if len(numbers) == 1 else "")
            if name not in found:
                found.append(name)
    return found


def read_spec(path):
    """(title, the spec's own IDs, state, date). A spec's own IDs are in its first heading, or its ADR number."""
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    title = next((l.lstrip("# ").strip() for l in lines if l.startswith("#")), path.stem)
    own = ids(title)
    adr = re.match(r"(?:ADR-)?(\d{4})-", path.name)
    if adr and "adr" in str(path).lower() and "ADR-" + adr.group(1) not in own:
        own.append("ADR-" + adr.group(1))
    for line in lines[:20]:
        if STATUS.match(line):
            word = STATE.search(line)
            if word:
                date = DATE.search(line)
                state = STATES.get(word.group(1).lower(), "waiting")
                return title, own, state, date and date.group(1)
    return title, own, "unknown", None


def live_plan(text):
    """Only the live part of the plan counts: a mention in last week's superseded table schedules nothing."""
    parts = LIVE.findall(text)
    return ("\n".join(parts), True) if parts else (text, False)


def table_rows(names):
    """(row text, is it closed, is it partly done) for every table row, by its last cell. "Not built yet" and "Partly built" are open."""
    rows = []
    for name in names:
        for line in pathlib.Path(name).read_text(encoding="utf-8").splitlines():
            if line.startswith("|") and not re.fullmatch(r"[|\s:-]+", line):
                last = line.strip().strip("|").split("|")[-1]
                partly = bool(PARTLY.search(last))
                rows.append((line, not partly and bool(CLOSED_ROW.search(NEGATED.sub("", last))), partly))
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--specs", nargs="+", required=True, help="files or folders of specs, wireframes and ADRs (.md)")
    parser.add_argument("--plan", required=True, help="the project plan")
    parser.add_argument("--backlog", nargs="*", default=[], help="backlog tables, one row per item, its state in the last cell")
    parser.add_argument("--done", nargs="*", default=[], help="capability inventory, gap logs: a closed row there is a claim of done")
    parser.add_argument("--ids", nargs="*", default=[], help="the ID series that count, e.g. W ADR QA (default: anything like AB-12)")
    parser.add_argument("--stale-days", type=int, default=7, help="list items waiting on an answer longer than this")
    parser.add_argument("--today", default=datetime.date.today().isoformat())
    args = parser.parse_args()
    try:
        plan, marked = live_plan(pathlib.Path(args.plan).read_text(encoding="utf-8"))
        backlog, records = table_rows(args.backlog), table_rows(args.done)
        files = []
        for spec in map(pathlib.Path, args.specs):
            if not spec.exists():
                raise FileNotFoundError(f"no such spec path: {spec}")
            files += sorted(spec.rglob("*.md")) if spec.is_dir() else [spec]
        today = datetime.date.fromisoformat(args.today)
    except (OSError, ValueError) as error:
        print(f"backlog-check could not run: {error}", file=sys.stderr)
        return 2

    series = {i.upper().rstrip("-") for i in args.ids}

    def wanted(found):
        return [i for i in found if not series or re.match(r"[A-Z-]*[A-Z]", i).group(0) in series]

    planned = set(wanted(ids(plan)))
    # A row vouches for every ID it names, because a screen is often closed under its capability's row. But an item's own row has the
    # last word: while that is open, a closed row that mentions the item in passing closes nothing.
    own_open = {i for text, closed, _ in backlog + records if not closed for i in wanted(ids(text.strip("|").split("|")[0]))}
    done = {i for text, closed, _ in backlog + records if closed for i in wanted(ids(text))}
    queued = {i for text, closed, _ in backlog if not closed for i in wanted(ids(text))}

    partly_built = [" | ".join(c.strip() for c in text.strip("|").split("|")[:2])[:160] for text, _, partly in records if partly
                    and not set(ids(text.strip("|").split("|")[0])) & set(ids(plan))]

    unplaced, row_only, claimed, waiting, unknown, placed = [], [], [], [], [], 0
    for path in files:
        title, own, state, date = read_spec(path)
        own = wanted(own)
        item = f"{date or 'undated'} | {', '.join(own) or 'no ID'} | {title} | {path}"
        if state == "approved":
            # The first ID's series is the spec's own; the others in its title (the request, the capability) can vouch for it.
            first = own[0].rstrip("0123456789abcdefghijklmnopqrstuvwxyz") if own else ""
            mine = [i for i in own if i.startswith(first)]
            others = [i for i in own if i not in mine]
            verdict = {}
            for i in mine:
                known = {i, *others}
                verdict[i] = ("placed" if known & planned else "row" if known & own_open else "done" if known & done
                              else "row" if known & queued else "none")
            homeless = [i for i in mine if verdict[i] == "none"]
            if homeless or not own:
                unplaced.append(item + (f" (no place: {', '.join(homeless)})" if homeless and len(homeless) < len(mine) else ""))
            elif "row" in verdict.values():
                row_only.append(item)
            elif "done" in verdict.values():
                claimed.append(item)
            else:
                placed += 1
        elif state == "built":
            claimed.append(item)
        elif state == "waiting":
            age = (today - datetime.date.fromisoformat(date)).days if date else None
            if age is None or age > args.stale_days:
                waiting.append(item)
        elif state == "unknown":
            unknown.append(str(path))

    def section(name, items):
        print(f"\n{name}: {len(items)}")
        for i in sorted(items):
            print(f"- {i}")

    print(f"Read {len(files)} specs against {args.plan}.")
    if not marked:
        print("WARNING: the plan has no <!-- live --> ... <!-- /live --> markers, so a mention in an old, superseded table counts as a "
              "place. Items may be missed.")
    section("APPROVED, NO PLACE anywhere", unplaced)
    section("ONLY AN OPEN ROW, not in the plan: is the step that row names still coming?", row_only)
    section("PARTLY BUILT, the rest not in the plan", partly_built)
    section("CLAIMED DONE, to check against the code", claimed)
    section(f"WAITING ON AN ANSWER for more than {args.stale_days} days", waiting)
    section("NO READABLE STATUS LINE", unknown)
    print(f"\nIn the live plan: {placed}")
    return 1 if unplaced or row_only or partly_built else 0


if __name__ == "__main__":
    sys.exit(main())
