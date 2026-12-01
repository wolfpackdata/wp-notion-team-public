# Icon legend (mirror)

> Authoritative source: **"Icon & Property Color Legend"** in the Notion team space (Wolfpack Document Hub, category "Notion SOP") — https://app.notion.com/p/399c70e5c7b480b18682d1c976143980 — built 2026-07-09.
> This file is a development-time mirror. Update it whenever the Notion page changes.
> Scope: the legend governs icons/emoji and colors for **all four databases** — Projects, Tasks, Products, Clients.

## Uniform-icon principle (all four databases)

> Decision (2026-07-09): **every entry in a database gets the same icon** — one uniform icon per database, matching the database's own icon. Rationale: an open browser tab is instantly recognizable as "a project page" / "a task page" etc., instead of requiring memory of unique or arbitrary per-page icons. Applies to Projects, Tasks, Products, and Clients.
> **Products refinement (2026-07-09):** Products use **two icons instead of one** — both green, chosen by which of the two product templates applies (client-facing vs internal). The recognizable-by-kind goal is preserved by the *color*: a green icon = a product page.

| Database | Uniform page icon | Color rationale (Ry) |
|---|---|---|
| Wolfpack Projects | `/icons/iterate_blue.svg` | "project completion exists in the akashic record, where truth meets experience" |
| Wolfpack Tasks | `/icons/grid-wide-six_orange.svg` | "tasks tap into our creativity, bringing ideas to the material world" |
| Wolfpack Products | `/icons/triangle-alternate_green.svg` (client-facing) / `/icons/library_green.svg` (internal) | "products interact with people and the point is to forgive some kind of suffering and create customer success — green is the color of love & forgiveness" |
| Wolfpack Clients | `/icons/meeting_brown.svg` (brown "meeting") | "neutral and fair — brown mixes all the colors of the rainbow" |

## Projects

### Page icon — one icon for all projects

> Decision (2026-07-09): **all project pages use the same icon** — the Notion built-in `/icons/iterate_blue.svg` ("iterate", blue), matching the "New Wolfpack Project" template and the Projects DB icon, per the uniform-icon principle above. Applied to all 27 existing projects on 2026-07-09. This supersedes the earlier idea of a one-to-one icon per project type.
> Ry's rationale for blue: *"project completion exists in the akashic record, where truth meets experience."*

Per-type color coding lives on the **`Project Type` multi-select tags** (added 2026-07-09), not the page icon.

### Color semantics

| Color | Meaning |
|---|---|
| orange | Creative & project work |
| green | Project interacting with customers/clients |
| blue | Self-educational |
| red | Internal projects for Wolfpack LLC |
| brown | Personal / life (Travel, Adventure) — *observed live 2026-07-21; semantic not yet confirmed with Ry* |

New project types must follow this color pattern.

### Project types

| Project type | Tag color |
|---|---|
| App Build | orange |
| App Update | orange |
| Analysis Project | orange |
| AI Project | orange |
| AI Student | green |
| Client Proposal | green |
| Networking | green |
| Education | blue |
| Business Foundation | red |
| Marketing | red |
| Travel | brown |

