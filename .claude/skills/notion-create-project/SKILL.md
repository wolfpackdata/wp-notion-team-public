---
name: notion-create-project
description: Create a new Project page in the Wolfpack Projects database in Notion. Use when Ry asks for a new project, has given permission, or task linking finds no existing project that fits (then a minimal "[NEW]"-prefixed placeholder, flagged to Ry). Always creates from the "New Wolfpack Project" template — never a blank page — and fills the required properties (Project Type, Status, Project Start End, Repository URL, Wolfpack Products), asking Ry for any required value that is not stated or deducible (placeholders skip the asks and leave those empty). Priority is optional and left empty unless stated. A stated GitHub repo that already has content starts the project at "In progress" instead of "Not started".
---

# Create a Wolfpack Project

Create a new page in the **Wolfpack Projects** database (data source `collection://373c70e5-c7b4-8037-b924-000b00c5bb19`) from the designated template.

## Preflight — verify you are Main before writing (required)

Before this session's **first Notion write** (and again immediately before anything destructive), fetch the special id `self` and confirm the authenticated user is **Main** (`main@wolfstrategyllc.com`, id `39cd872b-594c-817a-8412-00023f0d7dc8`). **Any other identity is a hard stop** — do not write; tell Ry the connector is mis-authenticated (a re-auth while the browser is signed in as `ryan@` silently rebinds it to Ryan and looks like it succeeded). One check per session suffices; re-verify before destructive operations or whenever attribution looks wrong. Full SOP: `docs/notion-sop/identity-and-attribution.md` (published rule **A6**, issue #35).

**Preferred path (private-repo):** when the `private-repo` MCP server is connected, its `whoami` tool may replace the raw `self` fetch (`notion.is_main` true = Main; anything else is the same hard stop); the raw `self` fetch stays the fallback, and the hook preflight is unchanged.

## Rule 0 — Only with Ry's permission

**Never create a new Project without Ry's permission — with two exceptions.** (1) Ry explicitly says "make a new project" (or equivalent) in the prompt — the project gets its real name and the full Rule 2 treatment. (2) **Task linking** (standing permission, 2026-07-16): when creating a task and no existing non-complete project can be confidently matched, create a **minimal `[NEW]` placeholder** — best-guess name prefixed **`[NEW] `**, from the template (Rule 1), standing defaults applied (`Status`, dates) but the ask-fields in Rule 2 (`Priority`, `Repository URL`, a non-deducible `Wolfpack Products`) left **empty** instead of asked — link it to the task, and **tell Ry in the same reply**; he renames or re-points on review. Any *other* workflow that surfaces a missing project still asks first, presenting a best guess from the existing non-complete projects. Full interlinking SOP: `docs/notion-sop/interlinking.md`.

## Rule 1 — Always use the "New Wolfpack Project" template

