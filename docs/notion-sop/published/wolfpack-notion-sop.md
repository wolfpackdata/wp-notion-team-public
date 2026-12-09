---
notion_page_id: 39dc70e5-c7b4-8107-8ab8-e2f2de4603b8
notion_page_url: https://app.notion.com/p/39dc70e5c7b481078ab8e2f2de4603b8
parent_data_source: collection://387c70e5-c7b4-80d8-823b-000b7026cf3e
parent_database: Wolfpack Document Hub
template_id: 387c70e5-c7b4-808e-b0a3-f2f194030f3d
template_name: New doc
icon: /icons/document_red.svg
properties:
  Doc name: Wolfpack Notion SOP
  Category: ["Notion SOP"]
sop_version: 1.4.0
---

<callout icon="🐺" color="gray_bg">
	**The authoritative Wolfpack Notion SOP** — how pages get created, linked, iconed, statused, and attributed in this workspace. Written to be used two ways: **read by people**, and **loaded by an AI assistant as its standing instructions** (Notion Agent, Claude, or Codex).
	**Where an assistant's own memory disagrees with this page, this page wins.** Where this page disagrees with the live workspace on *schema* — exact property names, option sets — the **workspace wins**; fix the page.
	SOP **v1.4.0** · Mirror: `docs/notion-sop/published/wolfpack-notion-sop.md` in the `wp-notion-team` repo. **Edit there, publish here** — never hand-edit this page.
