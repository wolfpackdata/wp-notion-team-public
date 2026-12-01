# Wolfpack Content DB

> Captured 2026-08-13 (issue #55) from a live schema fetch. Authoritative source: the
> database in the Notion team space. Promoted 2026-08-13 (issue #57): create skill
> **`notion-create-content`** (`.claude/skills/notion-create-content/`) and a Content DB
> section on the published Wolfpack Notion SOP page. Not yet in the icon legend.

The content calendar for Wolfpack's own marketing/publishing output (posts, videos,
articles, case studies, web pages). **Not part of the four core work databases**
(Projects / Tasks / Products / Clients): it tracks *published artifacts*, not work items —
though in its links to projects and tasks a content page behaves much like a product page
(see Interlinking below).

## Identity

| Field | Value |
|---|---|
| Database | `375c70e5c7b480fc91aac0b96d61daa9` — https://app.notion.com/p/375c70e5c7b480fc91aac0b96d61daa9 |
| Data source | `collection://375c70e5-c7b4-80a4-adf4-000b7ef88033` |
| Icon | `/icons/calendar_purple.svg` (purple calendar — DB and template both carry it) |
| Default template | **New content** — `375c70e5-c7b4-8006-810f-e011a60f6a65` (see `database-templates.md`) |
| Views | All Content (table), Calendar (calendar by `Publish date`), By Status (board grouped on `Status`) |

## The grain — one row = one artifact on one platform

`Platform` is a **single-select**, and `Post URL`, `Publish date`, and `Status` all describe
that one artifact on that one platform. Content that exists on two platforms is two rows —
e.g. a case study on the website and the LinkedIn post promoting it (see the promotion
relation below). This grain is why the DB needs no per-platform URL columns.

## Properties (generalized structure)

| Property | Type | Notes |
|---|---|---|
| `Content name` | title | |
| `Content type` | select | Live stream, Long form video, Story / short form video, Social post, Podcast (video), Podcast (audio), Blog article, Case study, Web page |
| `Platform` | select | LinkedIn Personal, LinkedIn Wolfpack Page, Website, YouTube Wolfpack Channel, Email, WP Blog — single-select, per the grain above |
| `Status` | status | Content lifecycle, distinct from the Tasks lifecycle — see below |
| `Post URL` | url | The live/published URL of **this** artifact |
| `Publish date` | date | Drives the Calendar view |
| `Film date` | date | |
| `Owner` | person | |
| `Wolfpack Projects` | relation | → Wolfpack Projects |
| `Wolfpack Tasks` | relation | → Wolfpack Tasks |
| `Promotes` / `Promoted by` | self-relation (two-way) | Added 2026-08-13 — see below |

No `Created by` / `Last edited by` properties (unlike the four work databases).

### Status lifecycle

Options by group — **this is a content-production lifecycle, not the Tasks
`AI Processing`/`AI Done` lifecycle**; the task-status SOP does not apply here:

- **To-do:** Idea (the template default)
- **In progress:** Drafting → Filming → Editing → Ready for review → In review → Approved for publishing → Scheduled
- **Complete:** Published · On hold (observed live: On hold sits in the Complete group)

## Promotion — the `Promotes` / `Promoted by` self-relation

> Decision (2026-08-13): when a piece of content needs a promo post hyping it (the driving
> case: a website case study needs a LinkedIn post inviting people to look at it), the promo
> post is **its own content row**, not a URL property on the promoted row.

- The promo row is normal content: `Content type = Social post`, `Platform` names the actual
  surface (e.g. LinkedIn Personal vs LinkedIn Wolfpack Page), and it gets its own
  `Post URL`, `Publish date`, and full `Status` lifecycle — so "hype post drafted but not
  yet published" is visible like any other content.
- The promo row's **`Promotes`** relation points at the content it promotes; the promoted
  row's **`Promoted by`** shows its promo posts.
- "Has this been hyped?" = `Promoted by` is non-empty. "Needs hyping" is a view filter, e.g.
  `Content type = Case study` and `Promoted by` is empty.
- One piece of content may have several promo posts (different platforms); each is its own
  row.

Rationale for relation-over-URL-property: a URL property tracks only the finished state and
holds one link with no platform distinction; the self-relation reuses the DB's existing
grain and lifecycle instead of duplicating them.

## Interlinking — a content page behaves like a product page

> Captured 2026-08-13 (Ry, issue #55): with respect to its links to projects and tasks, a
> Content DB page behaves **almost exactly like a Product page** — it is the deliverable
> that a project and its tasks hang off, not itself a work item.

The expected shape around a piece of content:

- The content page is connected to the **project that produces the content** (the Content
  DB's `Wolfpack Projects` relation).
- That producing project is expected to contain tasks for **both** halves of the work:
  **producing the content itself**, and **producing a piece that promotes it**. Promotion is
  **platform-agnostic at the task level** — LinkedIn is the driving example, not a rule; the
  promo piece's actual platform is recorded on the promo *content row's* `Platform`.
- The Tasks DB carries a `Wolfpack Content DB` relation, so those tasks can also link the
  content row directly — the same way tasks link products.

How this composes with `Promotes` / `Promoted by`: the two layers track different things
and both apply. The promotion **task** (in the producing project) tracks the *work*; its
output is the promo **content row**, which `Promotes` the original content and tracks the
*published artifact*. Task side = work management; content side = the publishing record.

## Creating a content entry — match a project, else ask

> Captured 2026-08-13 (Ry, issue #55). When Ry prompts Claude to create a new entry in the
> Content DB:

1. Create from the **New content** default template (never a blank page), per
   `database-templates.md`.
2. **Try to match the entry to an existing project** — the project that produces (or would
   produce) this content — and set the `Wolfpack Projects` relation to it.
3. **If no existing project fits, ask Ry** whether to make a new one, proposing a
   best-guess name in the pattern **"Produce Content XYZ"** (XYZ = the content's name).
   - This is **ask-first, not the `[NEW]` placeholder flow**: the standing permission to
     auto-create `[NEW]`-prefixed placeholder projects applies to *task* linking only
     (`interlinking.md`) and does **not** extend to content entries.
4. If Ry approves the new project, it goes through the normal `notion-create-project` flow
   (template, required properties) — with **`Priority` left empty unless Ry specifies it**.

## Not yet decided / not yet in force

- **Not in the icon legend.** The "Icon & Property Color Legend" Notion page (authoritative
  for icons/colors) does not cover the Content DB yet; the purple calendar icon comes from
  the DB/template, not a legend entry.
- **The produce/promote task pair is expected shape, not enforced.** The producing-project
  link has a defined create flow (above), but nothing checks that the project actually
  contains produce + promote tasks.