> `Networking` was added 2026-07-09 by Claude (green — client/prospect-facing) for the inMusic networking project; confirm with Ry.
> `Travel` (brown) was added by Ry in the live workspace; captured into this mirror 2026-07-21 from a live schema fetch (codex finding, issue #38). Brown is a new palette color alongside the four work-type colors — see the semantics table above.

### Status options (captured 2026-08-18 from a live schema fetch)

| Group | Option | Color |
|---|---|---|
| To-do | Not started | (default) |
| To-do | Shelved | gray |
| To-do | Stale | red |
| In progress | In progress | blue |
| In progress | On hold | red |
| Complete | Done | green |

`Stale` and `On hold` were added by Ry 2026-08-18. `Stale` means the project and/or its tasks/description need updating with new information. **There is no `Dropped` option** — a cancelled/dropped project is moved to trash instead of being status-tagged. See `notion-create-project` Rule 2b.

### Priority options (captured 2026-08-18 from a live schema fetch)

| Option | Color |
|---|---|
| Do This Next | purple |
| Urgent | purple |
| High | red |

`Medium` and `Low` were retired by Ry 2026-08-18 — his rationale: they added no information; `Priority`'s only useful job is surfacing `Urgent`/`High` projects to the front, and beyond that it isn't a good sort key. `Priority` is optional and never asked for or inferred (`notion-create-project` Rule 2).

## Tasks

### Page icon — one icon for all tasks

> Decision (2026-07-09): **all task pages use the same icon** — the Notion built-in `/icons/grid-wide-six_orange.svg` (orange grid), matching the Wolfpack Tasks DB icon, per the uniform-icon principle above. Applied to all 89 existing tasks on 2026-07-09.
> Ry's rationale for orange: *"tasks tap into our creativity, bringing ideas to the material world."*

### Task type — colors follow the Projects palette

Per-type coding lives on the **`Task type` multi-select tags** (not the page icon). Confirmed 2026-07-10: `Task type` colors use the **same color semantics as `Project Type`** — orange = creative/project work, green = client/customer-facing, blue = self-educational/research, red = internal Wolfpack ops.

| Color | Meaning | Task type options |
|---|---|---|
| orange | Creative & project work | Build, Fix, Polish, QA, Planning, Documentation |
| blue | Self-educational / research | Research |
| green | Client/customer-facing | Client Interaction |
| red | Internal Wolfpack ops | Marketing, Admin |

New task types must follow this color pattern. Claude infers the fitting `Task type` tag(s) when creating a task (see `notion-create-task`).

## Products

### Page icon — two green icons, chosen by template

> Decision (2026-07-09): product pages are **green**, with the icon determined by which new-product template the page was created from:
>
> | Kind of product | Template | Page icon |
> |---|---|---|
> | Client-facing | "New Wolfpack Product Client Facing" | `/icons/triangle-alternate_green.svg` (green triangle — also the Products DB icon) |
> | Internal | "New Wolfpack Internal Product" | `/icons/library_green.svg` (green classical building) |
>
> Ry's rationale for green: *"products interact with people and the point is to forgive some kind of suffering and create customer success — green is the color of love & forgiveness."*
>
> Client-facing vs internal: does the product get sold to, delivered to, or consumed by clients/customers (client-facing) or does it exist for Wolfpack's own operations (internal)? Ask Ry when ambiguous. Template IDs and selection logic: `docs/notion-sop/database-templates.md` and the `notion-create-product` skill.

`Product Type` select colors on the existing options (not yet confirmed as a governed palette): Consultant Hourly/Monthly Project = green, Merchandise = pink, Media Channel = red, Business Foundation = red, Training Program = orange, Application = blue, Adventure = brown (added by Ry in the live workspace; captured 2026-07-21, issue #38).

## Clients

### Page icon — one icon for all clients

> Decision (2026-07-10): **all client pages use the same icon** — the Notion built-in `/icons/meeting_brown.svg` (brown "meeting"/people icon), matching the "New Client X" default template and the Wolfpack Clients DB icon, per the uniform-icon principle above. Clients follow the single-icon model (like Projects and Tasks), not the two-icon Products model.
> Ry's rationale for **brown**: *"neutral and fair — brown mixes all the colors of the rainbow."*

Decided 2026-07-10 (v1.0.1 task #2): **`Status` is kept as-is** (its options/colors stand). **`Region` and `Product categories` are not in use** — Ry isn't using them; the properties and their values are left in place as-is for now (not pruned), so don't populate them.

| Property | Options (color) | Status |
|---|---|---|
| `Status` | Active (brown), At Risk (pink), Pending Renewal (green), On Hold (orange), Churned (yellow) | Kept — usable |
| `Region` | AMER (blue), EMEA (pink), APAC (green) | Retained but unused — leave empty |
| `Product categories` | Base subscription (blue), Analytics (pink), Custom integrations (brown) | Retained but unused — leave empty |