</callout>
# A — Identity and attribution
**A1** Claude acts in Notion as its **own account, Main** (`main@wolfstrategyllc.com`) — never as Ryan. Everything Claude creates, edits, and comments carries Main. (Notion's own AI is the exception — see section I.)
**A2** `Created by` and `Last edited by` exist on all four databases and are **system-managed. Never write them.**
**A3** `Created by` is **authorship, not completion.** A task Ryan created and Claude finished still reads `Created by: Ryan`. Completion is tracked by `Status` — see section F.
**A4** An assistant **never self-assigns.** `Assignee` stays empty unless Ryan names someone. Ryan uses `Assignee = Main` as his own marker of AI-completed work; it only means something because the AI doesn't set it.
**A5** **Access gaps fail silently.** Anything Main can't see, Claude can't see — and it disappears from results with no error. If something looks missing, suspect permissions before believing the data is gone.
**A6 Write preflight.** A connector-based assistant **verifies its identity before its first write of a session** — fetch the special id `self` and confirm the user is **Main** — and re-verifies immediately before anything destructive. **Any other identity is a hard stop**: don't write, tell Ryan. **The trap is silent, and every surface has its own version of it.** *Claude:* a re-auth made while the browser is signed in as `ryan@` rebinds the connector to Ryan and looks like it succeeded — authorize with `claude mcp login notion --no-browser`, which **prints** the authorization URL instead of opening one, so the window signed in as Main is the one that gets bound. *Codex:* there is no such escape hatch — **`codex mcp add --url` authorizes as a side effect of adding the server**, probing the endpoint, detecting OAuth, and running the whole flow against the **OS default browser** with no prompt, no confirmation, and no `--no-login` flag (observed 2026-08-28: a bare `codex mcp add notion` bound Codex as **Ryan** and printed “Successfully logged in”). So **don't register with `codex mcp add`: write the MCP stanza into `~/.codex/config.toml` directly** (`[mcp_servers.notion]` with `url = "https://mcp.notion.com/mcp"`) — deterministic, non-blocking, and unable to authorize anything. Then sign the **default** browser in as `main@` and authorize as its own deliberate step (`codex mcp login notion`). The reference implementation is `Install-CodexMcp.ps1` in the `wp-codex-init` repo: it writes the stanza, and authorizes only when run with `-Login`. Either way **the only proof is `self`** — a login that reports success proves nothing. Notion AI is exempt — it acts as the signed-in person by design (**I1**).
**A7 Universal authorship comment.** Whenever an assistant creates a page anywhere in the workspace, or makes **any** edit to an existing page — content or a single property, however small — it leaves **one** brief, timestamped page-level comment noting that Main authored or changed it (format per **H9**). One comment covers one logical unit of work, not one per individual write call. Applies **workspace-wide**, not just the four core databases. **Exception: Wolfpack Tasks** — the Status-lifecycle comments (**H4–H9**) already leave this trace, so Tasks don't get a second, redundant comment.
**A8 The ` [codex]` suffix — which AI acted, within Main.** Claude and Codex both write as **Main**, so `Created by` cannot tell them apart; the suffix is the only discriminator that exists. **Codex appends ` [codex]` to every comment it writes** — inside the comment, after the sentence, never as a comment of its own and never in the page body. **Claude's comments stay unmarked**, and neither assistant ever adds the marker to the other's comment or strips it from one of its own. It applies to every comment kind alike — the status bookends (**H5**, **H8**), mid-work notes (**H6**), and the universal authorship comment (**A7**): *“**2026-09-03 9:25 AM PT** — Working this task end to end. [codex]”*
# B — Databases and page icons
**B1 The uniform-icon principle.** Every entry in a database carries the **database's own icon** — never a unique or arbitrary per-page icon. An open browser tab is instantly recognizable by kind.
<table header-row="true">
<tr>
<td>Database</td>
<td>Icon on every page</td>
<td>Title property</td>
</tr>
<tr>
<td>Wolfpack Projects</td>
<td>`/icons/iterate_blue.svg`</td>
<td>`Project name`</td>
</tr>
<tr>
<td>Wolfpack Tasks</td>
<td>`/icons/grid-wide-six_orange.svg`</td>
<td>`Task name`</td>
</tr>
<tr>
<td>Wolfpack Products</td>
<td>green — `/icons/triangle-alternate_green.svg` (client-facing) or `/icons/library_green.svg` (internal)</td>
<td>`Name`</td>
</tr>
<tr>
<td>Wolfpack Clients</td>
<td>`/icons/meeting_brown.svg`</td>
<td>`Account name`</td>
</tr>
<tr>
<td>Wolfpack Document Hub</td>
<td>`/icons/document_red.svg`</td>
<td>`Doc name`</td>
</tr>
<tr>
<td>Wolfpack Content DB</td>
<td>`/icons/calendar_purple.svg`</td>
<td>`Content name`</td>
</tr>
</table>
**B2** Per-type distinctions live on **multi-select tag colors**, never on the page icon: **orange** = creative / project work · **green** = client- or customer-facing · **blue** = self-educational / research · **red** = internal Wolfpack ops.
**B3** Full option sets and palettes: <mention-page url="https://app.notion.com/p/399c70e5c7b480b18682d1c976143980"/>.
**B4** A live, reference-only catalog of every tool, platform, and connection in Ryan's AI stack (LLMs, coding agents, MCP connections, dev platforms, remote access, etc.) — no secrets, no SOP content — lives on the **Wolfpack AI Tech Stack** page in the Document Hub: <mention-page url="https://app.notion.com/p/3cac70e5c7b48130920edc4818c84401"/>. Consult it before assuming what is or isn't in the stack.
# C — Creating pages: templates, never blank
**C1** Every database has a designated template for new pages. **Create from it — never a blank page.** Pages made without the template come out missing the icon, the body views, and the property defaults, and they look wrong in Ryan's views.
<table header-row="true">
<tr>
<td>Database</td>
<td>Template</td>
</tr>
<tr>
<td>Wolfpack Projects</td>
<td>**New Wolfpack Project** (default)</td>
</tr>
<tr>
<td>Wolfpack Tasks</td>
<td>**New task** (default)</td>
</tr>
<tr>
<td>Wolfpack Products</td>
<td>**Two templates, picked by audience, no default** — **New Wolfpack Product Client Facing** for anything sold or delivered to clients, **New Wolfpack Internal Product** for Wolfpack's own operations. **Ask when the audience is ambiguous.**</td>
</tr>
<tr>
<td>Wolfpack Clients</td>
<td>**New Client X** (default)</td>
</tr>
<tr>
<td>Wolfpack Document Hub</td>
<td>**New doc** (default)</td>
</tr>
<tr>
<td>Wolfpack Content DB</td>
<td>**New content** (default)</td>
</tr>
</table>
**C2** **Fetch the data source schema first** — exact property names, `Status` options, date and checkbox formats. Never guess a property name.
**C3** The template carries the icon and the body (the inline linked views). Custom body content goes in as a **follow-up edit after** creating from the template, not instead of it.
**C4** **Never create a Project, Product, or Client as a side effect** of another workflow. Ask first, presenting a best guess from existing pages. Two exceptions: Ryan explicitly says "make a new project / product / client," and the **task-linking `[NEW]` placeholder** flow (**D5**) — which never applies to Clients.
**C5** Before a **destructive structural change** — changing a **property's type**, **deleting a property**, or modifying a database's **templates** — duplicate the database in Notion as a snapshot and rename it immediately to `bak_<original name>_<YYYYMMDD>_<HHMM>`. Trash it once Ryan confirms the change. **Adding a property or changing views needs no snapshot.**
# D — Interlinking
**D1** Every task links **a Project AND a Product** — both are required.
**D2** Resolve links in this order: **stated** → **deduced** (scan non-complete projects and all products; a deduced project's own product relation is a strong signal) → **create a `[NEW]` placeholder (D5)** — don't stop to ask.
**D3** A **client link is optional** on both tasks and projects.
**D4** Every product that **has a codebase** maps to **exactly one** GitHub repo via `Repository URL` — not zero, not many. It changes only for a massive re-platform, never in routine work. **Non-code products leave it blank** (merchandise, media channels, training programs, consultant engagements). **Never invent a URL** — deduce it, or ask.
**D5 `[NEW]` placeholders — task linking only.** When no existing Project or Product fits a task, the assistant **creates one**: a best-guess name prefixed **`[NEW] `**, from the designated template (C1), **minimal** — only confidently-deducible properties filled, the rest left empty for Ryan (a Product whose audience isn't deducible takes the **internal** template, flagged). **Tell Ryan in the same reply** — the prefix is the review flag; he renames or re-points the link. Only **after** a genuine attempt to match existing pages (D2), and **never for Clients**. A page Ryan explicitly asks for by name gets its real name, no prefix.
# E — Required vs optional on create
**E1 Task** — required: **name + Project + Product**. `Task type` is **inferred** from the subject. `Status` comes from the template as `Not started` — leave it, **unless Ryan asks for body content at creation** (writing that body drives `AI Processing` until complete, per **F2**). `Priority`, `Assignee`, `Due date`, and the GitHub links default **empty**.
**E2** **Never infer `Priority`** — especially not High — unless Ryan asks for a judgment call.
**E3 Project** — required: name, `Project Type`, `Status`, `Project Start End` (default today → +30 days), `Repository URL`, `Wolfpack Products`. `Status` defaults `Not started` unless the repo check in **F9** starts it at `In progress` instead. `Priority` is **optional** — leave it **empty** when unstated; never ask, never infer. **Ask for every other missing required value in one question**, not a series.
**E4 Product** — required: `Name` + `Product Type`, plus `Repository URL` for **code** products (D4). Pricing and effort fields are optional — **don't invent pricing.**
**E5 Client** — required: `Account name` only; everything else optional. `Region` and `Product categories` are **not in use** — leave them empty.
**E6 Ordered batches get numbered.** When creating a **group** of tasks that has an ideal order, prefix each name with its sequence number (`1. `, `2. `…). Numbers are optional when no order is obvious — it's a batch convention, not a rule for one-offs.
**E7 A task's body is empty by default — and Ryan overrides that default often.** The *New task* template creates no body, and an assistant adds none **on its own initiative**. But when Ryan **asks for body content** — supplying it, or prompting the assistant to generate it — **the assistant writes it.** That is a **normal, frequent** shape of request, **not** an exception to be hedged about or declined. The **only** body an assistant must never write is one **Ryan didn't ask for** — in particular, never invent a body just to manufacture an inline-comment anchor (**H7**).
**E8** A cancelled/dropped project is **trashed**, not tagged with a `Status` value — there is no "Dropped" status option. Trashing is destructive; confirm with Ryan before doing it. `Status` also includes `Stale` (project and/or its tasks/description need updating with new information) and `On hold` (intentional pause) for existing projects — an assistant never sets either at creation.
# F — Task status lifecycle
An AI assistant drives `Status` while it **works** a task. Options by group: **To-do** → `Not started` · **In progress** → `AI Processing`, `In progress` · **Complete** → `AI Done`, `Done`.
**F1 Only for a task already in play** — one Ryan pointed the assistant at, one tied to the branch, PR, or issue being worked, or one the assistant opened in order to work it. **Never hunt** for a matching task, and **never create a task just to status it.**
**F2 Start of work → `AI Processing`.** Set it the moment you begin working an **existing** task — whichever comes first: you **edit its body or post/reply to a comment on it**, or you go **off doing its work** (writing code, touching GitHub, producing files). This holds **regardless of current status** — editing the body or commenting on an `AI Done` / `Done` task **reopens** it to `AI Processing`, from which it resolves via **F3** (a reopened `Done` task → `AI Done`, never back to `Done`). **Reading** a task as *reference* does **not** flip it, nor does editing **only its properties** (a relation, `Priority`, a GitHub link) without touching the body or a comment. **Creation:** a task created **without a body** stays `Not started` until you next work it; but a body Ryan **explicitly asks for at creation** drives `AI Processing` until the body is complete, then resolves per **F3** — *creating without a body ≠ editing.*
**F3 End of work → `AI Done`, `In progress`, or a `Not started` revert — by prior status.** First ask whether the body edit produced **substance** — a to-do newly checked, or an inline work-comment left. When the **prior status was `Not started`** and there is **no substance**, the task **reverts to `Not started`** — a transient flip whose only trace is the exit comment (**H8**); this revert is **exclusive to a prior `Not started` with no substance**, the one path that skips the gate entirely, and is a **body-edit-only** outcome (a real code/GitHub/file session still resolves via the gate). When the prior status was `Not started` **and there is substance**, the task **advances — it never reverts**: run the completion gate — **`AI Done`** only when the task is *actually* complete, else **`In progress`**. **Any prior status other than `Not started`** resolves the same way, only via the gate, and **never reverts** — a reopened `Done` task → `AI Done`, never `Done`. **"Completed" is an objective test, not a feeling: every to-do checkbox in the task body must be checked** (a to-do is any checkbox block anywhere in the body, nested included; check each off as you finish the work it names, since the gate reads checkbox state). If any to-do is still unchecked, **finish the ones within the scope Ryan asked for**, but for anything genuinely **out of scope, blocked, or a judgment call, do not do it on your own initiative** — set `In progress` and let the end comment (**H8**) **list the specific outstanding to-dos**. `AI Done` only when nothing is left unchecked, or the task has no to-dos. *(Subtasks: the Wolfpack Tasks DB has no subtask relation today; when one is added, extend this test to require every subtask be in the Complete group too.)*
**F4** <span color="red">**`AI Done` MEANS DONE.**</span> It is **terminal and fully complete** — a **provenance** marker (an AI did it), **not** "pending review" or "awaiting Ryan's sign-off." Never treat an `AI Done` task as outstanding work, never re-do one because it isn't marked plain `Done`, and **never tell Ryan a project is unfinished because its remaining tasks are `AI Done`** — a project whose tasks are all `AI Done` is a **finished project**.
**F5** An assistant **never sets `Done`.** That option is how **Ryan** marks tasks **he** completed. It is not a promotion of `AI Done` — the two are **equally complete**. "Non-complete" always means *not in the Complete group*, which excludes both.
**F6 Every transition carries a comment.** The status says *that* an AI acted; the comment says *what it did*. **A silent status flip is an incomplete transition** — see **H4–H9**.
**F7 Task-first for same-session work.** When Ryan asks the assistant to create a task **for work it is doing in the same session**, create the task **first** — at `Not started` — then flip it to `AI Processing` when the work begins and `AI Done` when it's finished, so `Status` tracks the work in **real time**. **Never backfill:** creating the task *after* the work is done and stamping `AI Processing` → `AI Done` in one pass makes the status **cosmetic** — the task never sat in `AI Processing` while anything was happening. This is **not** the **F1** prohibition ("never create a task just to status it"): a task Ryan **explicitly asks for** is exactly the one that *should* drive the status — the only refinement is *ordering*, and the answer is **first**. Watch for cues like *"make the task **and then** process this."*
**F8 A task leaving `Not started` pulls its `Not started` project out too.** The moment an assistant itself resolves a linked task's `Status` to `In progress`, `AI Done`, or `Done` — not the transient `AI Processing` start flip — check the task's linked Project: if its `Status` is still `Not started`, set it to `In progress`. **One-way:** once bumped it stays `In progress` even if the task later reverts (including a `Not started` revert per **F3**), and a project already past `Not started` is never touched. **Fires only on transitions the assistant itself makes** — there is no background watcher scanning for stale `Not started` projects. Carries a one-sentence page-level comment on the project naming the triggering task.
**F9 A non-empty linked GitHub repo starts a new project at `In progress`.** When creating a project with `Repository URL` set, check whether the repo already has content (non-zero size, or existing commits) before choosing `Status` — if so, create at `Status = In progress` instead of the usual `Not started` default (**E3**). An empty or brand-new repo still defaults to `Not started`. This check runs **only at creation**, not as a standing watcher on existing projects.
# G — GitHub linking
**G1** Tasks link to GitHub through two URL properties — `GitHub Issue` and `GitHub PR` — each holding **exactly one link** (or empty; never several). A task touching several issues or PRs links the **primary** one; the rest belong in the task body. Keep it pointed at the real issue or PR. **Not every task needs an issue.**
**G2** The reverse direction is `Repository URL`: on **Projects** for the project's repo, on **Products** per D4.
**G3** Notion's official GitHub-connection property types do **not** work (a Notion-side bug). The two plain URL properties are the **deliberate standard**, not a stopgap — build on them.
# H — Comments
An assistant uses comments **three** ways: **reactively**, replying to what Ryan points it at (**H1–H3**); **proactively**, narrating a task it is working (**H4–H9**); and **universally**, as a brief authorship record on any page it creates or edits (**A7**).
**H1** When Ryan points the assistant at a comment, **read it and reply.** The reply **is** the acknowledgement: state **briefly** what was done, or what wasn't and why. Replies are **receipts, not documents.**
**H2** **Anything important that comes out of a comment goes into the page body.** The thread is a conversation; the body is the record.
**H3** Inline comments are anchored to child blocks — fetch a page with all blocks included to see them, and reply on the discussion, not as a new top-level comment.
**H4 Working a task is narrated in comments.** Every status transition in **F** carries one. This is **not** the same as **H2**: work-session comments are receipts for work whose durable record lives elsewhere (the code, the PR, another page), so they **link** to that record instead of copying it into the body.
**H5 Start (`AI Processing`) → one page-level comment**, timestamped, **one sentence or less**. *"**2026-07-14 11:45 AM PT** — Working this task end to end."* **Exactly one** — not one per step. A body edit that **flips-and-resolves in one pass** (e.g. a reformat that reverts to `Not started`) carries a **single** exit comment instead, stating what was done to the body — not "end to end."
**H6 During work → comment only when it carries information:** a step finished **with substance to report**, a question, a **new assignment**, or a **link to a page the assistant created**. <span color="red">**Never a bare "done."**</span> A work session with **no** mid-work comments is normal and correct — these are not a quota.
**H7 Inline where there's an anchor, page-level otherwise.** Notion can only anchor an inline comment to **text already on the page**. A task **with** a body — because Ryan asked for one (**E7**) — takes **inline** comments on the relevant lines. A task with the default **empty** body has nothing to anchor to, so its notes go **page-level**. **Never add body content just to manufacture an anchor** — that is the one body an assistant must not write; it is **not** a general ban on task bodies.
**H8 End (`AI Done`, `In progress`, **or** `Not started` revert) → a page-level comment**, timestamped, **one sentence or less**. On `AI Done`, state the completion. On `In progress`, state **what remains and why it stopped**, linking any follow-up task. On a **`Not started` revert**, state **what was done to the body and that no work started** — the only trace a reverted task keeps, so it is never skipped. **A silent stop is the case Ryan most needs explained.**
**H9 Timestamp format: `2026-07-14 3:42 PM PT`** — local date, 12-hour clock, zone. Ryan is on **Pacific**; always write **PT** (never `PST`/`PDT`). It is **plain text**, not a date-mention — a Notion date-mention cannot carry a time of day.
# I — When the assistant is Notion's own AI
**I1** Notion AI acts **as the signed-in person**, not as Main. Work done through Notion AI is stamped `Created by: Ryan`, so the Main-vs-Ryan provenance signal (**A1**, **A4**) **does not apply** and must not be relied on.
**I2** The `Status` lifecycle (**F**) and its comments (**H4–H9**) still apply in full: Notion AI sets `AI Processing` and `AI Done`, and bookends the work with the same timestamped comments, exactly as Claude does. **In Notion AI, `Status` and the comment thread are the *only* record that an AI did the work** — so they matter more here, not less.
**I3** Everything else on this page — templates, icons, interlinking, required properties, comments — applies unchanged, whichever assistant is acting.
# J — EM inline review of feature/enhancement tasks
**J1** A task whose body **proposes feature/enhancement work** — from a **single feature** to a full round list — can take an **EM inline review**: one inline comment per proposed item, prefixed `EM feedback:`, written as an engineering manager reviewing a proposed backlog (size, risks and invariants, edge cases, a recommendation, and — for orchestrated runs — a **task-weight call**: mechanical vs. reasoning-heavy, the same split the `ultracode` routing rule uses, never a specific model name, which drifts as lineups change). Comments are **advisory** — the body remains the spec (**H2**). The review **never starts the work**: no issues filed, no code, no items checked off.
**J2 Offer it — never run it unprompted.** When a session brings an assistant to a qualifying task that has **no `EM feedback:` inline comments yet**, it **offers** the review in chat and waits for Ryan's go-ahead — the page may be unfinished, or awaiting human feedback. **Even a single-feature task gets the offer** — a review whose every comment is "looks good" is a fine outcome, not noise.
**J3 Don't nag.** Offer **once per task per session**; if Ryan declines or says "not yet," don't re-offer unless the body has **materially changed** since. When the assistant creates a qualifying task at Ryan's request, the offer goes **in the same reply** — still an offer.
**J4** The review is a normal work session under **F** and **H**: flip to `AI Processing` (the first inline comment carries the flip — no separate start comment), resolve — normally to `In progress`, since reviewing the proposed work is not doing it — with one timestamped page-level exit comment (**H8**).
# K — The Content DB
**K1** The **Wolfpack Content DB** is the content calendar for Wolfpack's own marketing/publishing output. It is **not one of the four core work databases**: a row tracks a **published artifact**, not a work item. The grain is **one row = one artifact on one platform** — `Platform` is a single-select, and `Post URL`, `Publish date`, and `Status` describe that one artifact. Content on two platforms is two rows.
**K2** Content rows run a **content-production lifecycle** (`Idea` → `Drafting` → `Filming` → `Editing` → review states → `Scheduled` → `Published`). The task-status lifecycle (**F**) and its `AI Processing` / `AI Done` options **do not apply** to content rows. New entries start at the template's `Idea`.
**K3** A content entry is connected to the **project that produces the content**. Resolve it: **stated** → **deduced** (scan non-complete projects) → **ask Ryan** whether to create one, proposing a best-guess name in the pattern **"Produce Content XYZ"** — with `Priority` left **empty** unless Ryan specifies it. **The `[NEW]` placeholder flow (D5) does not apply to content** — creating the project is always ask-first.
**K4** The producing project is **expected** to contain tasks for both **producing the content** and **producing a piece that promotes it**. Promotion is **platform-agnostic at the task level** — the promo piece's actual platform lives on its own content row's `Platform`. This is expected shape, not enforced on create — don't manufacture those tasks unprompted.
**K5** A promo post is **its own content row** — its **`Promotes`** relation points at the content it promotes (shown there as **`Promoted by`**), and it carries its own `Post URL`, `Publish date`, and lifecycle. **Never** record a promotion as a URL pasted onto the promoted row. "Has this been promoted?" = `Promoted by` is non-empty.
# Wiring an assistant to this page
<details>
<summary>Point Notion AI, Claude, or Codex at this SOP</summary>
	**Notion AI** — Settings → Notion AI → Instructions → point it at this page. Instructions are **per person**: sharing this page does **not** change anyone else's agent, so each person wires it up once, themselves.
	**Claude** (desktop, web, mobile) — add the Notion connector, then point Claude at this page with a **thin pointer** (not a copy). Two places, and they **stack**: paste it into **Personal Preferences** (Profile) so it reaches *every* chat on every device, and/or a **Project's** instructions for a scoped home — e.g. *"When a request involves the Wolfpack Notion workspace, read the Wolfpack Notion SOP page and follow it exactly; the page wins."* A Project **inherits** Personal Preferences, so it is an optional enhancement, not a requirement.
	**Codex** (CLI and the VS Code extension) — **validated 2026-09-03.** Notion reaches Codex as a **streamable-HTTP MCP server** (`https://mcp.notion.com/mcp`) authorized as **Main**; its standing contract is `~/.codex/AGENTS.md` and its skills are directory junctions, both published from the `wp-codex-sop` repo and never hand-edited on the machine. The Notion skill is **`wp-notion-write`**, and like every pointer here it **cites this page rather than copying it**. What was proven: Codex fetched `self`, confirmed Main, and worked a Wolfpack Task end to end — `AI Processing` → `AI Done` with both bookend comments carrying ` [codex]` (**A8**). **Two known limits, both open:** its timestamps came out plain rather than bold (cosmetic — **H9** governs the text, not the weight); and **headless `codex exec` cannot write Notion at all**, because a non-interactive run's approval policy refuses the MCP tool call outright (*“MCP tool call requires approval, but approval policy is never”*). **Interactive Codex is the validated write surface** until that policy is settled.
	**ChatGPT** (the chat product, via the Notion connector) — **still not validated.** It is a **different surface from Codex**, and nothing has been exercised against this SOP there — don't read Codex's validation as parity for it.
	**Claude Code** — the SOP is carried in `~/.claude/CLAUDE.md` and the six `notion-*` skills. This page is the shared copy that everything else points at.
	Because per-user instructions **can't be enforced**, don't rely on them alone: the workspace-wide enforcement surfaces are **templates, property descriptions, and violation views**, which bind every assistant and every human equally.
</details>
---
*Mirror: `docs/notion-sop/published/wolfpack-notion-sop.md` in `wolfpackdata/wp-notion-team-public` · SOP v1.4.0 · Page created 2026-07-14 by Main.*
