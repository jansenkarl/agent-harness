#!/usr/bin/env python3
"""Check the project's memory documents: a short roadmap and current-state file,
and a numbered build-log series that records every change.

- Build logs are `docs/*BUILD_LOG_<ROMAN>.md` (I, II, III, ...). The highest numeral
  is the active log. Each log is capped (default 1500 lines); roll over to the next
  numeral before adding more entries.
- `docs/ROADMAP.md` and `.context.md` stay short (warn over target, fail over cap).
- The rule and roadmap files name the active log, so a rollover updates them.
- With `--require-log-change BASE`, fail unless the change since BASE edits the
  active log (CI passes the pull request's base; every change is logged).

Exits 1 on failures; warnings never fail. Standard library only.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

LOG_NAME = re.compile(r"^(?:\w+_)?BUILD_LOG_([IVXLCDM]+)\.md$")
ROMAN = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", default=".", help="Repository root.")
    parser.add_argument("--log-cap", type=int, default=1500)
    parser.add_argument("--roadmap-target", type=int, default=150)
    parser.add_argument("--roadmap-cap", type=int, default=200)
    parser.add_argument("--context-target", type=int, default=200)
    parser.add_argument("--context-cap", type=int, default=250)
    parser.add_argument("--pointer", action="append", dest="pointers",
                        help="File that must name the active log (repeatable). "
                             "Defaults to .clinerules and docs/ROADMAP.md, where present.")
    parser.add_argument("--require-log-change", metavar="BASE",
                        help="Fail unless the active log changed since this Git ref.")
    return parser.parse_args()


def roman_value(numeral: str) -> int:
    values = [ROMAN[c] for c in numeral]
    return sum(-v if i + 1 < len(values) and v < values[i + 1] else v
               for i, v in enumerate(values))


def build_logs(docs: Path) -> list[Path]:
    """Build logs ordered by numeral; the last is the active log."""
    found = [(roman_value(m.group(1)), p) for p in docs.glob("*.md")
             if (m := LOG_NAME.match(p.name))]
    return [p for _, p in sorted(found)]


def count_lines(path: Path) -> int:
    with path.open("rb") as handle:
        return sum(1 for _ in handle)


def changed_files(root: Path, base: str) -> set[str] | None:
    result = subprocess.run(["git", "diff", "--name-only", f"{base}...HEAD"], cwd=root,
                            capture_output=True, text=True, check=False)
    if result.returncode != 0:
        return None
    return {line.strip() for line in result.stdout.splitlines() if line.strip()}


def check(args: argparse.Namespace, root: Path) -> tuple[list[str], list[str]]:
    failures, warnings = [], []
    logs = build_logs(root / "docs")
    if not logs:
        return ["no build log: add docs/BUILD_LOG_I.md"], warnings
    active = logs[-1]
    for log in logs:
        if (lines := count_lines(log)) > args.log_cap:
            failures.append(f"{log.relative_to(root)}: {lines} lines (cap {args.log_cap}); "
                            "start the next numeral")
    for name, target, cap in (("docs/ROADMAP.md", args.roadmap_target, args.roadmap_cap),
                              (".context.md", args.context_target, args.context_cap)):
        if not (path := root / name).is_file():
            continue
        lines = count_lines(path)
        if lines > cap:
            failures.append(f"{name}: {lines} lines (cap {cap}); move history to the build log")
        elif lines > target:
            warnings.append(f"{name}: {lines} lines (target {target})")
    pointers = args.pointers or [p for p in (".clinerules", "docs/ROADMAP.md")
                                 if (root / p).is_file()]
    for name in pointers:
        path = root / name
        if not path.is_file() or active.name not in path.read_text(encoding="utf-8"):
            failures.append(f"{name} does not name the active log {active.name}")
    if args.require_log_change:
        changed = changed_files(root, args.require_log_change)
        relative = active.relative_to(root).as_posix()
        if changed is None:
            failures.append(f"cannot compare with {args.require_log_change}")
        elif relative not in changed:
            failures.append(f"{relative} has no entry for this change")
    return failures, warnings


def main() -> int:
    args = parse_args()
    root = Path(args.root).resolve()
    failures, warnings = check(args, root)
    for warning in warnings:
        print(f"WARN  {warning}")
    for failure in failures:
        print(f"FAIL  {failure}")
    logs = build_logs(root / "docs")
    if logs:
        print(f"Active build log: {logs[-1].relative_to(root).as_posix()} "
              f"({count_lines(logs[-1])}/{args.log_cap} lines)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
