---
name: notion-create-task
description: Create a new Task page in the Wolfpack Tasks database in Notion. Use whenever Ry asks for a new task or a workflow needs one created. Always creates from the default "New task" template — never a blank page — sets the uniform orange grid icon, and links the required Wolfpack Project and Product (deducing when unstated, else creating a minimal "[NEW]"-prefixed placeholder and telling Ry).
---

# Create a Wolfpack Task

Create a new page in the **Wolfpack Tasks** database (data source `collection://372c70e5-c7b4-8065-bb21-000bffa5b708`) from the designated template.

## Preflight — verify you are Main before writing (required)

Before this session's **first Notion write** (and again immediately before anything destructive), fetch the special id `self` and confirm the authenticated user is **Main** (`main@wolfstrategyllc.com`, id `39cd872b-594c-817a-8412-00023f0d7dc8`). **Any other identity is a hard stop** — do not write; tell Ry the connector is mis-authenticated (a re-auth while the browser is signed in as `ryan@` silently rebinds it to Ryan and looks like it succeeded). One check per session suffices; re-verify before destructive operations or whenever attribution looks wrong. Full SOP: `docs/notion-sop/identity-and-attribution.md` (published rule **A6**, issue #35).

**Preferred path (private-repo):** when the `private-repo` MCP server is connected, its `whoami` tool may replace the raw `self` fetch (`notion.is_main` true = Main; anything else is the same hard stop); the raw `self` fetch stays the fallback, and the hook preflight is unchanged.

## Rule 1 — Always use the default "New task" template

Every new task is created from the database's default template **"New task"** (template ID `372c70e5-c7b4-80aa-8ea9-deee9e904b9c`) unless Ry names a different task template explicitly. Never create a blank page in the database.

**Preferred path: private-repo.** When the `private-repo` MCP server is connected (tool `notion.create_task` listed), call it instead of steps 1–3 below. You still resolve the links (Rule 4) and pass how: `project` / `product` each `{resolution: "stated" | "deduced", page_id}` or `{resolution: "placeholder", placeholder_name, match_attempted: true}`; plus `task_type` (inferred), and a `body` only with `body_requested_by_user: true` and a one-sentence `body_exit_comment` (Rule 8). The server applies the template, icon, status revert, and exit comment. **Report every `placeholders_created` entry to Ry in the same reply.** The manual steps stay the fallback **only** when the server is absent, or returns `IDENTITY_UNKNOWN` / `NOTION_UNAVAILABLE` **with no `details.page_id`** (nothing was written). If the error carries `details.page_id` / `completed_steps`, a page already exists: never re-create — finish the remaining steps on that `page_id` by hand (or retry with the same `idempotency_key`). Spec: `wolfpackdata/private-repo` `docs/spec/03-tools-identity-and-notion.md`.

Fallback procedure with the Notion MCP tools:

1. Fetch the Wolfpack Tasks data source first — exact property names, Status options, expanded date/checkbox formats. The fetched state carries `default_page_template`; confirm it is the "New task" id above.
2. Create the page in the Wolfpack Tasks data source with `notion-create-pages`, passing `template_id: "372c70e5-c7b4-80aa-8ea9-deee9e904b9c"` **together with** the page's properties. Passing the template id at create time is what applies the template's icon and default structure.
3. Templates and custom `content` can't be passed in the same call — if the task needs body content beyond the template, add it with a follow-up `notion-update-page` (`insert_content`).

## Rule 2 — Icon

