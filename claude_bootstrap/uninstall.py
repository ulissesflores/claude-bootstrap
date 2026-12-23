#!/usr/bin/env python3
"""Reverse a claude-bootstrap emit using the manifest written at install time.

Reads target/.claude/.bootstrap-manifest.json. Removes files whose current
sha256 still matches what we emitted; user-modified files are kept and reported.
Takes back the .gitignore block install wrote, then removes the manifest itself and any
directories we emptied. Safe by construction: nothing whose content diverged
from the manifest is ever deleted.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

from .install import MANIFEST_REL, inside_without_links


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def plan_files(target: Path, manifest: dict) -> list[tuple[str, str]]:
    """For each manifest file return (rel, action): remove | modified-kept | missing."""
    results: list[tuple[str, str]] = []
    for entry in manifest.get("files") or []:
        rel = entry["path"]
        p = target / rel
        if not inside_without_links(target, rel):
            results.append((rel, "modified-kept"))
        elif not p.exists():
            results.append((rel, "missing"))
        elif _sha256(p) == entry.get("sha256"):
            results.append((rel, "remove"))
        else:
            results.append((rel, "modified-kept"))
    return results


def revert_gitignore(target: Path, manifest: dict, *, check: bool) -> str:
    """Take back the text install wrote in .gitignore, and nothing else.

    Each recorded block is removed only while it is intact, byte for byte; the lines around it
    are the user's. A block somebody edited stays, as an edited file does. The file is deleted
    only when install created it and nothing else is left in it.
    """
    gi = target / ".gitignore"
    if not gi.exists():
        return "absent"
    if not inside_without_links(target, ".gitignore"):
        return "modified-kept"
    if "gitignore_blocks" not in manifest:
        return "kept (this manifest does not say which lines install wrote)"
    # Work in BYTES so we never translate the user's line endings (CRLF) — fire-test Bug 6c.
    data = rest = gi.read_bytes()
    blocks = [block.encode() for block in manifest["gitignore_blocks"]]
    for block in blocks:
        before, found, after = rest.partition(block)
        whole_lines = block.startswith(b"\n") or not before or before.endswith(b"\n")
        if not found or not whole_lines or data.count(block) > blocks.count(block):
            continue  # edited, or one copy too many to tell which is ours
        if before and after and not before.endswith(b"\n"):
            before += b"\n"  # the block opened with this newline: keep two user lines apart
        rest = before + after
    if rest == data:
        return "modified-kept" if blocks else "unchanged"
    removed = data.count(b"\n") - rest.count(b"\n")
    whole = manifest.get("gitignore_created", False) and not rest
    if not check:
        if whole:
            gi.unlink()
        else:
            gi.write_bytes(rest)
    verb = (
        ("would-remove-file" if check else "removed") if whole else ("would-revert" if check else "reverted")
    )
    return f"{verb} ({removed} lines)"


def _prune_empty_dirs(target: Path, rels: list[str]) -> list[str]:
    """rmdir directories we emptied (deepest first); never the target root."""
    dirs: set[Path] = set()
    for rel in rels:
        parent = (target / rel).parent
        while parent != target and target in parent.parents:
            dirs.add(parent)
            parent = parent.parent
    dirs.add(target / ".claude")
    removed: list[str] = []
    for d in sorted(dirs, key=lambda p: len(p.parts), reverse=True):
        try:
            d.rmdir()
            removed.append(str(d.relative_to(target)))
        except OSError:
            pass  # not empty (user content) or already gone — leave it
    return removed


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="Reverse a claude-bootstrap emit using its install manifest.",
    )
    p.add_argument("--target", default=".", help="target project directory (default: cwd)")
    p.add_argument("--check", action="store_true", help="dry-run: report removals without deleting")
    p.add_argument("--quiet", action="store_true", help="suppress JSON output, only errors")
    return p.parse_args()


def main() -> int:
    args = parse_args()
    target = Path(args.target).resolve()
    manifest_path = target / MANIFEST_REL
    if not manifest_path.exists():
        sys.stderr.write(f"ERROR: no install manifest at {manifest_path}; nothing to uninstall\n")
        return 1
    try:
        manifest = json.loads(manifest_path.read_text())
    except json.JSONDecodeError as e:
        sys.stderr.write(f"ERROR: invalid manifest JSON in {manifest_path}: {e}\n")
        return 1

    file_plan = plan_files(target, manifest)
    gi_status = revert_gitignore(target, manifest, check=args.check)

    removed_dirs: list[str] = []
    if not args.check:
        for rel, action in file_plan:
            if action == "remove":
                (target / rel).unlink()
        manifest_path.unlink()
        removed_rels = [rel for rel, action in file_plan if action == "remove"] + [MANIFEST_REL]
        removed_dirs = _prune_empty_dirs(target, removed_rels)

    def present(action: str) -> str:
        return "would-remove" if (args.check and action == "remove") else action

    summary = {
        "target": str(target),
        "check_mode": args.check,
        "files": [{"path": rel, "action": present(action)} for rel, action in file_plan],
        "manifest": "would-remove" if args.check else "removed",
        "gitignore": gi_status,
        "removed_dirs": removed_dirs,
    }
    if not args.quiet:
        print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
