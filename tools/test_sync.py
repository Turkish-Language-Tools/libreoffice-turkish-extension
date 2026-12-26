#!/usr/bin/env python3
"""Verify spellchecker and thesaurus stay strictly synced on data/tdk_sync.tsv."""

import argparse
import sys
from pathlib import Path

FLAG_FORBIDDEN = "60099"


def load_sync(path):
    rows = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            parts = s.split("\t")
            rows.append((parts[0], parts[1], parts[2]))
    return rows


def main():
    parser = argparse.ArgumentParser(description="Verify TDK sync across spellcheck and thesaurus")
    parser.add_argument("--sync", type=Path, default=Path("modules/turkish-spellcheck/data/tdk_sync.tsv"))
    parser.add_argument("--thes-sync", type=Path, default=None)
    parser.add_argument("--dic", type=Path, required=True)
    parser.add_argument("--dat", type=Path, required=True)
    args = parser.parse_args()

    if args.thes_sync and args.thes_sync.exists():
        if args.sync.read_bytes() != args.thes_sync.read_bytes():
            print(f"SYNC FAILURES:\n  - {args.thes_sync} differs from canonical {args.sync}")
            return 1

    rows = load_sync(args.sync)

    # Load spellchecker roots
    roots = {}
    with open(args.dic, encoding="utf-8") as f:
        next(f)
        for line in f:
            line = line.rstrip("\r\n")
            if "/" in line:
                w, fl = line.split("/", 1)
                roots[w] = set(fl.split(","))
            elif line:
                roots[line] = set()

    # Load thesaurus keys and synonyms
    thes_terms = set()
    dat_lines = args.dat.read_text(encoding="utf-8").splitlines()
    i = 1
    while i < len(dat_lines):
        key, ns_s = dat_lines[i].rsplit("|", 1)
        thes_terms.add(key)
        i += 1
        for _ in range(int(ns_s)):
            for s in dat_lines[i].split("|")[1:]:
                thes_terms.add(s)
            i += 1

    errors = []
    for old_f, new_f, cls in rows:
        # Check spellchecker
        if " " not in old_f:
            if old_f not in roots or FLAG_FORBIDDEN not in roots[old_f]:
                errors.append(f"SPELL: old form {old_f!r} not marked FORBIDDENWORD")
        if " " not in new_f and cls != "phrase":
            if new_f not in roots or FLAG_FORBIDDEN in roots[new_f]:
                errors.append(f"SPELL: new form {new_f!r} missing or forbidden")
        # Check thesaurus
        if old_f in thes_terms:
            errors.append(f"THES: old form {old_f!r} still present in thesaurus")

    if errors:
        print("SYNC FAILURES:")
        for e in errors:
            print(f"  - {e}")
        return 1

    print(f"PASS: {len(rows)}/{len(rows)} TDK sync rules verified across spellchecker and thesaurus.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