Every new project is created from the template **"New Wolfpack Project"** (template ID `373c70e5-c7b4-8072-aa2b-fefdaab6326f`, the database's default template), unless Ry names a different project template explicitly.

Why this matters (do not skip the template):

1. The template body contains a **linked Wolfpack Tasks database filtered to 'this project'**, so tasks added on the project page are auto-populated with the project relation.
2. The template controls the **placement and order of properties** on the project page.

Never create a blank page in the database. Procedure with the Notion MCP tools:

1. Fetch the Wolfpack Projects data source first (exact property names, Status options, expanded date formats); confirm `default_page_template` is the "New Wolfpack Project" id.
2. Create the page in the Wolfpack Projects data source with `notion-create-pages`, passing `template_id: "373c70e5-c7b4-8072-aa2b-fefdaab6326f"` **together with** the required properties. Passing the template id at create time applies its icon, the linked filtered Tasks DB, and the property placement/order.
3. Templates and custom `content` can't be passed in the same call — add any body content beyond the template with a follow-up `notion-update-page` (`insert_content`).
4. Verify the page shows the "About project" section and the linked Project Tasks database.

## Rule 2 — Required properties

Set all of these when creating the project:

| Property | How to fill |
|---|---|
| `Project name` | From the request |
| `Project Type` | Multi-select; deduce from the request, ask Ry if ambiguous. Options + colors: `docs/notion-sop/icon-legend.md` (authoritative: legend page in Notion) |
| `Status` | `Not started` unless stated otherwise — **or** unless the check in Rule 2a below finds the linked repo already non-empty, in which case start at `In progress`. Full option set and when each applies: Rule 2b below |
| `Project Start End` | Date range; **defaults: start = today, end = today + 30 days** unless stated |
| `Priority` | **Optional — leave empty if not stated.** Never ask, never infer (`Do This Next`, `Urgent`, `High` are the options, when Ry does state one — `Medium`/`Low` were retired 2026-08-18, see Rule 2b) |
| `Repository URL` | GitHub repo URL; **ask Ry if not stated or deducible** |
| `Wolfpack Products` | Relation, can be multiple; **ask Ry if not stated or deducible**. Never create a new Product to satisfy it without Ry's permission — see `docs/notion-sop/interlinking.md` |

Ask for all missing required values in one question, not one at a time — `Priority` is never part of that ask.

## Rule 2a — A non-empty linked repo starts the project at `In progress`

When `Repository URL` is set at creation (stated by Ry, or deduced), check whether the repo already has content **before** choosing `Status`:

- `gh api repos/<owner>/<repo> --jq .size` (KB of repo content — `0` means no commits pushed yet) or `gh api repos/<owner>/<repo>/commits --jq length` (a 409 "Git Repository is empty" response is the empty signal). Either is fine; don't guess from the URL alone.
- **Non-empty → create at `Status = In progress`** instead of the `Not started` default — the code already exists, so "not started" would be wrong the moment the page exists.
- **Empty or brand-new repo → the normal `Not started` default applies.**
- **This check runs only at creation** — it is not a standing watcher over existing projects with a repo link. The analogous check triggered by a *task's* status transitions (not the project's repo) is the cascade rule in `docs/notion-sop/task-status-lifecycle.md` (published **F8**).

**`Created by` / `Last edited by` are system-managed — never write them.** They are set automatically by the acting identity (Claude operates as the **Main** Notion account, `main@wolfstrategyllc.com`). `Created by` records *who created the page*, not who did the work. Full SOP: `docs/notion-sop/identity-and-attribution.md`.

## Rule 2b — Status option set, and a dropped project is trashed, not tagged (added 2026-08-18)

The live `Status` property (`status` type, grouped) currently has these options — the Notion team space is authoritative, re-fetch the schema if this looks stale:

| Group | Option |
|---|---|
| To-do | `Not started` (default), `Shelved`, `Stale` |
| In progress | `In progress`, `On hold` |
| Complete | `Done` |

- **`Stale`** — the project and/or its tasks/description need updating with new information (it hasn't rotted, it's gone quiet). Claude never sets this on its own initiative at creation; it's a status Ry (or Claude, when explicitly asked to review a project's currency) applies to an *existing* project.
- **`On hold`** — self-explanatory pause, distinct from `Stale`: the project is intentionally paused, not neglected.
- **There is no `Dropped` status.** A cancelled/dropped project is **moved to trash**, not tagged with a `Status` value — never invent or select a "Dropped"-like option. Trashing a page is a destructive, hard-to-reverse action: confirm with Ry before doing it, per the standard destructive-action rule.
- Creation only ever chooses between `Not started` and `In progress` (Rule 2, Rule 2a) — `Shelved`, `Stale`, `On hold`, and `Done` are never set at creation time.

## Rule 3 — Icon and color

**Every project page uses the same icon:** the Notion built-in icon `/icons/iterate_blue.svg` ("iterate", color blue) — the icon on the "New Wolfpack Project" template and on the Projects database itself. The template normally carries it, so creating with `template_id` should apply it — check the template first. If it doesn't come through, set it by hand (pass `icon: "/icons/iterate_blue.svg"`) as an acceptable fallback.

Why uniform: one icon per database means an open browser tab is instantly recognizable as a project page, with no need to remember unique or arbitrary per-page icons (this principle applies across Projects, Tasks, Products, and Clients). Ry's rationale for blue: *"project completion exists in the akashic record, where truth meets experience."*

Per-type color coding is expressed by the **Project Type** multi-select tag colors, not the page icon (orange = creative/project work, green = customer/client-facing, blue = self-educational, red = internal Wolfpack LLC — see `docs/notion-sop/icon-legend.md`).

## Rule 4 — Leave the authorship comment (published rule A7)

Once the page is fully built — template, properties, and any custom body content from a
follow-up `insert_content` — leave **one** brief, timestamped page-level comment noting Main
created (or edited) the page. One comment for the whole creation, not one per API call. Full
SOP: `docs/notion-sop/comments.md`.
