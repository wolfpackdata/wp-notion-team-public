# wp-notion-team

## What this repo is

A workbench for developing **permanent, reusable Claude Code skills** that encode Ry's Notion team-space formatting and standard operating procedures. Skills are drafted and refined here first (under `.claude/skills/`), tested against the real Notion team space, and only **promoted to user-level memory (`~/.claude/skills/`) once Ry approves them as final**.

The work itself is ad-hoc: Ry edits the Notion team space live with Claude, Claude observes *how* Ry does things, and those observations get captured into the skills and SOP reference docs.

## The skills being built

| Skill (draft name) | Purpose |
|---|---|
| `notion-create-project` | Create a new Project page **from the Projects database template** (never a blank page), with correct icon + color per project type |
| `notion-create-task` | Create a new Task from the Tasks database template |
| `notion-create-product` | Create a new Product from the Products database template |
| `notion-create-client` | Create a new Client from the Clients database template |
| `notion-create-content` | Create a new Content DB entry from the "New content" template, linked to the project that produces it |
| `notion-link-task-github` | Connect a Notion task to a GitHub issue or pull request |

Cross-cutting rules that every create-skill must follow:

1. **Templates, not blank pages.** Each database has a designated template for new pages. Creating a fresh/blank page in a database is wrong. The database → template mapping lives in `docs/notion-sop/database-templates.md` (source of truth is the Notion team space itself).
2. **Icon legend.** Icons/emoji and colors are governed by a legend that lives on a Notion page in the team space. **Every entry in a database gets the database's uniform icon** (so an open tab is instantly recognizable by kind): Projects `/icons/iterate_blue.svg`, Tasks `/icons/grid-wide-six_orange.svg`, Products/Clients TBD. Per-type color coding lives on multi-select tags (e.g. `Project Type`), not page icons. A mirror of the legend is kept at `docs/notion-sop/icon-legend.md` for skill development; the Notion page is authoritative.
3. **SOP capture.** When Ry demonstrates a way of doing something in Notion, record it in `docs/notion-sop/` and fold it into the relevant skill. Ask before assuming a convention.
4. **Publish the SOP to Notion.** The SOP is also published as the Notion page [**Wolfpack Notion SOP**](https://app.notion.com/p/39dc70e5c7b481078ab8e2f2de4603b8) (`39dc70e5-c7b4-8107-8ab8-e2f2de4603b8`), so Notion AI, Claude, and (planned/experimental, not yet validated — #40) ChatGPT can all read the same rules. **Whenever a SOP change lands — the user-level `CLAUDE.md` Notion section, a `notion-*` skill, or a doc in `docs/notion-sop/` — push the applicable part to that page in the same PR.** The page is a build artifact of the repo mirror `docs/notion-sop/published/wolfpack-notion-sop.md`: edit the mirror, publish from it, one-way, and never hand-edit the page. Procedure, sync rule, and scope (what belongs on the page vs. what stays in the repo): **`docs/notion-sop/publishing.md`**.

## Safety net

- **A backup exists.** `backup/` holds Ry's 2026-07-09 Notion exports of the important Wolfpack-teamspace content (Wolfpack Projects / Tasks / Products databases as CSV, plus the AI Education 2026 Journal page). If a Notion edit messes something up, consult `backup/README.md` for what the data looked like. Exports are content-only (no templates/views/relations), so also:
- **Duplicate before destructive structural changes.** Before changing a **property's type**, **deleting a property**, or modifying a database's **templates** in Notion, duplicate the database/page inside Notion as a restorable snapshot. **Adding a property or changing views needs no snapshot** — those are non-destructive. Notion page version history covers ordinary content edits.
- **Snapshot naming.** Immediately after creating such a snapshot, rename it to `bak_<original name>_<YYYYMMDD>_<HHMM>` (e.g. `bak_Wolfpack Tasks_20260709_1842`) so it can never be mistaken for the live database. Trash snapshots as soon as Ry confirms the change they protected.

## How to work in this repo

- Notion access is via the connected Notion MCP tools (`mcp__notion__*`).
- Draft skills live in `.claude/skills/<skill-name>/SKILL.md` so they are invocable and testable in this project.
- Do **not** copy skills to `~/.claude/skills/` until Ry explicitly says a skill is final.
- Planning and open questions: `docs/PLAN.md`.
- Captured Notion SOP reference: `docs/notion-sop/` — prose mirrors, for skill development.
- Published Notion pages: `docs/notion-sop/published/` — these files **are** the pages (exact Notion-flavored-markdown payloads). Publish with `docs/notion-sop/publishing.md`.

## Git/GitHub

Follows Ry's GitHub SOP via the graduated **`github-gitflow`** and **`create-github-issue`** skills (GitFlow `main` + `develop`, `prefix/issue-number-kebab-slug` branches, Conventional Commits, no closing keywords in PRs, `fixed-on-develop` label, per-round versioning). Resolve the target repo from git, never from the folder name. Full SOP: [`wolfpackdata/wp-github-sop-public`](https://github.com/wolfpackdata/wp-github-sop-public). Remote: private repo `wolfpackdata/wp-notion-team-public`.

Risk-tiered changes — auth, data migration, security, release tooling, CI/rulesets, or the SOP and skills other agents obey — and every release PR take the **AI-review stage** (Codex as the AI Reviewer) before merge; see `docs/sop/10-ai-review.md` in that repo.
