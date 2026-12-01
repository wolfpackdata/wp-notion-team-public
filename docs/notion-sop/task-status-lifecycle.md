# Task status lifecycle — Claude-driven status transitions

Governs how **Claude** moves a Wolfpack Task through its `Status` property while working it. The Notion team space is authoritative for the option set; this is a mirror captured 2026-07-10.

## Status options (Wolfpack Tasks), by group

| Group | Option | Meaning |
|---|---|---|
| To-do | **Not started** | Default. Task created, no work begun. |
| In progress | **AI Processing** | Claude is actively working the task right now — **editing its body, commenting on it, or off doing its work** (writing code, interacting with GitHub, producing files). A transient "AI is on it right now" state. |
| In progress | **In progress** | Generic, origin-agnostic in-progress: work has started but nobody is actively on it right now. |
| Complete | **AI Done** | **The task is complete.** Claude finished it. This is a *provenance* marker (who did it), not a lesser or provisional form of done — it is not pending review and it does not await sign-off. |
| Complete | **Done** | The task is complete and a human (Ry) finished it. Same completeness as **AI Done**; the difference is provenance only. **Claude never sets this.** |

## When the rule fires (scope)

Applies **only to a Notion task already in play** — one Ry points Claude at, one linked to the branch / PR / issue Claude is working, or one Claude opened specifically to work. Claude does **not** search Notion for a matching task on arbitrary requests, and **never creates a task just to have something to status**. When no task is identified, there is nothing to update.

## Transitions

**Every transition Claude makes is accompanied by a comment on the task.** The status says
*that* an AI acted; the comment says *what it did*. A silent status flip is an incomplete
transition. Full comment rules: `comments.md` → *Proactive — work-session comments*.

**Preferred path: the `private-repo` MCP server.** When it is connected, Claude drives these
transitions with its `notion.transition_task` tool rather than raw page updates:
`phase: "start"` (with `in_play_reason` and `trigger` — `body_edit`, `comment`, or
`external_work`; `trigger_comment_posted: true` when the trigger was a comment already posted),
then `phase: "end"` (with `intent` — `complete` or `pause` — a one-sentence `comment`, and
optionally `on_gate_failure: "downgrade"`, `inline_comment_left`, or `prior_status` for a
session this server did not start). The server posts the timestamped comments, runs the
completion gate, applies the `Not started` revert, never writes `Done`, and runs the project
cascade below; Claude still decides scope and writes the comment text. The rules in this doc
are unchanged, and the manual steps remain the fallback when the server is absent. Spec:
`wolfpackdata/private-repo` `docs/spec/03-tools-identity-and-notion.md`.

1. **Start of work → `AI Processing`.** Set `Status` = **AI Processing** the moment you begin working an **existing** task — proactively, standing authorization. Work begins at whichever comes **first**:
   - you **edit the task's body**, or **post or reply to a comment** on it, **or**
   - you go **off doing the task's work** — writing code, interacting with GitHub, producing files.

   This holds **regardless of the task's current status**: editing the body or commenting on an already-complete task (**AI Done** / **Done**) **reopens** it to **AI Processing**. From there you drive the status per *End of work* below — a reopened **Done** task resolves to **AI Done**, never back to **Done**.
   - **Reading ≠ working, and metadata ≠ working.** Reading a task only as *reference / context* for other work (e.g. deducing a relation while creating a different task) does **not** flip it — and neither does editing **only its properties** (a relation, `Priority`, `Task type`, a GitHub link) **without** touching the body or a comment. The trigger is **body, comment, or off-doing-the-work** — not passing metadata housekeeping.
   - **Creating _without a body_ ≠ working.** A brand-new task created **without a body** stays **Not started** through creation, flipping to **AI Processing** only when you next *work* it. **But when Ry explicitly asks for body content at creation**, populating that body **is** a body edit: set **AI Processing** while you write it, until the body is complete, then resolve per *End of work* below — a spec with no checked to-dos and no inline work-comment reverts to **Not started**, carrying its exit comment. The governing line is **_creating without a body ≠ editing_**: an asked-for body at creation is treated exactly like editing an existing one (see `notion-create-task`).
   - **💬 The flip carries a comment** — page-level, timestamped, **one sentence or less**: *"**2026-07-14 11:45 AM PT** — Working this task end to end."* Exactly one, posted with the status change. **When the trigger *is* a comment** (a reactive reply, or a work-session note), that comment counts as the transition's comment — don't also post a redundant start comment.
2. **During work → comment when there's something to say.** While the task sits in **AI Processing**, Claude comments on what it learns: a step finished **with substance to report**, a question, a new assignment, a link to a page it created. **Never a bare "done"** — if finishing a step taught nobody anything, it produces no comment. Anchor **inline** where the page has body text to anchor to; **page-level** when it's empty (which is the default — the *New task* template creates no body). **Never write body content into the task just to manufacture an anchor.**
   - **That is a narrow prohibition, not a ban on task bodies.** A task's body is empty *by default*, and **Ry overrides that default often** — when he asks for body content, or prompts Claude to generate it, **Claude writes it.** Only the *unasked-for* body is forbidden. Full rule: **E7** on the published SOP page.
   - A work session with **no** mid-work comments is normal and correct. These are not a quota.
