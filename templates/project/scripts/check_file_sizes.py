#!/usr/bin/env python3
"""Check source-file sizes against the project's rules (customize in .clinerules).

Exits 1 when a source file exceeds the hard maximum; reports files over the
target as warnings. Documentation, data and generated output are not scanned.
Standard library only; no dependencies.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

DEFAULT_EXTENSIONS = (".c", ".cc", ".cpp", ".cs", ".go", ".h", ".hpp", ".java", ".js",
                      ".jsx", ".kt", ".m", ".mjs", ".mm", ".py", ".rb", ".rs", ".sh",
                      ".swift", ".ts", ".tsx")
SKIPPED_DIRS = {".git", ".build", ".swiftpm", "build", "dist", "DerivedData", "node_modules",
                "coverage", "vendor", "xcuserdata", "__pycache__"}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".", help="Repository root to scan.")
    parser.add_argument("--target-max", type=int, default=300)
    parser.add_argument("--hard-max", type=int, default=450)
    parser.add_argument("--ext", action="append", dest="extensions",
                        help="Source extension to scan, such as .swift (repeatable). "
                             "Defaults to common source languages.")
    parser.add_argument("--skip", action="append", default=[],
                        help="Extra directory name to skip (repeatable).")
    return parser.parse_args()


def source_files(root: Path, extensions: set[str], skipped: set[str]):
    for path in sorted(root.rglob("*")):
        if any(part in skipped for part in path.relative_to(root).parts):
            continue
        if path.is_file() and path.suffix in extensions:
            yield path


def count_lines(path: Path) -> int:
    with path.open("rb") as handle:
        return sum(1 for _ in handle)


def main() -> int:
    args = parse_args()
    root = Path(args.root).resolve()
    extensions = set(args.extensions or DEFAULT_EXTENSIONS)
    over_hard, over_target, scanned = [], [], 0
    for path in source_files(root, extensions, SKIPPED_DIRS | set(args.skip)):
        scanned += 1
        lines = count_lines(path)
        relative = path.relative_to(root).as_posix()
        if lines > args.hard_max:
            over_hard.append((relative, lines))
        elif lines > args.target_max:
            over_target.append((relative, lines))

    for relative, lines in over_target:
        print(f"WARN  {relative}: {lines} lines (target {args.target_max})")
    for relative, lines in over_hard:
        print(f"FAIL  {relative}: {lines} lines (hard max {args.hard_max})")
    print(f"Scanned {scanned} source files: {len(over_hard)} over hard max, "
          f"{len(over_target)} over target.")
    return 1 if over_hard else 0


if __name__ == "__main__":
    sys.exit(main())