**Every task page uses the same icon:** the Notion built-in `/icons/grid-wide-six_orange.svg` (orange grid — the Wolfpack Tasks DB's own icon). The "New task" template normally carries this icon, so creating with `template_id` should apply it — check the template first. If the template turns out to be blank-with-icon-only or the icon doesn't come through, matching it by hand (pass `icon: "/icons/grid-wide-six_orange.svg"`) is an acceptable fallback.

Why uniform: one icon per database means an open browser tab is instantly recognizable as a task page, with no need to remember unique or arbitrary per-page icons (this principle applies across Projects, Tasks, Products, and Clients). Ry's rationale for orange: *"tasks tap into our creativity, bringing ideas to the material world."*

## Properties

Schema (see `docs/notion-sop/databases.md` / fetch the data source for current state): `Task name` (title), `Status`, `Priority`, `Task type` (multi-select), `Due date`, `Assignee`, `Last edited time` (auto), `Created by` / `Last edited by` (system — see below), relations `Wolfpack Projects`, `Wolfpack Products`, `Wolfpack Content DB`, GitHub URL properties `GitHub Issue`, `GitHub PR`.

**`Created by` / `Last edited by` are system-managed — never write them.** They are set automatically by the acting identity (Claude operates as the **Main** Notion account). `Created by` records *who created the page*, **not** *who completed the work* — it does not replace the `AI Done` / `Done` split in Rule 7. Full SOP: `docs/notion-sop/identity-and-attribution.md`.

### Rule 3 — Priority defaults to empty

**Leave `Priority` empty unless the request states one.** Never infer a priority — in particular, never assign `High` (or any value) on your own judgment. The only exception: Ry explicitly asks you to judge the priority yourself. (Rule set 2026-07-09; the same day all `Medium` priorities were bulk-cleared — Medium had been acting as a meaningless default.)

### Rule 4 — Every task links to a Project AND a Product (required)

Both `Wolfpack Projects` and `Wolfpack Products` must be set on every new task. Full SOP: `docs/notion-sop/interlinking.md`. Resolution order for each link:

1. **Stated** — the request names the project/product → use them.
2. **Deduced** — scan the **non-complete projects** (Wolfpack Projects whose `Status` is **not in the Complete group** — i.e. not `Done`, nor `AI Done` where that option exists) and the products (all of Wolfpack Products) and match on the task's subject. A deduced project's own `Wolfpack Products` relation is a strong signal for the product link.
3. **Created as a `[NEW]` placeholder** — if either can't be confidently matched to an existing page, **create one and link it** — don't stop to ask. A best-guess name prefixed **`[NEW] `**, from the designated template (via `notion-create-project` / `notion-create-product`), **minimal**: only confidently-deducible properties filled, the rest left empty for Ry (a product whose audience isn't deducible takes the **internal** template, flagged). **Tell Ry in the same reply** that the placeholder was made — the prefix is his review flag; he renames (dropping `[NEW]`) or re-points the link.

This placeholder permission is **task-linking only**, and only **after** genuinely trying steps 1–2. Ry explicitly saying "make a new project" / "make a new product" remains direct permission — the page gets its real name, no prefix. Full SOP: `docs/notion-sop/interlinking.md`.

(The `Wolfpack Projects` relation also drives the per-project filtered task view inside each project page; `Wolfpack Products` feeds the product's `Tasks Tracker`.)

### Rule 5 — Numeric prefixes on ordered groups of tasks

When creating (or editing) a **group of tasks together** that has an **ideal / recommended order to do them**, prefix each task name with its sequence number (`1. `, `2. `, …) so the intended order is obvious at a glance. This is the main case for task numbering.

- **Only when the order is obvious.** If a batch has no natural sequence, don't number it — a number is not required.
- **This is mainly a batch convention.** It applies to groups of tasks added or edited all at once, not to a single one-off task (which normally gets no number).
- **Don't scan a project's existing tasks for numbers by default.** Do not query a project's task list just to check for, or continue, an existing numbering scheme before adding tasks — only do that when Ry asks for it, or when sibling numbering is already evident in front of you (in which case follow that existing style rather than inventing a new one).

### Rule 6 — GitHub links are optional (`GitHub Issue` / `GitHub PR`)

Tasks link GitHub work through two URL properties — `GitHub Issue` and `GitHub PR` — each holding **exactly one link** (the primary issue/PR), or staying empty (Ry, 2026-07-21, #37). A task touching several issues/PRs links the primary one; the rest belong in the task body. Set them to the real issue/PR whenever the task has one, but **not every task needs an issue** — leave them empty when there's no GitHub work. Full SOP: `docs/notion-sop/github-linking.md`; the dedicated `notion-link-task-github` skill covers linking an existing task after creation.

### Required vs optional (captured 2026-07-10)

- **Required:** `Task name`; `Wolfpack Projects` **and** `Wolfpack Products` (Rule 4).
- **Claude infers it:** `Task type` — infer the appropriate tag(s) from the request's subject and set them. Options and their color semantics are in `docs/notion-sop/icon-legend.md` (orange = creative/project work: Build/Fix/Polish/QA/Planning/Documentation · blue = research: Research · green = client-facing: Client Interaction · red = internal ops: Marketing/Admin). Don't leave it empty and don't ask; use your judgment.
- **Template default — leave it on create:** `Status` comes in as **Not started** from the "New task" template (verified 2026-07-10). That's the intended default; don't clear it at creation — **unless Ry explicitly asks for body content at creation**, in which case writing that body drives **AI Processing** (see the at-creation scenarios in Rule 7). Once you *work* the task, drive the status per Rule 7.
- **Default empty — never guess a value:** `Priority` (Rule 3), `Assignee`, `Due date`, and the GitHub URL links (Rule 6). Set any of these only when the request states it.
  - **`Assignee` in particular: Claude never self-assigns.** Ry uses `Assignee = Main` as his own secondary marker of Claude-completed work, and that signal only works *because* Claude doesn't set it — auto-stamping it would collapse it into a duplicate of `Created by`. Leave it empty unless Ry names an assignee.
- **System-managed — never write:** `Created by`, `Last edited by`, `Last edited time`.

### Rule 7 — Status lifecycle while working a task (not just creating it)

Creating a task leaves `Status` = **Not started** (above). Once Claude actually *works* a task, it drives the status. Full SOP: `docs/notion-sop/task-status-lifecycle.md`.

**Preferred path: private-repo.** When the `private-repo` server is connected, drive every transition below with `notion.transition_task`: `phase: "start"` with `in_play_reason` and `trigger` (`body_edit` / `comment` / `external_work`; `trigger_comment_posted: true` when your comment was the trigger), then `phase: "end"` with `intent` (`complete` / `pause`), a one-sentence `comment`, and optionally `on_gate_failure: "downgrade"`. The server posts the timestamped comments, runs the completion gate, the `Not started` revert, and the project cascade, and never sets `Done`; you still judge scope and write the comment text. The manual steps below stay the fallback.

- **Only for a task already in play** — one Ry points you at, one tied to the branch/PR/issue you're working, or one you opened to work it. Never search Notion for a task to status, and never create one just to track work.
- **Task-first for same-session work.** When Ry asks you to create a task *for work you're doing in the same session*, create the task **first**, not last: create at **Not started**, flip to **AI Processing** when the work begins, **AI Done** when it's finished — so the status tracks the work live. **Never backfill** by creating the finished-work task and stamping **AI Processing** → **AI Done** in one pass; that makes the status cosmetic. This is not the prohibition above — a task Ry *explicitly asks for* is exactly the one that should drive the status; the refinement is only *ordering* (make it first). Watch for cues like "make the task **and then** process this."
- **Every transition carries a comment** on the task — the status says *that* you acted, the comment says *what you did*. A silent status flip is an incomplete transition. Full comment SOP: `docs/notion-sop/comments.md`.
- **Start advancing it → `AI Processing`.** Fire it the moment you begin working an **existing** task, whichever comes first: you **edit its body or post/reply to a comment on it**, **or** you go **off doing its work** (code, GitHub, files). Applies **regardless of current status** — touching the body/comments of an `AI Done` / `Done` task **reopens** it to `AI Processing`. **Reading** it as reference doesn't flip it, and **metadata-only** edits (a relation, `Priority`, `Task type`, a GitHub link) don't either; a **brand-new** task created **without a body** stays `Not started` through creation and flips only when you next work it — **but a body Ry explicitly asks for at creation is a body edit** (published **E1**/**F2**): set **AI Processing** while you write it, then resolve per the end-of-work rule below (with no checked to-do and no inline work-comment it **reverts to Not started**, carrying its exit comment). The governing line is *creating without a body ≠ editing* — see `docs/notion-sop/task-status-lifecycle.md`.
  - **At-creation status scenarios** (synced with published **E1**/**F2**/**F3**, issue #36):

    | Scenario | During creation | After creation |
    |---|---|---|
    | Created, **no body** | `Not started` | Stays `Not started` until next worked |
    | Created **with body Ry asked for** | `AI Processing` while the body is written | Resolve by the end-of-work rule: nothing substantive → **revert to `Not started`** (+ exit comment); a checked to-do / inline work-comment → `In progress` (or `AI Done` if complete) |
    | Created with a body Ry **didn't** ask for | — | Forbidden (Rule 8) |
    | Property-only edits later (relation, `Priority`, links) | — | No flip |
  - 💬 **The flip carries one page-level comment**, timestamped, **one sentence or less** — *"**2026-07-14 11:45 AM PT** — Working this task end to end."* When the trigger *is* a comment (a reply or work note), that comment counts — don't also post a redundant start comment.
- **While working → comment only when it carries information:** a step finished **with substance to report**, a question, a **new assignment**, a **link to a page you created**. **Never a bare "done."** Anchor **inline** where the page has body text (`selection_with_ellipsis` needs *existing* text); **page-level** when it's empty — which is the default, since this template creates no body. **Never add body content just to manufacture an anchor** (but see Rule 8 — that is *not* a ban on task bodies). No mid-work comments at all is a normal session.
- **Finish → `AI Done`** if you completed it, **or `In progress`** if it's not fully done but done-for-now. **"Completed it" is an objective test — run the completion gate first.**
  - **Completion gate (before `AI Done`):** every **to-do checkbox in the task body** must be checked (a to-do = any checkbox block anywhere in the body, incl. nested; check each off as you finish the work it names — the gate reads checkbox state). If any is still unchecked: **finish the ones within the scope Ry asked for**, but for anything genuinely **out of scope, blocked, or a judgment call, don't do it on your own initiative** — set **In progress**, tell Ry in chat what remains, and **list the specific outstanding to-dos in the end comment**. AI Done only when nothing is left unchecked (or there are no to-dos). *(Subtasks: the Tasks DB has no subtask relation yet; when one exists, extend the gate to require every subtask be in the Complete group too.)*
  - 💬 **Post a second page-level comment** (not inline), timestamped, **one sentence or less**, on **either** end state. On `AI Done`, state the completion; on `In progress`, state **what remains and why it stopped** (naming the outstanding to-dos), linking any follow-up task.
  - **Cascades to the linked project (added 2026-08-10, #53).** The moment you resolve the task's `Status` to `In progress`, `AI Done`, or `Done` (not the transient `AI Processing` start flip), check its linked **Wolfpack Project** — if that project's `Status` is still `Not started`, set it to `In progress` too, with a one-sentence page-level comment on the *project* naming the triggering task. **One-way:** it never reverts even if this task later does (including a `Not started` revert), and a project already past `Not started` is left alone. Fires only on transitions **you** make — there's no background watcher scanning for stale `Not started` projects. Full SOP: `docs/notion-sop/task-status-lifecycle.md` (published **F8**).
- **Timestamps:** `2026-07-14 3:42 PM PT` — plain text, always `PT`. ⚠️ The dev box's clock is **UTC**; convert with `[System.TimeZoneInfo]::ConvertTimeBySystemTimeZoneId([datetime]::UtcNow, 'Pacific Standard Time')` rather than reading `date`.
- **`AI Done` means done.** It is terminal and fully complete — a provenance marker (Claude did it), **not** "pending review" or "awaiting sign-off." Never treat an `AI Done` task as outstanding work, and never call a project unfinished because its remaining tasks are `AI Done`.
- **Never set `Done`** — that option is how Ry marks tasks *he* completed. `AI Done` and `Done` are equally complete (both live in the **Complete** group); `AI Done` does not need to be promoted to `Done`.

### Rule 8 — The task body: empty by default, written on request

**A task's body is empty by default.** The *New task* template creates none, and you add none
**on your own initiative** — an unasked-for section appearing on Ry's task page is noise.

**But Ry overrides that default often.** When he **asks for body content** — supplying it, or
prompting you to generate it — **write it.** A prompt like *"make a task for X and write the
spec in it"* or *"…with the test steps in the body"* is a **normal, frequent** shape of
request. It is **not** an exception to apologize for, hedge about, or decline.

- **Mechanically:** a template and custom `content` **can't be passed together**. Create with
  `template_id` + properties, then add the body with a follow-up `update-page`
  (`insert_content`).
- **The only body you must never write is one Ry didn't ask for.** In particular, never invent
  a body just to manufacture an inline-comment anchor (Rule 7) — take the page-level comment
  instead.
- **A body makes inline comments available.** Once a task has one, mid-work notes anchor to the
  relevant lines rather than the page.

Published rule: **E7**. Full SOP: `docs/notion-sop/comments.md`.
