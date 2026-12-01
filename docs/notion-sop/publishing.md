# Publishing the SOP to Notion

The SOP has to be readable by more than Claude Code. Notion Agent **Instructions are just a Notion page**, so one canonical page in the workspace can serve Notion AI, Claude (desktop/web/mobile via the Notion connector), and humans — plus **Codex** (CLI and VS Code extension, validated 2026-09-03, #71) and — **planned/experimental**, still not validated — ChatGPT the chat product (#40) — from a single source.

This doc is the procedure for creating and updating that page. **Every SOP change in this repo pushes the applicable part to the page** (see [The sync rule](#the-sync-rule)).

## The published pages

| Page | Notion ID | Mirror in this repo |
|---|---|---|
| **Wolfpack Notion SOP** | `39dc70e5-c7b4-8107-8ab8-e2f2de4603b8` ([open](https://app.notion.com/p/39dc70e5c7b481078ab8e2f2de4603b8)) | `docs/notion-sop/published/wolfpack-notion-sop.md` |
| Icon & Property Color Legend | `399c70e5-c7b4-80b1-8682-d1c976143980` | `docs/notion-sop/icon-legend.md` (prose mirror, not a publishable payload — see [Two kinds of mirror](#two-kinds-of-mirror)) |

Both live in the **Wolfpack Document Hub** database (`collection://387c70e5-c7b4-80d8-823b-000b7026cf3e`), `Category = Notion SOP`, created from its default **New doc** template (`387c70e5-c7b4-808e-b0a3-f2f194030f3d`), carrying the Document Hub's uniform icon `/icons/document_red.svg`.

## Two kinds of mirror

- **Publishable mirror** (`published/*.md`) — the file **is** the page. Its body below the frontmatter is the exact Notion-flavored-markdown payload that gets pushed. Diffs are meaningful; the file is the source of truth.
- **Prose mirror** (the other `docs/notion-sop/*.md`) — a working reference for skill development, written for readers, not for Notion. It is *not* pushed anywhere.

Only the publishable mirror is covered by the sync rule below.

## Anatomy of a publishable mirror

YAML frontmatter, then the body. **The body is everything after the closing `---` of the frontmatter** — it is passed to Notion verbatim, `---` dividers inside it included.

```yaml
---
notion_page_id: <uuid>            # the live page — the publish target
notion_page_url: <url>
parent_data_source: collection://...   # only needed to re-create the page
parent_database: Wolfpack Document Hub
template_id: <uuid>               # the New doc template (SOP rule C1)
template_name: New doc
icon: /icons/document_red.svg
properties:                       # database properties on the page
  Doc name: Wolfpack Notion SOP
  Category: ["Notion SOP"]
sop_version: 1.0.1
---
```

Body rules:

- **Notion-flavored Markdown**, not GitHub markdown. Read the spec first — it is an MCP resource, `notion://docs/enhanced-markdown-spec`, read via the MCP resource interface (**not** by fetching that URI as a URL). Callouts, `<details>`, tables, and column layouts are XML-ish blocks; **indent their children with tabs**.
- **No page title in the body.** The title is the `Doc name` property.
- Keep it **short enough to be an Instructions page** — it is prepended to every agent conversation. Rules, not narrative; one rule per line, each with a stable ID (`A1`, `F4`). The IDs are the point: they let a reviewer say "you broke F4" and let any of the three assistants cite the same rule.

## Updating the page (the normal path)

1. **Edit the mirror** in this repo. Never hand-edit the Notion page — the page is a build artifact, and a hand-edit is overwritten on the next publish.
2. Push the change with the Notion MCP. Prefer a **targeted** edit over a full replace:

   - **Targeted** (a rule changed, a section added):
     `notion-update-page` → `command: "update_content"` with `content_updates: [{old_str, new_str}]`.
   - **Full replace** (the page was restructured):
     `notion-update-page` → `command: "replace_content"` with `new_str` = the entire mirror body.

3. **Verify** with `notion-fetch` on the page id: content landed, icon still `/icons/document_red.svg`, `Category` still `Notion SOP`.
4. Commit the mirror change with the SOP change, in the same PR. The repo diff **is** the changelog for the page.

### Round-trip is not byte-exact — and that's fine

Notion normalizes some markdown on save: bold runs that wrap an inline-code span come back split (`**Never infer **` + `` `Priority` ``), and a coloured `<span>` around mixed formatting comes back as two spans. This is cosmetic, deterministic, and renders correctly.

So: **the flow is one-way, repo → Notion, always.** Never fetch the page and write it back over the mirror — that would import Notion's normalization noise into the source of truth. Compare semantically, not byte-for-byte.

## Creating the page (or re-creating it)

Only needed if the page is lost, or for a new publishable page. Follow SOP rule **C1** — from the template, never blank:

1. `notion-create-pages` with `parent: {type: "data_source_id", data_source_id: "<parent_data_source>"}`, `template_id: "<template_id>"`, and `properties` from the frontmatter. Do **not** pass `content` alongside a template — Notion rejects the combination.
2. The template arrives with its own scaffold body (`Background` / `Analysis` / `Recommendations` / `Implementation`). Replace it: `notion-update-page` → `replace_content` with the mirror body. The template's icon survives this.
3. Write the new page id and URL back into the mirror's frontmatter, and update the table at the top of this doc.

## The sync rule

> **Whenever the SOP changes, the applicable change is pushed to the Notion page in the same PR.**

A SOP change is any change to: the user-level `~/.claude/CLAUDE.md` Notion section, the six `notion-*` skills, or the reference docs in `docs/notion-sop/`. When one of those lands:

1. Decide whether the change is **in scope for the page**. The page carries the rules an assistant must follow. It does **not** carry repo mechanics, skill implementation detail, MCP tool names, or capture history — those stay in the repo. A change to how a skill *implements* a rule is not a page change; a change to the *rule* is.
2. If in scope, edit `published/wolfpack-notion-sop.md` and publish it, in the same PR as the SOP change.
3. If the change alters a rule's meaning, bump `sop_version` in the frontmatter and in the page's header callout + footer, matching the repo's `CHANGELOG.md` version.

The invariant: **the Notion page never lags the repo.** If they disagree, the repo is right and the page is stale — publish.

## Gotchas

- **Identity.** Publishing is a write to the workspace, so it happens as **Main**. Verify with `notion-fetch` on the id `self` if attribution looks wrong (SOP rule A1).
- **Schema drift.** The page quotes property names and option sets. The **live workspace is authoritative for schema** — if a property is renamed in Notion, the page and the mirror are both wrong. Fix the mirror, then publish.
- **`Category` is a multi-select**, so it's passed as a JSON-array *string*: `"[\"Notion SOP\"]"`.
- **Instructions are per person.** Setting this page as *your* Notion Agent's Instructions does not set it for anyone else, and there is no workspace-wide push. Onboarding is a manual step per person; enforcement that actually binds everyone lives in **structure** (templates, property descriptions, violation views), not in prompts.
