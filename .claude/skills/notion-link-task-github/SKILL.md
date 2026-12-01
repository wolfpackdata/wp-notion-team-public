---
name: notion-link-task-github
description: Link an existing Wolfpack Task in Notion to a GitHub issue and/or pull request. Use when Ry asks to connect a task to GitHub work, or when a workflow needs a task's GitHub Issue / GitHub PR set. Writes the two URL properties on the Wolfpack Tasks database; does not create tasks.
---

# Link a Wolfpack Task to GitHub

Connect a task in the **Wolfpack Tasks** database (data source `collection://372c70e5-c7b4-8065-bb21-000bffa5b708`) to its GitHub issue and/or pull request. This skill only sets the link properties on an existing task — to create a task, use `notion-create-task`.

## Preflight — verify you are Main before writing (required)

Before this session's **first Notion write** (and again immediately before anything destructive), fetch the special id `self` and confirm the authenticated user is **Main** (`main@wolfstrategyllc.com`, id `39cd872b-594c-817a-8412-00023f0d7dc8`). **Any other identity is a hard stop** — do not write; tell Ry the connector is mis-authenticated (a re-auth while the browser is signed in as `ryan@` silently rebinds it to Ryan and looks like it succeeded). One check per session suffices; re-verify before destructive operations or whenever attribution looks wrong. Full SOP: `docs/notion-sop/identity-and-attribution.md` (published rule **A6**, issue #35).

**Preferred path (private-repo):** when the `private-repo` MCP server is connected, its `whoami` tool may replace the raw `self` fetch (`notion.is_main` true = Main; anything else is the same hard stop); the raw `self` fetch stays the fallback, and the hook preflight is unchanged.

## Rule 1 — Two URL properties: `GitHub Issue` and `GitHub PR`

Tasks link GitHub work through **two separate URL properties** on the Wolfpack Tasks database:

| Property | Holds |
|---|---|
| `GitHub Issue` | **Exactly one** GitHub issue URL (the primary), or empty |
| `GitHub PR` | **Exactly one** GitHub pull-request URL (the primary), or empty |

- **One link per property — never several** (Ry, 2026-07-21, issue #37; published rule **G1**). A task touching multiple issues/PRs links the **primary** one; further links belong in the task body (when Ry asked for one), not the property.
- Keep it pointed at the **real** issue/PR whenever the task has one.
- **Not every task needs an issue.** Leave a property empty when there's no corresponding GitHub work — don't invent a link.

> These are plain URL properties (per user-level CLAUDE.md, authoritative). This supersedes an earlier connection-backed-property approach — see `docs/notion-sop/github-linking.md` and PLAN.md history. Verified live via MCP on 2026-07-10 (both present, URL type); still re-confirm against the fetched data-source schema before writing in case the schema has since changed.

## Procedure

1. Fetch the Wolfpack Tasks data source (confirm the exact property names `GitHub Issue` / `GitHub PR` and that they are URL type).
2. Identify the target task page (by name/relation, or the id supplied in the request).
3. Set the property/properties with `notion-update-page` — **a single URL per property**. If the task already carries a different link, don't silently overwrite it: confirm with Ry which one is the primary (the old link can move into the body if it's worth keeping). Never join multiple URLs with newlines — that model is retired (#37).

## Scope

- Does **not** create tasks, projects, or products.
- The reverse direction (Project → repo) uses the `Repository URL` property on Wolfpack Projects — see `notion-create-project` and `docs/notion-sop/github-linking.md`.
