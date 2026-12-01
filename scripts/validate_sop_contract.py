#!/usr/bin/env python3
"""Read-only SOP contract validation for wp-notion-team (issue #39).

The SOP is duplicated across surfaces (published mirror, skills, reference
docs, CHANGELOG); this script catches the drift classes that have actually
shipped: version-string skew, dangling rule-ID references, unknown data-source
IDs, wrong status casing, and retired-rule phrasing.

Static and offline by design — CI has no Notion credentials. The live
schema-drift check (mirror option sets vs. the real workspace) is a manual,
read-only runbook: see docs/notion-sop/sop-contract.md.

Run from the repo root:  python3 scripts/validate_sop_contract.py
Exit code 0 = contract holds; 1 = violations (listed on stdout).
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MIRROR = ROOT / "docs" / "notion-sop" / "published" / "wolfpack-notion-sop.md"
CHANGELOG = ROOT / "CHANGELOG.md"

# Canonical data-source IDs (live workspace is authoritative; update on schema change).
KNOWN_DATA_SOURCES = {
    "372c70e5-c7b4-8065-bb21-000bffa5b708": "Wolfpack Tasks",
    "373c70e5-c7b4-8037-b924-000b00c5bb19": "Wolfpack Projects",
    "372c70e5-c7b4-8073-a0fc-000be3239b90": "Wolfpack Products",
    "399c70e5-c7b4-8034-854f-000b2347b1b6": "Wolfpack Clients",
    "375c70e5-c7b4-80a4-adf4-000b7ef88033": "Wolfpack Content DB",
    "387c70e5-c7b4-80d8-823b-000b7026cf3e": "Wolfpack Document Hub",
    "de560886-82a2-423a-b965-90e1ae0a30c9": "Wolfpack AI Tech Stack",
}

# Agent-facing surfaces held to exact status casing and current-rule phrasing.
# (CHANGELOG/PLAN record history and verbatim quotes; they are exempt.)
AGENT_FACING = ["docs/notion-sop/published", ".claude/skills"]

# Wrong-casing forms of the live Status options (correct: "AI Processing", "AI Done").
BAD_CASING = [re.compile(r"AI processing"), re.compile(r"AI done")]

# Retired multi-URL phrasing (single-URL rule, #37) must not reappear on
# agent-facing surfaces.
RETIRED_PHRASES = [re.compile(r"newline-separated links"), re.compile(r"one or more links")]

errors: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def check_versions() -> None:
    mirror = MIRROR.read_text(encoding="utf-8")
    changelog = CHANGELOG.read_text(encoding="utf-8")

    fm = re.search(r"^sop_version:\s*(\S+)", mirror, re.M)
    released = re.search(r"^## \[(\d+\.\d+\.\d+)\]", changelog, re.M)
    callout = re.search(r"SOP \*\*v(\d+\.\d+\.\d+)\*\*", mirror)
    footer = re.search(r"SOP v(\d+\.\d+\.\d+)", mirror)

    versions = {
        "mirror frontmatter sop_version": fm.group(1) if fm else None,
        "CHANGELOG latest released": released.group(1) if released else None,
        "mirror callout": callout.group(1) if callout else None,
        "mirror footer": footer.group(1) if footer else None,
    }
    missing = [k for k, v in versions.items() if v is None]
    for k in missing:
        err(f"version: could not find {k}")
    found = {v for v in versions.values() if v is not None}
    if len(found) > 1:
        err(f"version skew: {versions}")


def check_rule_ids() -> None:
    body = MIRROR.read_text(encoding="utf-8").split("---", 2)[2]
    defined = set()
    for line in body.splitlines():
        m = re.match(r"\*\*([A-Z]\d{1,2})\b", line.strip())
        if m:
            if m.group(1) in defined:
                err(f"rule-id: duplicate definition of {m.group(1)}")
            defined.add(m.group(1))
    if not defined:
        err("rule-id: no rule definitions found in mirror body")
        return
    letters = {rule[0] for rule in defined}
    for ref in re.findall(r"\b([A-Z]\d{1,2})\b", body):
        if ref[0] in letters and ref not in defined:
            err(f"rule-id: reference to undefined rule {ref}")


def agent_facing_files():
    for rel in AGENT_FACING:
        yield from sorted((ROOT / rel).rglob("*.md"))


def check_agent_facing_text() -> None:
    for path in agent_facing_files():
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(ROOT)
        for pat in BAD_CASING:
            for m in pat.finditer(text):
                line = text.count("\n", 0, m.start()) + 1
                err(f"casing: {rel}:{line} uses '{m.group(0)}' (live options are 'AI Processing' / 'AI Done')")
        for pat in RETIRED_PHRASES:
            for m in pat.finditer(text):
                line = text.count("\n", 0, m.start()) + 1
                err(f"retired-rule: {rel}:{line} still says '{m.group(0)}' (single-URL rule G1, #37)")


def check_data_source_ids() -> None:
    scan_roots = [ROOT / ".claude" / "skills", ROOT / "docs"]
    for root in scan_roots:
        for path in sorted(root.rglob("*.md")):
            text = path.read_text(encoding="utf-8")
            rel = path.relative_to(ROOT)
            for m in re.finditer(r"collection://([0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12})", text):
                if m.group(1) not in KNOWN_DATA_SOURCES:
                    line = text.count("\n", 0, m.start()) + 1
                    err(f"data-source: {rel}:{line} references unknown collection://{m.group(1)}")


def main() -> int:
    check_versions()
    check_rule_ids()
    check_agent_facing_text()
    check_data_source_ids()
    if errors:
        print(f"SOP contract: {len(errors)} violation(s)")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("SOP contract: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
