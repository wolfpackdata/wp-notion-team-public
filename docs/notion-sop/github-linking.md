# Notion ↔ GitHub linking

## Project → GitHub repository

> Decision (2026-07-09): projects link to their GitHub repo via a **`Repository URL`** property (type URL) on the Wolfpack Projects database, visible on project pages in the property group.

| Detail | Value |
|---|---|
| Property name | `Repository URL` |
| Property type | URL |
| Added | 2026-07-09 (snapshot duplicate of the DB taken first, per safety net) |
| Page visibility | New properties show in the page property list by default; placement/order within a pinned property group is arranged in the Notion UI (Customize layout) — not settable via MCP |

## Product → GitHub repository

> Decision (2026-07-10): products link to their GitHub repo via a **`Repository URL`** property (type URL) on the Wolfpack Products database — the same property name/type as on Wolfpack Projects.

**Hard constraint — every *code* product is associated with exactly one repository.** A product that **has a codebase** maps to a single repo (not zero, not many). That repo may **change rarely** — only for a massive shift outside a normal product update (e.g. a full rewrite/re-platform), never as part of routine work — but at any moment the value is exactly one URL. **Non-code products have no `Repository URL` (leave it blank):** merchandise, media channels, training programs, and consultant engagements (hourly/monthly) don't have a codebase. `Product Type` is a strong hint but not a clean rule — `Application` always has a repo; `Merchandise` / `Media Channel` / `Training Program` / `Consultant Hourly|Monthly Project` normally have none; **`Business Foundation` is mixed** (internal tooling like *WP Notion Skills & Agents* has a repo → `wp-notion-team`; a *Sales Pitch* or *Public Profile* does not). Decide by "does this product have a codebase," not by type alone.

Because of this, `Repository URL` is **required when creating a code product** (deduce from the product's projects/subject, else ask Ry with a best guess) and **left blank for non-code products**. Never invent a URL; if a code product's repo doesn't exist yet, leave it blank and flag it rather than guessing.

| Detail | Value |
|---|---|
| Property name | `Repository URL` |
| Property type | URL |
| Added | 2026-07-10 (snapshot duplicate `bak_Wolfpack Products_20260710_1459` taken first, per safety net) |
| Cardinality | **Exactly one** repo per *code* product (hard constraint); non-code products leave it blank; may change rarely for major re-platforms only |
| Required on create? | **Yes for code products** — deduce, else ask Ry with a best guess (never invent a URL). Blank for non-code products |

Relationship to the other links: a product's `Repository URL` is the product-level pointer to its codebase; a project's `Repository URL` (Projects DB) is the project-level pointer. A project that belongs to a product with a repo normally inherits that same repo. Tasks still point at specific issues/PRs via `GitHub Issue` / `GitHub PR` (below).

## Task ↔ GitHub issue/PR

> Convention (per user-level CLAUDE.md, authoritative): tasks connect to GitHub work through **two separate URL properties** on the Wolfpack Tasks database — `GitHub Issue` and `GitHub PR`. Each holds **exactly one link** (or is empty). **Cardinality decided by Ry 2026-07-21** (codex finding `codex-7a1fd36d`, issue #37): the earlier "one or more newline-separated links" model is **retired** — a scalar URL property is a poor home for a list, and Ry doesn't want multi-URL support. A task touching several issues/PRs links the **primary** one; the rest belong in the task body. **Not every task needs an issue** (leave the properties empty when there's no GitHub work).
>
> This supersedes the earlier ideas of a single unnamed URL property and, later, GitHub-connection-backed properties (see PLAN.md history): the final model is the two plain URL properties below.
>
> **Why not Notion's official GitHub properties:** direct/official GitHub-connection linking is currently **not working** (appears to be a Notion-side bug). The two plain URL properties are the **deliberate standard**, not a stopgap (published **G3**) — issue #2, which tracked revisiting the official properties, was closed by Ry 2026-07-21.

| Detail | Value |
|---|---|
| Property names | `GitHub Issue`, `GitHub PR` (two separate properties) |
| Property type | URL (each) |
| One task ↔ many issues/PRs? | **No — exactly one link per property** (Ry, 2026-07-21, #37). Link the primary; further links go in the task body |
| Required? | No — set when the task has GitHub work; not every task needs an issue |

Verified live via the Notion MCP on 2026-07-10: the Wolfpack Tasks data source carries `GitHub Issue` and `GitHub PR`, both URL type. **Their live helper descriptions still say "one or more … separate with new lines" and predate the single-URL decision** — property descriptions are not editable via the MCP (tried 2026-07-21), so Ry updates them in the Notion UI (suggested copy: *"Paste exactly one link — the primary GitHub issue/PR; further links go in the task body."*). Legacy data: 8 tasks created before 2026-07-21 still carry newline-joined multi-links; they are grandfathered, not a pattern to copy.
