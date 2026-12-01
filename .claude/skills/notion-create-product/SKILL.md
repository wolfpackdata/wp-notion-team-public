---
name: notion-create-product
description: Create a new Product page in the Wolfpack Products database in Notion. Use when Ry asks for a new product, has given permission, or task linking finds no existing product that fits (then a minimal "[NEW]"-prefixed placeholder, flagged to Ry). Always creates from one of the two product templates — "New Wolfpack Product Client Facing" or "New Wolfpack Internal Product" — never a blank page, and sets the matching green icon.
---

# Create a Wolfpack Product

Create a new page in the **Wolfpack Products** database (data source `collection://372c70e5-c7b4-8073-a0fc-000be3239b90`) from the designated template.

## Preflight — verify you are Main before writing (required)

Before this session's **first Notion write** (and again immediately before anything destructive), fetch the special id `self` and confirm the authenticated user is **Main** (`main@wolfstrategyllc.com`, id `39cd872b-594c-817a-8412-00023f0d7dc8`). **Any other identity is a hard stop** — do not write; tell Ry the connector is mis-authenticated (a re-auth while the browser is signed in as `ryan@` silently rebinds it to Ryan and looks like it succeeded). One check per session suffices; re-verify before destructive operations or whenever attribution looks wrong. Full SOP: `docs/notion-sop/identity-and-attribution.md` (published rule **A6**, issue #35).

**Preferred path (private-repo):** when the `private-repo` MCP server is connected, its `whoami` tool may replace the raw `self` fetch (`notion.is_main` true = Main; anything else is the same hard stop); the raw `self` fetch stays the fallback, and the hook preflight is unchanged.

## Rule 0 — Only with Ry's permission

**Never create a new Product without Ry's permission — with two exceptions.** (1) Ry explicitly says "make a new product" (or equivalent) in the prompt — the product gets its real name and the full required-property treatment. (2) **Task linking** (standing permission, 2026-07-16): when creating a task and no existing product can be confidently matched, create a **minimal `[NEW]` placeholder** — best-guess name prefixed **`[NEW] `**, from the audience-appropriate template (Rule 1; audience not deducible → **internal** template, flagged), `Product Type` if confidently deducible, ask-fields (`Repository URL`, pricing/effort) left **empty** — link it to the task, and **tell Ry in the same reply**; he renames or re-points on review. Any *other* workflow that surfaces a missing product still asks first, presenting a best guess from the existing products. Full interlinking SOP: `docs/notion-sop/interlinking.md`.

## Rule 1 — Pick the right template: client-facing vs internal

There are **two** product templates (no DB default) — Ry designated these by audience, so Products is the sanctioned exception to the general "use the data source's default template" rule (the "unless I explicitly say otherwise" case in the user-level SOP). Never create a blank page in the database. Choose by audience:

| Kind of product | Template | Template ID |
|---|---|---|
| **Client-facing** — sold to, delivered to, or consumed by clients/customers (engagements, training programs, merchandise, client-used apps) | **New Wolfpack Product Client Facing** | `399c70e5-c7b4-8081-9b73-e8311e2e3912` |
| **Internal** — exists for Wolfpack's own operations (business foundations, internal tooling, Wolfpack's own media channels) | **New Wolfpack Internal Product** | `399c70e5-c7b4-8066-89a6-f61d1b986cb6` |

The decision question: **who is on the receiving end?** If a client or customer touches it, it's client-facing. If only Wolfpack does, it's internal. **Ask Ry when ambiguous** — do not guess on borderline cases. (Exception: a **`[NEW]` placeholder** created for task linking never stops to ask — audience not deducible → **internal** template, flagged in the notification; see Rule 0.)

### Template body — two inline linked databases (both templates)

Both product templates carry the **same body**: two inline linked-database views, in this order, appearing **above** any product description:

1. **View of Wolfpack Tasks** — the Wolfpack Tasks data source, filtered to `Wolfpack Products contains [this product]` **and** `Status` in the **To-do / In progress** groups (open tasks only; Done hidden). Sorted by Task name ↑.
2. **View of Wolfpack Projects** — the Wolfpack Projects data source, filtered to `Wolfpack Products contains [this product]` **and** `Status` in **To-do / In progress**. Sorted by Project name ↑ (client-facing template sorts by Project Start End ↑).

Both filters are **self-referential**: they point at *this product*, so each product page auto-scopes its open tasks and open projects. When a page is created with `template_id`, Notion rewrites the template's self-filter to the new page automatically (same mechanism as the Projects and Clients templates). Any product description/body text belongs **below** these two databases.

