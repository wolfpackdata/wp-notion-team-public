---
name: notion-create-content
description: Create a new entry in the Wolfpack Content DB in Notion (posts, videos, articles, case studies, web pages). Use whenever Ry asks for a new content entry. Always creates from the default "New content" template — never a blank page — one row per artifact per platform, and links the project that produces the content (matching an existing project, else asking Ry whether to create a "Produce Content XYZ" project — never a silent placeholder).
---

# Create a Wolfpack Content DB entry

Create a new page in the **Wolfpack Content DB** (data source
`collection://375c70e5-c7b4-80a4-adf4-000b7ef88033`) from the designated template. Full
reference: `docs/notion-sop/content-db.md`.

The Content DB is the content calendar for Wolfpack's own marketing/publishing output. It
is **not** one of the four core work databases: a content row tracks a *published
artifact*, not a work item — in its links to projects and tasks it behaves much like a
product page (the deliverable a project hangs off).

## Preflight — verify you are Main before writing (required)

Before this session's **first Notion write** (and again immediately before anything
destructive), fetch the special id `self` and confirm the authenticated user is **Main**
(`main@wolfstrategyllc.com`, id `39cd872b-594c-817a-8412-00023f0d7dc8`). **Any other
identity is a hard stop** — do not write; tell Ry the connector is mis-authenticated. One
check per session suffices. Full SOP: `docs/notion-sop/identity-and-attribution.md`
(published rule **A6**).

**Preferred path (private-repo):** when the `private-repo` MCP server is connected, its `whoami` tool may replace the raw `self` fetch (`notion.is_main` true = Main; anything else is the same hard stop); the raw `self` fetch stays the fallback, and the hook preflight is unchanged.

## Rule 1 — The grain: one row = one artifact on one platform

`Platform` is a **single-select**; `Post URL`, `Publish date`, and `Status` all describe
that one artifact on that one platform. Content that exists on two platforms is **two
rows** — e.g. a case study on the website and the LinkedIn post promoting it. Never model
multiple platforms on one row.

## Rule 2 — Create from the "New content" template, never blank

- Template: **New content** (DB default) — `375c70e5-c7b4-8006-810f-e011a60f6a65`.
- Fetch the data source schema first (exact property names, select options, date formats).
- Create with `notion-create-pages`, passing `template_id` together with the properties.
  The template applies the purple calendar icon (`/icons/calendar_purple.svg`, matching the
  DB), `Status = Idea`, and a body scaffold (Content overview / ToDos / Notes / Supporting
  files). If the icon doesn't come through, set it by hand as a fallback.
- Templates and custom `content` can't be passed together — body content Ry asks for goes
  in a follow-up `notion-update-page` (`insert_content`).

## Rule 3 — Link the producing project: match, else ask (never a silent placeholder)

Every content entry is expected to be connected to the **project that produces the
content** (the `Wolfpack Projects` relation):

1. **Stated** — Ry names the project → use it.
2. **Deduced** — scan non-complete projects for one that produces (or would produce) this
   content; link it when the match is confident.
3. **Asked** — if no existing project fits, **ask Ry** whether to make a new one, proposing
   a best-guess name in the pattern **"Produce Content XYZ"** (XYZ = the content's name).
   On approval, create it via the `notion-create-project` flow — with **`Priority` left
   empty unless Ry specifies it**.

⚠️ This is **ask-first**: the task-linking `[NEW]` placeholder standing permission
(`docs/notion-sop/interlinking.md`) does **not** extend to content entries.

The producing project is expected to contain tasks for **both** producing the content and
**producing a piece that promotes it** — promotion is **platform-agnostic at the task
level** (LinkedIn is the common example, not a rule). Expected shape, not enforced on
create — don't manufacture those tasks unprompted.

## Rule 4 — Promotion: promo posts are their own rows

When content needs a post hyping it, the promo post is **its own content row** — typically
`Content type = Social post`, `Platform` naming the actual surface — with its **`Promotes`**
relation pointed at the content it promotes (the promoted row shows it under
**`Promoted by`**). The promo row gets its own `Post URL`, `Publish date`, and `Status`
lifecycle. Never model promotion as a URL pasted onto the promoted row.

## Properties

Schema (see `docs/notion-sop/content-db.md`; fetch the data source for current state):

- **Required:** `Content name` (title) + the producing-project link per Rule 3.
- **Inferred:** `Content type` (select — pick the option that fits the subject);
  `Platform` (single-select — set when stated or confidently deducible, else leave empty
  and flag it).
- **From the template:** `Status` = `Idea` — leave it on create. The Content DB runs a
  content-production lifecycle (Idea → Drafting → … → Published), **not** the Tasks
  `AI Processing` / `AI Done` lifecycle — never apply the task-status SOP to content rows.
- **Set only when stated:** `Post URL`, `Publish date`, `Film date`, `Owner` (never
  self-assign — Main is not an Owner unless Ry says so), `Wolfpack Tasks`,
  `Promotes` / `Promoted by` (per Rule 4 when the entry *is* a promo post).

## Rule 5 — Leave the authorship comment (published rule A7)

Once the page is fully built — template, properties, and any custom body content from a
follow-up `insert_content` — leave **one** brief, timestamped page-level comment noting Main
created (or edited) the entry. One comment for the whole creation, not one per API call. Full
SOP: `docs/notion-sop/comments.md`.
