#!/usr/bin/env python3
"""Turn the files a change touched into the tests to run for it.

Reads a test map (templates/test-map.json): the smoke check that every change gets, and rules that match changed paths to the runs
they need, including a critical area's complete set. It prints the plan, one run per line, and runs nothing itself. The policy it
serves: docs/Release-Testing.md §7 ("Write down which tests cover what").

  git diff --name-only --no-renames <base> <head> | python3 scripts/test-plan.py templates/test-map.json
  python3 scripts/test-plan.py templates/test-map.json --paths src/store/save.py docs/notes.md

A path that no rule matches is not ignored: it gets the map's "unmapped" runs (by default the full suites), because a change whose
reach isn't clear runs everything. --no-renames matters: without it, git lists only a moved file's new home, and the module it left is
never tested. Exit code: 0 a plan was printed, 2 no plan: the map is unusable, or no changed path arrived (a failed git command in a
pipe looks like that, and must not pass for a change that needs only the smoke check).
"""
import argparse
import fnmatch
import json
import sys


def expand(run, path):
    """Fill {dir} with the folder under the source root, or None when the file sits in no such folder."""
    if "{dir}" not in run:
        return run
    parts = path.split("/")
    return run.replace("{dir}", parts[1]) if len(parts) > 2 else None


def plan(test_map, paths):
    unmapped = test_map.get("unmapped") or ["full suites"]
    runs = list(test_map.get("always", []))
    for path in paths:
        matched = False
        for rule in test_map.get("rules", []):
            if any(fnmatch.fnmatchcase(path, pattern) for pattern in rule["paths"]):
                matched = True
                for run in rule["run"]:
                    filled = expand(run, path)
                    runs += [filled] if filled else unmapped
        if not matched:
            runs += unmapped
    seen, ordered = set(), []
    for run in runs:
        if run not in seen:
            seen.add(run)
            ordered.append(run)
    return ordered


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("map")
    parser.add_argument("--paths", nargs="*", help="changed paths; read from standard input if left out")
    args = parser.parse_args()
    try:
        with open(args.map) as f:
            test_map = json.load(f)
    except (OSError, ValueError) as error:
        print(f"could not read the test map: {error}", file=sys.stderr)
        return 2
    paths = args.paths if args.paths is not None else sys.stdin.read().splitlines()
    paths = [path.strip() for path in paths if path.strip()]
    if not paths:
        print("no changed paths arrived, so there is no plan; check the command that lists them", file=sys.stderr)
        return 2
    try:
        runs = plan(test_map, paths)
    except (AttributeError, KeyError, TypeError) as error:
        print(f"the test map is not in the expected shape: {error!r}", file=sys.stderr)
        return 2
    print("\n".join(runs))
    return 0


if __name__ == "__main__":
    sys.exit(main())
