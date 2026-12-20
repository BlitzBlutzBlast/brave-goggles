#!/usr/bin/env python3
"""Check every goggles/*.goggle file against Brave's documented rules.

Limits from https://github.com/brave/goggles-quickstart/blob/main/getting-started.md:
file <= 2 MB, <= 100,000 instructions, each instruction <= 500 chars,
<= 2 '*' and <= 2 '^' per instruction. Also checks the required header and
that every option after '$' is one Brave documents.

Usage: python3 scripts/lint.py [files...]
"""
import glob
import os
import re
import sys

REQUIRED = ("name", "description", "public", "author")
SITE_RE = re.compile(r"^[a-z0-9]([a-z0-9-]*[a-z0-9])?(\.[a-z0-9]([a-z0-9-]*[a-z0-9])?)*$")
ACTION_RE = re.compile(r"^(boost|downrank)(=([1-9]|10))?$|^discard$")
TARGETS = {"inurl", "intitle", "indescription", "incontent"}


def check_options(opts):
    errs, actions = [], 0
    for o in opts.split(","):
        if ACTION_RE.match(o):
            actions += 1
        elif o.startswith("site="):
            if not SITE_RE.match(o[5:]):
                errs.append(f"bad site value '{o[5:]}'")
        elif o not in TARGETS:
            errs.append(f"unknown option '{o}'")
    if actions > 1:
        errs.append("more than one action")
    return errs


def lint(path):
    errs = []
    if os.path.getsize(path) > 2 * 1024 * 1024:
        errs.append("file larger than 2 MB")
    meta, count, seen = {}, 0, {}
    with open(path, encoding="utf-8") as f:
        for n, raw in enumerate(f, 1):
            line = raw.rstrip("\n")
            if not line.strip():
                continue
            if line.startswith("!"):
                m = re.match(r"^!\s*(\w+):\s*(.*)$", line)
                if m and m.group(1) in REQUIRED + ("homepage", "issues", "license", "avatar", "transferred_to"):
                    meta[m.group(1)] = m.group(2)
                continue
            count += 1
            where = f"{path}:{n}"
            if line != line.strip():
                errs.append(f"{where}: leading/trailing whitespace")
            if len(line) > 500:
                errs.append(f"{where}: longer than 500 chars")
            if line.count("*") > 2:
                errs.append(f"{where}: more than 2 '*'")
            if line.count("^") > 2:
                errs.append(f"{where}: more than 2 '^'")
            pattern, _, opts = line.partition("$")
            if "$" in line:
                errs += [f"{where}: {e}" for e in check_options(opts)]
            elif not pattern:
                errs.append(f"{where}: empty instruction")
            if line in seen:
                errs.append(f"{where}: duplicate of line {seen[line]}")
            seen[line] = n
    if count > 100_000:
        errs.append(f"{path}: {count} instructions (max 100,000)")
    for k in REQUIRED:
        if k not in meta:
            errs.append(f"{path}: missing '! {k}:' header")
    if meta.get("public") not in ("true", "false"):
        errs.append(f"{path}: '! public:' must be true or false")
    if "avatar" in meta and not re.fullmatch(r"#[0-9a-fA-F]{6}", meta["avatar"]):
        errs.append(f"{path}: avatar must be a #RRGGBB color")
    return count, errs


def main():
    files = sys.argv[1:] or sorted(glob.glob("goggles/*.goggle"))
    bad = 0
    for p in files:
        count, errs = lint(p)
        status = "ok" if not errs else f"{len(errs)} problem(s)"
        print(f"{os.path.basename(p):28} {count:>6} rules  {status}")
        for e in errs:
            print("   ", e)
        bad += bool(errs)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
