---
name: notion-create-client
description: Create a new Client (account) page in the Wolfpack Clients database in Notion. Use ONLY when Ry asks for a new client/account or has given permission — never create a client as a side-effect of another workflow. Always creates from the "New Client X" default template — never a blank page — and sets the uniform brown meeting icon.
---

# Create a Wolfpack Client

Create a new page in the **Wolfpack Clients** database (data source `collection://399c70e5-c7b4-8034-854f-000b2347b1b6`) from the designated template.

## Preflight — verify you are Main before writing (required)

Before this session's **first Notion write** (and again immediately before anything destructive), fetch the special id `self` and confirm the authenticated user is **Main** (`main@wolfstrategyllc.com`, id `39cd872b-594c-817a-8412-00023f0d7dc8`). **Any other identity is a hard stop** — do not write; tell Ry the connector is mis-authenticated (a re-auth while the browser is signed in as `ryan@` silently rebinds it to Ryan and looks like it succeeded). One check per session suffices; re-verify before destructive operations or whenever attribution looks wrong. Full SOP: `docs/notion-sop/identity-and-attribution.md` (published rule **A6**, issue #35).

**Preferred path (private-repo):** when the `private-repo` MCP server is connected, its `whoami` tool may replace the raw `self` fetch (`notion.is_main` true = Main; anything else is the same hard stop); the raw `self` fetch stays the fallback, and the hook preflight is unchanged.

## Rule 0 — Only with Ry's permission

**Never create a new Client without Ry's permission.** The only exception: Ry explicitly says "make a new client" (or equivalent) in the prompt. If another workflow (e.g. creating a task or project) surfaces a client that doesn't exist yet, ask Ry first — presenting a best guess from the existing clients before proposing a new one. Full interlinking SOP: `docs/notion-sop/interlinking.md`.

## Rule 1 — Always use the "New Client X" template

Every new client is created from the database's **default template "New Client X"** (template ID `399c70e5-c7b4-80b1-9619-d24a6e0c4759`), unless Ry names a different template explicitly. This is the standard "use the data source's default template" case — the `default_page_template` on the Wolfpack Clients data source points at this id.

Why this matters (do not skip the template):

1. The template body contains **two inline linked databases filtered to 'this client'** — a **View of Wolfpack Projects** and a **View of Wolfpack Tasks**, each filtered to `Wolfpack Clients contains this client` and Status in To-do/In progress. So projects and tasks surfaced on the client page auto-scope to that client. (Same pattern as the Projects template's linked Tasks DB.)
2. The template carries the uniform brown icon (Rule 3).

Never create a blank page in the database. Procedure with the Notion MCP tools:

1. Fetch the Wolfpack Clients data source first (exact property names, Status/Region/Product-categories options, expanded date format); confirm `default_page_template` is the "New Client X" id.
2. Create the page in the Wolfpack Clients data source with `notion-create-pages`, passing `template_id: "399c70e5-c7b4-80b1-9619-d24a6e0c4759"` **together with** the properties. Passing the template id at create time applies its icon and the two linked filtered databases.
3. Templates and custom `content` can't be passed in the same call — add any body content beyond the template with a follow-up `notion-update-page` (`insert_content`).
4. Verify the page shows both linked databases (Projects and Tasks) scoped to the new client.

## Rule 2 — Properties

The title property is **`Account name`** (not "Client name"). Full schema (fetch the data source for current state; see `docs/notion-sop/databases.md`):

| Property | Type | How to fill |
|---|---|---|
| `Account name` | title | From the request (the client/company name) |
| `Account manager` | person | Set if stated; otherwise leave for Ry. Use `notion-get-users` to resolve a name to a user ID |
| `Contact email` | email | Set if stated |
| `Status` | select | `Active`, `At Risk`, `Pending Renewal`, `On Hold`, `Churned` — kept as-is (2026-07-10); set when stated |
| `Region` | multi-select | `AMER`, `EMEA`, `APAC` — **not in use**; leave empty (see note below) |
| `Product categories` | multi-select | `Base subscription`, `Analytics`, `Custom integrations` — **not in use**; leave empty (see note below) |
| `Last contact date` | date | Single date |
| `Notes` | text | Freeform |
| `Wolfpack Projects` | relation | Projects for this client (reverse relation exists on Projects) |
| `Wolfpack Tasks` | relation | Tasks for this client (reverse relation exists on Tasks) |

### Required vs optional (captured 2026-07-10)

- **Required:** only `Account name` (the client/company name).
- **Optional — set only when stated:** `Status` (Active / At Risk / Pending Renewal / On Hold / Churned — kept as-is, 2026-07-10), `Account manager`, `Contact email`, `Last contact date`, `Notes`, and the relations.
- **Don't populate** `Region` or `Product categories` — Ry isn't using them (decided 2026-07-10). The properties and their option values are left in place as-is for now (not pruned, not a governed vocabulary); leave them empty unless Ry says otherwise.
- **System-managed — never write:** `Created by`, `Last edited by`. Set automatically by the acting identity (Claude operates as the **Main** Notion account). `Created by` records *who created the page*, not who did the work. Full SOP: `docs/notion-sop/identity-and-attribution.md`.

## Rule 3 — Icon: uniform brown meeting icon

**Every client page uses the same icon:** the Notion built-in `/icons/meeting_brown.svg` (brown "meeting"/people icon) — the icon on the "New Client X" template and on the Wolfpack Clients database itself, per the uniform-icon principle (one icon per database so an open browser tab is instantly recognizable by kind — Projects, Tasks, Products, Clients). The template normally carries it, so creating with `template_id` should apply it — check the template first. If it doesn't come through, set it by hand (pass `icon: "/icons/meeting_brown.svg"`) as an acceptable fallback.

> Ry's rationale for brown: *"neutral and fair — brown mixes all the colors of the rainbow."*

## Rule 4 — Leave the authorship comment (published rule A7)

Once the page is fully built — template, properties, and any custom body content from a
follow-up `insert_content` — leave **one** brief, timestamped page-level comment noting Main
created (or edited) the page. One comment for the whole creation, not one per API call. Full
SOP: `docs/notion-sop/comments.md`.
