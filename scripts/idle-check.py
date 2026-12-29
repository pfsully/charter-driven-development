#!/usr/bin/env python3
"""Find lanes of work that have quietly stopped.

Reads a list of lanes (templates/lanes.json) and the newest change in the files each one writes to. It never starts, stops or changes
a lane; the only file it writes is the history, when asked. The protocol it serves: docs/Keeping-Work-Moving.md.

  python3 scripts/idle-check.py lanes.json --history idle-history.jsonl               # every 30 minutes, from a scheduler
  python3 scripts/idle-check.py lanes.json --history idle-history.jsonl --report 12   # idle time over the last 12 hours

Watched paths are relative to the lanes file. Exit code: 0 nothing is idle (or a report was printed), 1 a lane needs attention,
2 the check could not run.
"""
import argparse
import json
import os
import pathlib
import sys
import time


def newest_change(path):
    """The latest modification time of a file, or of anything inside a folder. None if it doesn't exist."""
    try:
        newest = path.stat().st_mtime
    except OSError:
        return None
    for folder, _, files in os.walk(path):
        for name in [folder, *(os.path.join(folder, f) for f in files)]:
            try:
                newest = max(newest, os.lstat(name).st_mtime)
            except OSError:
                pass  # deleted while we looked
    return newest


def read_lanes(path):
    lanes = json.loads(path.read_text(encoding="utf-8"))["lanes"]
    if not lanes:
        raise ValueError("no lanes are listed")
    for lane in lanes:
        if lane["state"] not in ("working", "waiting"):
            raise ValueError(f"lane {lane['name']}: state must be working or waiting")
        if not isinstance(lane.get("watch", []), list):
            raise ValueError(f"lane {lane['name']}: watch must be a list of paths")
    return lanes


def check(lanes, root, limit, now):
    """One result per lane: name, status (ok, idle, waiting), idle minutes, last change, and a line to print."""
    results = []
    for lane in lanes:
        changes = [c for c in (newest_change(root / p) for p in lane.get("watch", [])) if c is not None]
        last = min(max(changes), now) if changes else None
        minutes = None if last is None else (now - last) / 60
        if lane["state"] == "waiting":
            reason = str(lane.get("waiting_on") or "").strip()
            status, note = ("waiting", f"waiting on {reason}") if reason else ("idle", "marked waiting, with no reason given")
        elif last is None:
            status, note = "idle", "nothing to watch: none of its paths exist"
        elif minutes >= limit:
            status, note = "idle", f"no change for {minutes:.0f} min"
        else:
            status, note = "ok", f"changed {minutes:.0f} min ago"
        results.append({"lane": lane["name"], "status": status, "minutes": minutes, "last": last, "note": note})
    return results


def report(history, hours, every, now):
    """Idle time per lane, and the stretches when nothing was checking."""
    start = now - hours * 3600
    runs = [r for r in map(json.loads, filter(str.strip, history.read_text(encoding="utf-8").splitlines())) if r["time"] >= start]
    stretches, unmeasured = {}, {}
    for run in runs:
        for lane in run["lanes"]:
            if lane["status"] != "idle":
                continue
            if lane["last"] is None:
                unmeasured[lane["lane"]] = unmeasured.get(lane["lane"], 0) + 1
            else:  # checks that saw the same last change saw the same stretch; the latest check saw the most of it
                key = (lane["lane"], lane["last"])
                stretches[key] = max(stretches.get(key, 0), (run["time"] - max(lane["last"], start)) / 60)
    print(f"Last {hours:g} hours: {len(runs)} checks.")
    names = sorted({name for name, _ in stretches} | set(unmeasured))
    for name in names:
        minutes = [m for (lane, _), m in stretches.items() if lane == name]
        line = f"- {name}: idle at least {sum(minutes):.0f} min in {len(minutes)} stretch(es)" if minutes else f"- {name}:"
        if name in unmeasured:
            line += f" {unmeasured[name]} check(s) could not measure it"
        print(line)
    if runs and not names:
        print("- No idle lanes seen.")
    times = [start, *(r["time"] for r in runs), now]
    for before, after in zip(times, times[1:]):
        if after - before > 2 * every * 60:
            print(f"- NOT CHECKED for {(after - before) / 60:.0f} min from {time.strftime('%Y-%m-%d %H:%M', time.localtime(before))}")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("lanes", help="the lanes file, from templates/lanes.json")
    parser.add_argument("--minutes", type=float, default=30, help="how long without a change counts as idle")
    parser.add_argument("--history", help="append each check to this file; --report reads it")
    parser.add_argument("--report", type=float, metavar="HOURS", help="print the idle time over the last HOURS instead of checking")
    parser.add_argument("--every", type=float, default=30, help="minutes between scheduled checks, to spot missed ones")
    parser.add_argument("--now", type=float, default=None, help=argparse.SUPPRESS)
    args = parser.parse_args()
    now = time.time() if args.now is None else args.now
    try:
        if args.report is not None:
            if not args.history:
                raise ValueError("--report needs --history")
            report(pathlib.Path(args.history), args.report, args.every, now)
            return 0
        path = pathlib.Path(args.lanes)
        results = check(read_lanes(path), path.parent, args.minutes, now)
        if args.history:
            with open(args.history, "a", encoding="utf-8") as history:
                history.write(json.dumps({"time": now, "lanes": results}) + "\n")
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"idle-check could not run: {error!r}", file=sys.stderr)
        return 2
    for r in results:
        print(f"{r['status'].upper():8}{r['lane']}: {r['note']}")
    return 1 if any(r["status"] == "idle" for r in results) else 0


if __name__ == "__main__":
    sys.exit(main())
