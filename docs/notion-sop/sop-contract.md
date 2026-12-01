# SOP contract validation

The SOP is deliberately duplicated across surfaces — the published page mirror, the five
skills, the reference docs, user-level `CLAUDE.md` — and duplication drifts. Two codex-review
findings proved it: the at-creation status contradiction (#36) and the stale type mirrors
(#38). This doc covers the guard added for #39.

## The static contract check (CI)

`scripts/validate_sop_contract.py` — dependency-free Python, **read-only, offline**. Runs in
CI (`.github/workflows/sop-contract.yml`) on every PR into `develop`/`main` and on pushes to
both; run it locally from the repo root with `python scripts/validate_sop_contract.py`.

What it checks:

| Check | Catches | Example it would have caught |
|---|---|---|
| **Version consistency** — mirror frontmatter `sop_version` == latest released CHANGELOG version == the versions in the page callout and footer | A publish or bump that updates one version string but not the others | — |
| **Rule-ID contract** — every rule ID referenced in the mirror body (e.g. `F3`, `H8`) is defined exactly once | A rule renumbering that leaves dangling cross-references | — |
| **Status casing** — agent-facing surfaces (published mirror + skills) never say `AI processing` / `AI done` | Casing drift against the live option set | The pre-#18 casing bug |
| **Retired-rule phrasing** — agent-facing surfaces never reintroduce the multi-URL link phrasing | A stale edit resurrecting a retired rule | The #36-style stale-surface bug (for G1/#37) |
| **Data-source registry** — every `collection://` UUID in skills/docs is one of the six known data sources | A typo'd or invented data-source ID | — |

CHANGELOG and `docs/PLAN.md` are exempt from the casing/phrasing checks — they record
history and verbatim quotes, and stay as written.

## The live schema-drift check (manual runbook — not CI)

CI has **no Notion credentials by design**, so live drift (mirror option sets vs. the real
workspace) stays a **read-only manual check**, run by Claude on request or whenever work
touches a database:

1. Preflight identity (`self` → Main, rule **A6**).
2. Fetch the four data sources (`Tasks`, `Projects`, `Products`, `Clients`) and compare
   against the mirrors: option sets + colors (`icon-legend.md`), properties/relations
   (`databases.md`), template ids (`database-templates.md`, skills), property descriptions.
3. Live wins (**page callout rule**): fix the mirrors, then republish anything the drift
   touched per `publishing.md`.

The 2026-07-21 run of exactly this procedure produced the #38 refresh (Travel/Adventure,
`Blocked By`/`Blocking`).

## Maintenance

- **New database or data source** → add its ID to `KNOWN_DATA_SOURCES` in the script.
- **New rule-phrasing hazard** (a rule gets retired the way multi-URL links were) → add the
  retired phrasing to `RETIRED_PHRASES`.
- The script is a **contract, not a linter** — keep it small and high-signal; a check that
  cries wolf gets deleted.