Template inline-DB block IDs (for reference): client-facing → Tasks `399c70e5-c7b4-80c5-a434-c2b4ccecc88c`, Projects `399c70e5-c7b4-8000-99a6-efdca42e44a4`; internal → Tasks `399c70e5-c7b4-8058-aaf9-c6d85703e287`, Projects `399c70e5-c7b4-80dc-b016-ea3ed8ec4901`. (Captured 2026-07-10, when Ry added the Projects view alongside the pre-existing Tasks view.)

Procedure with the Notion MCP tools:

1. Fetch the Wolfpack Products data source first (exact property names, select options, expanded formats).
2. Create the page in the Wolfpack Products data source with `notion-create-pages`, passing `template_id: "<chosen template id from the table above>"` **together with** the page's properties. Passing the template id at create time applies its icon and default structure.
3. Templates and custom `content` can't be passed in the same call — add any body content beyond the template with a follow-up `notion-update-page` (`insert_content`).

## Rule 2 — Icon: green, matched to the template

The template determines the icon. Creating with `template_id` should apply it — check the template first. If it doesn't come through, set it by hand as an acceptable fallback:

- Client-facing product → `/icons/triangle-alternate_green.svg` (green triangle — also the Products DB icon)
- Internal product → `/icons/library_green.svg` (green classical building)

**Every product icon is green.** Ry's rationale: *"products interact with people and the point is to forgive some kind of suffering and create customer success — green is the color of love & forgiveness."* Products refine the uniform-icon principle (one icon per database, for tab recognizability) into **one color per database, two icons by audience**: a green icon = a product page.

## Properties

Schema (see `docs/notion-sop/databases.md` / fetch the data source for current state): `Name` (title), `Product Type` (select: Consultant Hourly Project, Consultant Monthly Project, Merchandise, Media Channel, Business Foundation, Training Program, Application), `Repository URL` (URL), `Monthly Rate` ($), `Product Price Each` ($), `Product Hours Per Week`, relations `Wolfpack Projects`, `Projects` (single-value, legacy?), `Tasks Tracker` (→ Wolfpack Tasks).

### Rule 3 — Every *code* product has exactly one repository (`Repository URL`)

**Hard constraint (code products):** every product that **has a codebase** is associated with **exactly one** GitHub repository via the `Repository URL` property (URL type) — not zero, not many. At any moment the value is a single repo URL. It may **change rarely** — only for a massive shift outside a normal product update (a full rewrite / re-platform), never as part of routine work — but there is always exactly one. This mirrors the Projects DB `Repository URL`; a product's projects normally share the product's repo.

**Non-code products leave `Repository URL` blank.** Merchandise, media channels, training programs, and consultant engagements (hourly/monthly) have no codebase. `Product Type` is a strong hint but not a clean rule: `Application` always has a repo; `Merchandise` / `Media Channel` / `Training Program` / `Consultant Hourly|Monthly Project` normally have none; **`Business Foundation` is mixed** (internal tooling like *WP Notion Skills & Agents* → `wp-notion-team` has one; a *Sales Pitch* or *Public Profile* does not). Decide by "does this product have a codebase," not by type alone. Full SOP: `docs/notion-sop/github-linking.md`.

Resolution order for a **code** product (never invent a URL):

1. **Stated** — the request names the repo → use it.
2. **Deduced** — match the product's subject / its existing projects (a related project's own `Repository URL` is a strong signal) against Ry's active GitHub repos (`gh repo list`).
3. **Asked** — if it can't be confidently deduced, ask Ry which repo, **presenting a best guess**. If the repo simply doesn't exist yet, leave blank and flag it — don't guess.

### Required vs optional (captured 2026-07-10)

- **Required:** `Name`; `Product Type` (always required — pick the option that fits; ask Ry only if genuinely ambiguous). `Repository URL` is **required for code products** (Rule 3 — deduce or ask; exactly one repo) and **left blank for non-code products**.
- **Optional — set only when stated:** the pricing/effort fields `Monthly Rate`, `Product Price Each`, `Product Hours Per Week`, and the relations. Don't invent pricing.
- **System-managed — never write:** `Created by`, `Last edited by`. Set automatically by the acting identity (Claude operates as the **Main** Notion account). `Created by` records *who created the page*, not who did the work. Full SOP: `docs/notion-sop/identity-and-attribution.md`.

## Rule 4 — Leave the authorship comment (published rule A7)

Once the page is fully built — template, properties, and any custom body content from a
follow-up `insert_content` — leave **one** brief, timestamped page-level comment noting Main
created (or edited) the page. One comment for the whole creation, not one per API call. Full
SOP: `docs/notion-sop/comments.md`.