3. **End of work → `AI Done`, `In progress`, or a `Not started` revert — by prior status.** When Claude finishes working the task for now, first ask whether the body edit produced **substance** — **a to-do newly checked, or an inline work-comment left** — then resolve:
   - **Prior status was `Not started`:**
     - **No substance → revert to `Not started`.** This is the spec-authoring / reformat case: the task briefly showed **AI Processing** while Claude worked the body, then rests where it began, its only trace the exit comment. **The revert is exclusive to a prior `Not started` with no substance** — it is the one path that skips the completion gate entirely.
     - **Substance present → the task advances; it does not revert.** Run *the completion gate* below: **all to-dos checked, or none exist → `AI Done`**; **otherwise → `In progress`.** So a checked to-do or an inline comment on a `Not started` task lands it at **`AI Done`** only if that same edit also cleared every remaining to-do — otherwise it lands at **`In progress`**, never a revert.
   - **Any prior status other than `Not started`** (`In progress` / `AI Done` / `Done`) resolves **only** via the completion gate to **AI Done** / **In progress** — it **never reverts**, and a reopened **Done** task resolves to **AI Done**, never back to **Done**.
   - **Completed it → `AI Done`** (never plain **Done**). The task is finished — nothing further is pending on it. **"Completed it" is an objective test, not a feeling** — run *The completion gate* below before choosing **AI Done**.
   - **The revert is a body-edit-only outcome.** A genuine external work session (code, GitHub, files) still lands **AI Done** / **In progress** via the gate, regardless of whether the body has to-dos.
   - **💬 Post the end comment** — page-level (not inline), timestamped, **one sentence or less**, on **every** end state, **including the `Not started` revert**. On **AI Done**, state the completion. On **In progress**, state **what remains and why it stopped**, linking any follow-up task. On a **`Not started` revert**, state **what was done to the body and that no work started** — a reverted task keeps no other trace, so this comment is never skipped. A silent stop is exactly the case where Ry needs to know why.

## The completion gate — check to-dos before `AI Done`

Before ending work by setting **AI Done**, *verify* the task is actually complete — don't just declare it. The objective test:

