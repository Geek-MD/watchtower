#!/usr/bin/env python3
"""Validate release versions and print the matching CHANGELOG.md entry."""

import argparse
from pathlib import Path
import re
import sys


def release_notes(root, requested_version=None):
    version = (root / "VERSION").read_text().strip()
    if not re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", version):
        raise ValueError("VERSION must have the format vMAJOR.MINOR.PATCH")
    if requested_version is not None and requested_version != version:
        raise ValueError(f"Tag {requested_version!r} does not match VERSION {version!r}")

    source = (root / "internal/meta/meta.go").read_text()
    default_version = re.search(r'^\s*Version = "([^"]+)"', source, re.MULTILINE)
    if default_version is None or default_version.group(1) != version:
        raise ValueError("internal/meta/meta.go must match VERSION")

    changelog = (root / "CHANGELOG.md").read_text()
    heading = rf"^## \[{re.escape(version[1:])}\](?: - [^\n]+)?\s*$"
    matches = list(re.finditer(heading, changelog, re.MULTILINE))
    if len(matches) != 1:
        raise ValueError(f"CHANGELOG.md must contain exactly one ## [{version[1:]}] section")
    remaining = changelog[matches[0].end():]
    next_heading = re.search(r"^## ", remaining, re.MULTILINE)
    notes = remaining[:next_heading.start()] if next_heading else remaining
    if not notes.strip():
        raise ValueError(f"CHANGELOG.md has no release notes for {version}")
    return notes.strip() + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tag", nargs="?", help="Optional tag; must match VERSION")
    args = parser.parse_args()
    try:
        notes = release_notes(Path(__file__).resolve().parent.parent, args.tag)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Release metadata error: {error}\n")
    sys.stdout.write(notes)


if __name__ == "__main__":
    main()
