# Prompt — EM inline review of a feature/enhancement task

Captured 2026-07-20, after Claude ran this two-stage workflow on the SetMaster 3 task
*"SM3 v3.0.3 fine tuning round."* Ry: *"i really like that workflow of EM inline comments on
suggested enhancements/features, this is something we will use again on tasks that contain fix
rounds or issue rounds, to refine their definitions and the approach."*

**Use it on any task proposing feature/enhancement work**: a Wolfpack Task whose body
proposes fixes, enhancements, or features — from a **single feature** to a full **round
task** (a list of proposed items for an upcoming fix or issue round) — before the proposed
work is processed (no issues filed, no work started). A one-feature task can be complex
enough to have earned its own task, so small tasks qualify too; a review whose every comment
is "looks good" is a fine outcome, not noise (Ry, 2026-07-21). The workflow ends at a
refined, commented task — it never starts the work itself.

## When to offer this review

Ry wants to be *reminded* of this review, never surprised by it (captured 2026-07-21):

- **Offer at touch-time.** Claude doesn't monitor Notion ambiently — detection is
  opportunistic. Whenever a session brings Claude to a qualifying task (Ry points at it,
  Claude creates it, or it surfaces during other work), check whether it has had an EM
  review; if not, offer one in chat.
- **The "no review yet" test:** the body items carry no inline comments prefixed
  `EM feedback:` (visible when fetching the page with `include_all_blocks: true`, which a
  qualifying task is usually fetched with anyway).
- **Ask first — never run it unprompted.** The review posts many inline comments and drives
  status, and the page may be unfinished or awaiting human feedback. The offer is one line
  in chat; the review runs only on Ry's go-ahead.
- **Anti-nag guard.** Offer once per task per session. If Ry declines or says "not yet,"
  don't re-offer on that task unless its body has materially changed since.
- **Creation special case.** When Claude creates a qualifying task at Ry's request, the
  offer goes in the same reply ("Want a Stage 1 clarify pass and/or an EM inline review?") —
  the highest-signal moment, but still an offer.

---

## The prompts (copy-paste)

Two stages. Run them back-to-back in one session or separately; Stage 1 can be skipped when
the body is already clarified and formatted.

**Stage 1 — clarify & format:**

> Go through this task and look at each bullet and ask me any clarifying questions you have
> about the bullet, then incorporate my answers into the task body. Also format the task with
> headers and to-dos. Do not process the list yet.

**Stage 2 — EM inline review:**

> Look at the task as an engineering manager and make inline comments with feedback on each
> suggested feature/enhancement.

---

## What Claude does — Stage 1 (clarify & format)

- **Read every bullet first**, then ask only the clarifying questions it genuinely has —
  batched (structured multiple-choice where possible, ~4 per batch), not drip-fed one per
  turn. Questions surface behavior details, scope boundaries, and conflicts with existing
  spec/invariants; each offers a recommended option where Claude has one.
- **Rewrite the body**: one `##` header per area (keep the task's own grouping), one `- [ ]`
  to-do per bullet, preserving the original order and Ry's wording, with the answers folded
  in **bold** where they refine the item.
- **Resolve references while in there** — e.g. a bullet that says "issue already created"
  gets the real issue looked up, confirmed with Ry, linked in the body, and set on the
  task's `GitHub Issue` property.
- To-dos are deliberately load-bearing: they later drive the completion gate in
  `../task-status-lifecycle.md` when the round is actually worked.

## What Claude does — Stage 2 (EM inline review)

- **One inline comment anchored to each to-do**, prefixed `EM feedback:`, written as an
  engineering manager reviewing a proposed backlog — concise (1–3 sentences), covering
  whichever of these earn their place:
  - **Size** — trivial / small / medium / big, and "quick win, ship early" where true.
  - **Risks & invariants** — anything the item could violate from the product repo's
    `CLAUDE.md` (data-safety rules, read-only files, serialization seams); name the
    invariant explicitly.
  - **Edge cases** — the boundary conditions that are the real work (empty values, first
    row, equal values, overflow, non-contiguous state).
  - **A recommendation** — the EM call: big/risky items get "own issue + mini-spec before
    code"; "fix TBD" items get "timebox a UX proposal, get sign-off first"; styling items
    get "reference the design tokens, don't copy hex values"; matcher changes get "find
    every place the old rule lives."
  - **Task weight, for orchestrated (`ultracode`) routing** (added 2026-08-28, #63) —
    **mechanical** (scaffolding, boilerplate, renames, simple/single-file edits, formatting,
    obvious-shape work) vs. **reasoning-heavy** (architecture, multi-file logic, debugging,
    API/design tradeoffs) — the same two-way split the `ultracode` routing rule in the
    user-level `CLAUDE.md` uses to route subagents to Haiku vs. Opus. **Never name a
    specific model** — model lineups change and nothing revisits old EM comments to refresh
    them, so a pinned model name goes stale; a task-weight call stays accurate regardless of
    which models exist later. When an item is a toss-up, say so rather than forcing a call.
- **Comments are advisory.** They refine the approach; the to-do text remains the spec. The
  inline thread is a conversation — anything that changes an item's definition goes into the
  body, not the thread (per `../comments.md`).
- **Portfolio summary in chat, not on the page**: after the per-item comments, Claude's
  reply gives the cross-item view — quick wins / medium / big rocks, suggested sequencing,
  and which items deserve their own issues.

## Status lifecycle (both stages)

Standard rules from `../task-status-lifecycle.md` apply — each stage is a work session:

- Flip to **`AI Processing`** on the first body edit or comment (in Stage 2 the first inline
  comment carries the flip — no separate start comment).
- Resolve at the end of the stage — normally back to **`In progress`**, since refining the
  list is not processing it and the round's to-dos remain unchecked.
- **One timestamped page-level exit comment per stage**, one sentence or less, stating what
  was done (e.g. *"Clarified all 13 bullets with Ry, rewrote the body with headers +
  to-dos"* / *"Left engineering-manager feedback as inline comments on all 13 items"*).

## Hard edges

- **Never process the list as part of this workflow** — no filing issues, no branching, no
  fixing. It ends at a refined, commented task awaiting Ry's go-ahead.
- **Never mark items done** — the to-dos belong to the round, not to this review.
- Inline comments need body text to anchor to; on a round task the formatted to-dos are that
  anchor. This does **not** license writing body content into other tasks just to comment —
  the no-manufactured-anchors rule in `../comments.md` stands.