- **Every to-do checkbox in the task body is checked.** A "to-do" is a Notion **to-do checkbox block** anywhere in the body — including nested ones and ones under headings; **complete = checked.** A single unchecked box anywhere means the task is **not done**.
- **Check each box off as you finish the work it names.** The gate reads checkbox state, so a box left unchecked for work you actually completed will wrongly hold the task open. (Checking an existing to-do is updating the task's own tracking state — it is *not* the forbidden "unasked-for body content.")

If any to-do is still unchecked at the end of work:

1. **Finish what's yours.** Complete the outstanding to-dos that fall within **the scope of what Ry asked you to do**, checking each box as you go.
2. **Flag the rest — don't assume you should do them.** For to-dos that are genuinely **out of scope, blocked, or a judgment call**, do **not** do them on your own initiative. Set **Status = In progress** (not AI Done), and **tell Ry in chat** which to-dos remain and why — he decides what happens next.
3. **The In-progress end comment names them.** The page-level end comment (Transitions #3 / published **H8**) must **list the specific outstanding to-dos**, not merely say "not done" — that is what turns a silent stop into a hand-off Ry can act on.

Only when **no to-do is left unchecked** — or the task has **no to-dos at all** — does the end state become **AI Done**.

**Subtasks — deferred.** The Wolfpack Tasks database has **no subtask / parent-item relation today** (only `Blocked By` / `Blocking` dependencies), so this gate currently keys **only off in-body to-dos**. When a subtask mechanism is added, extend the gate to also require **every subtask be in the Complete group** (`AI Done` / `Done`) before `AI Done`, applying rules 1–3 to subtasks exactly as to to-dos.

## Task-first for same-session work

When Ry asks Claude to **create a task for work Claude is doing in the same session**, the task creation is the **first** step, not the last:

1. Create it at **Not started**.
2. Flip it to **AI Processing** when the actual work begins (post the start comment).
3. Flip it to **AI Done** when the work is finished (post the end comment).

So the status tracks the work **in real time** — Notion genuinely shows **AI Processing** *while* the work is underway, which is the entire reason that status exists.

- **Don't backfill.** Creating the task *after* the work is done and then stamping **AI Processing** → **AI Done** within seconds makes the status cosmetic: the task never actually sat in **AI Processing** while anything was happening. A live status no one could have observed is theater.
- **This is an ordering refinement of the scope rule, not a contradiction of it.** The scope rule above ("only a task already in play… **never creates a task just to have something to status**") forbids *fabricating* or *hunting for* a task. A task Ry **explicitly asks for** is exactly the one that *should* drive the status — the only question is *when* Claude creates it, and the answer is *first*. Watch for ordering cues in the prompt: *"make the task **and then** process this," "create a task for this **and** do it."*

## `AI Done` means done

**`AI Done` is a terminal, fully-complete status.** It records *who* completed the task (Claude), not *how far along* it is. It is **not** "awaiting review," "pending sign-off," or "done pending Ry." Consequences:

- **Never treat an `AI Done` task as outstanding work.** It does not block, gate, or hold open anything — most importantly, **a project whose remaining tasks are all `AI Done` is a finished project**, and should be reported as such. Don't report an `AI Done` task as a loose end or a reason a project isn't complete.
- **Never "finish," redo, or re-work an `AI Done` task** because it isn't marked plain **Done**. The absence of **Done** carries no meaning about completeness.
- **`Done` is Ry's, and it is not a promotion.** Claude never sets **Done** — that option is how *Ry* marks tasks *he* completed (and he's free to use it on any task he likes). **AI Done** does not need to become **Done** to count.

## Attribution does not replace this

Since 2026-07-13 Claude acts as its own Notion identity (**Main**), and all four databases
carry `Created by` / `Last edited by` (see `identity-and-attribution.md`). **This does not
make the `AI Done` / `Done` split redundant** — it answers a different question:

- **`Created by`** = who *created the page*. A task **Ry writes** and **Claude completes**
  reads `Created by: Ryan`. It says nothing about who finished it.
- **`Last edited by`** = who touched the page *last*. A later typo fix by Ry overwrites it.
- **`Status` (AI Done vs Done)** = **who completed the work.** Explicit, deliberate, and
  immune to subsequent edits.

**The status split is the only durable completion signal.** Do not retire it as duplicated by
the attribution columns.

(`Assignee` is a third, separate axis: Ry sets it — Claude **never** self-assigns — and he
uses `Assignee = Main` as his own secondary marker of Claude-completed work. It is meaningful
precisely because Claude doesn't touch it.)

## Cascading to the linked project (added 2026-08-10, #53)

A task's status transition can also correct its linked **Wolfpack Project**'s status — one-directional, and it only ever *advances* the project, never reverts it.

- **Trigger:** the moment Claude itself resolves a linked task's `Status` to **`In progress`**, **`AI Done`**, or **`Done`** — i.e. the task's status has *settled* at one of these, not the transient **`AI Processing`** start-of-work flip.
- **Effect:** if the task's linked **Wolfpack Project**'s `Status` is currently **`Not started`**, set it to **`In progress`**. A project already past `Not started` is never touched by this rule, and it never sets **AI Done** / **Done** on a project — advancing past `In progress` stays a human or task-driven call elsewhere.
- **One-way ratchet.** Once bumped, the project stays `In progress` even if the triggering task itself later moves again — including reverting to `Not started` per the *End of work* rule above. The goal is to avoid a project reading `Not started` when there *is or has been* in-progress work under it.
- **Scope: only transitions Claude itself makes.** There is no background watcher — Claude doesn't retroactively scan for stale `Not started` projects sitting under already-in-progress tasks unless it is actively flipping that task's status in the same action.
- **Carries a short comment.** Post a one-sentence, page-level comment on the *project* (same timestamp format as task transitions), naming the task that triggered the move — e.g. *"2026-08-10 2:15 PM PT — Bumped from Not started: linked task 'Fix export bug' moved to In progress."*

Published rule: **F8**. See also **F9** (`docs/notion-sop/published/wolfpack-notion-sop.md`) and `notion-create-project` Rule 2a for the companion check that runs at **project creation** — a stated GitHub repo that already has commits starts the project at `In progress` instead of the usual `Not started` default.

## Notes & interactions

- **Creation without a body is not work.** A task created **without a body** is created at **Not started** (see `notion-create-task`); the lifecycle begins only when work begins. **A body Ry asks for at creation is the exception** — writing it flips the task to **AI Processing** until the body is complete, then resolves per *End of work* (often a revert to **Not started**). A task created and then worked in the same flow flips to **AI Processing** when the work starts — and when that same-session work is the reason the task exists, **create the task first and let it run live** (see *Task-first for same-session work* above), never backfilled after the fact.
- **"Non-complete" means "not in the Complete group."** Anywhere a filter or scan means "unfinished" (e.g. the project-deduction scan in `notion-create-task`), treat both **AI Done** and **Done** as complete — key off the **Complete group**, not just `Status = Done`. Audit existing Tasks views for hardcoded `Status is Done` filters and switch them to the Complete group so AI-done work is not silently excluded.
- **Provenance is preserved only at completion.** A task Claude pauses as **In progress** looks like any human's in-progress task; the AI-provenance survives only on the completed end (**AI Done**). This is intentional — provenance matters most at the finish line.
  - **The comments are the exception that softens this.** A task Claude paused at **In progress** carries a timestamped end comment from **Main** saying what remains — so even though the *status* has lost the AI-provenance, the *thread* still shows who was last on it and where they left off.

## Related

- **`comments.md`** — the comment protocol these transitions carry. The status change and its comment are one action, not two.
