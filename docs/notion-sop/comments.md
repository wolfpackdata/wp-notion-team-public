# Comments

Claude uses Notion comments in **three** distinct ways. Keep them straight — they have
different triggers and different jobs:

| | **Reactive** — replying | **Proactive** — working a task | **Universal** — authorship record |
|---|---|---|---|
| **Trigger** | Ry points Claude at a comment | Claude works a Task (the `Status` lifecycle) | Claude creates or edits **any** page |
| **Job** | Prove it was read; say what was done | Narrate the work session | Leave a visible trace that an AI touched the page |
| **Rule** | [Reply to what Ry points you at](#reactive--always-reply-to-what-ry-points-you-at) | [Work-session comments](#proactive--work-session-comments) | [Universal — authorship comments on any page](#universal--authorship-comments-on-any-page) |

---

# Universal — authorship comments on any page

Captured 2026-08-28 (#61). `Created by` / `Last edited by` (`identity-and-attribution.md`)
record authorship, but **silently** — Ry has to go check a property to notice an AI touched a
page. Comments are where he actually looks. Ry: *"whenever AI authors ANY page (not just a
task or a project) the agent needs to add a page-level comment to the page that says they
authored it or changed it. the comment can be very brief."*

## The rule (published `A7`)

**Whenever Claude creates a page anywhere in the workspace, or makes any edit to an existing
page — content or a single property, however small — it leaves one brief, timestamped
page-level comment** noting that Main authored or changed it.

- **Workspace-wide.** Not limited to the four core databases — Projects, Products, Clients,
  Content DB rows, Document Hub pages, and any one-off page all get this.
- **Every edit counts**, including a property-only change (setting a relation, a due date, a
  URL) — there is no "substantive changes only" carve-out here, unlike the Task body/property
  distinction in `task-status-lifecycle.md` (**F2**).
- **One comment per logical unit of work, not per API call.** Creating a page from its
  template, adding custom body content, and setting properties — all done to satisfy one
  request — collapse into a **single** comment posted once the page is in its finished state,
  not one comment per `notion-create-pages` / `notion-update-page` call.
- **Very brief.** A sentence naming what happened is enough — *"Created by Main."* /
  *"Updated Repository URL and Priority."* Timestamp per the format in `H9` /
  [Timestamps](#timestamps) above.

## Exception — Wolfpack Tasks

**Tasks don't get a second, separate comment.** The Task `Status` lifecycle
(`task-status-lifecycle.md`, published **H4–H9**) already bookends every work session with
timestamped start/end comments — that trail already satisfies the intent of this rule. Adding
a universal-authorship comment on top would just be noise on the one database that's already
covered.

If a change to a Task is *not* part of a status transition — for example, a **property-only**
edit that doesn't flip `Status` per **F2** (setting `GitHub Issue`, a relation, `Priority`)
— it still gets **no** comment, by the same Task exception. The exception is database-wide,
not conditioned on whether that particular edit happened to trigger a status flip.

## Mechanics

Same as the proactive rule's mechanics section below: `notion-create-comment` with `page_id`
+ `markdown`, no `selection_with_ellipsis`, no `discussion_id` — a page-level comment, posted
under **Main**.

---

# Reactive — always reply to what Ry points you at

Captured 2026-07-13, after Ry left three inline comments on a Notion task and Claude replied
to each. Ry: *"i like that you replied to the comments … whenever i point you to comments or
inline-comments, if you read it, you eventually reply to show you read it and what you did or
didn't do, very briefly."*

## The rule

**Whenever Ry points Claude at a comment or inline comment, Claude reads it and replies.**

The reply *is* the acknowledgement that it was read. It states **briefly** what was done — or
what was **not** done, and why not.

- **Applies to page-level and inline/anchored comments alike.** An inline comment anchored to
  a line of body text gets a reply on that thread.
- **Reply to every comment Ry directs you to**, including ones you agree with and act on
  without friction. Silence is indistinguishable from not having read it.
- A comment Claude merely *encounters* while doing other work doesn't oblige a reply — the
  rule fires when Ry **points Claude at** the comments.
- **Replying flips the task to `AI Processing`.** Editing a task's comments — a reactive reply
  included — *is* working the task: set `Status` = **AI Processing** as you reply, **regardless
  of the task's current status** (a reply on an `AI Done` / `Done` task **reopens** it). The
  reply itself is the comment that carries the flip — no separate start comment — and you drive
  the status from there per `task-status-lifecycle.md`. *(Merely reading a comment, without
  replying or editing, changes nothing.)*

## Keep replies short

A reply is a **receipt, not a document**. One to three sentences. Enough to confirm what was
read and what changed.

## Substance goes in the page body, not the thread

**Anything important that comes out of a comment gets written into the Notion page body.**
The comment thread is a conversation; the body is the record. A decision that lives only in a
reply is a decision that will be lost.

In practice this means a comment usually produces **two** artifacts:

1. An edit to the page body (a checked-off item, a new callout, a corrected rule) — the durable part.
2. A short reply pointing at it — the receipt.

---

# Proactive — work-session comments

Captured 2026-07-14. The `Status` lifecycle (`task-status-lifecycle.md`) tells Claude *when*
to flip a task to **AI Processing** and **AI Done** — but on its own, that status change lands
**silently**. It records that an AI touched the task; it records nothing about what the AI
did, what it found, or why it stopped.

**So every status transition Claude makes on a task is accompanied by a comment.** The comment
is the receipt for the status change. Ry: *"when AI processing is posted as the status I wanna
comment that in one sentence or less says you are processing, with a timestamp … then once you
are going to post the status of AI done I want another comment with a timestamp that says you
finished."*

The shape is a **bookended work session**:

```
🟠 Status → AI Processing   +  💬 start comment   (timestamped, ≤1 sentence)
                                💬 …notes during work, only when useful…
🟢 Status → AI Done         +  💬 end comment     (timestamped, ≤1 sentence)
   (or In progress; or a revert to Not started — prior Not started + nothing substantive)
```

## 1. Start of work → the start comment

When Claude sets `Status` = **AI Processing**, it posts **one page-level comment**:

- **One sentence or less.** It is a "I'm on it" flare, nothing more. *"Working this task end to
  end."* is a perfectly good start comment.
- **Timestamped** (see [Timestamps](#timestamps)).
- **Exactly one.** Not one per sub-step, not one per tool call — one, posted with the status
  change.

> **2026-07-14 11:45 AM PT** — Working this task end to end.

**Flip-and-resolve collapses to one comment.** When a body edit both flips the task to
**AI Processing** and resolves it in a single pass — most often a reformat that reverts to
**Not started** — post a **single** page-level comment on exit, stating what was done to the
body, rather than a start comment *and* an end comment. *"Working this task end to end"* is
wrong there; state the actual edit.

## 2. During work → notes, only when they carry information

While the task sits in **AI Processing**, Claude comments as it goes — but **only when there
is something worth saying**. The test is whether Ry learns something he didn't already know
from the task title.

**Comment-worthy:**
- A to-do finished **with substance to report** — a decision made, a constraint hit, a
  surprise found.
- A **question** for Ry, or something Claude needs from him to continue.
- A **new assignment** — work that surfaced and now belongs to someone.
- A **link to a page Claude created** (a new task, a new doc) as a result of this work.

**Not comment-worthy — do not post these:**
- A bare **"done"** on a step. If finishing the step taught nobody anything, it produces no
  comment. Progress narration is noise; the status property already says work is happening.
- Restating the task name back at Ry.
- Anything the start or end comment already covers.

**A work session with no mid-work comments is a normal, correct work session.** These notes
are not a quota to fill.

### Inline vs page-level

Ry's preference is **inline** comments during work — anchored to the specific thing being
discussed. The constraint is that **Notion can only anchor an inline comment to text that
already exists on the page** (the API takes a `selection_with_ellipsis` snippet of existing
block content). And a task's body is **empty by default** — the *New task* template creates
none.

So:

- **The task page has body text** → **anchor the comment inline** to the relevant line. This is
  the preferred form. Note this is **not** a rare case: a task has a body whenever **Ry asked
  for one** — a spec, a checklist, notes, generated content — which is a **frequent** shape of
  request (see below).
- **The task page is empty, or nothing on it is a sensible anchor** → **post page-level.**

### The one body Claude must not write

**Claude does not write body content into a task just to manufacture an anchor.** An
unasked-for "working log" section appearing on Ry's task page is a worse outcome than a
page-level comment. If a mid-work note has nothing to attach to, it attaches to the page.

> ⚠️ **Do not over-read this.** It is a narrow prohibition, not a general ban on task bodies.
> The default is empty; **Ry overrides that default often**, and when he asks for body content
> — or prompts Claude to generate it — **Claude writes it, without hedging.** The full rule is
> `E7` on the published SOP page:
>
> > *A task's body is empty by default — and Ryan overrides that default often. The assistant
> > adds none on its own initiative. But when Ryan asks for body content, the assistant writes
> > it. The only body an assistant must never write is one Ryan didn't ask for.*
>
> Captured 2026-07-14, after Claude described writing an explicitly-requested task body as
> something it "normally must never do" — which inverts the rule. An asked-for body is the
> normal path.

## 3. End of work → the end comment

When Claude leaves the task — setting **AI Done**, **In progress**, *or* reverting to
**Not started** — it posts the **page-level** exit comment (not inline):

- **One sentence or less**, **timestamped**.
- **`AI Done`** → state the completion. *"Finished — proxy deployed and the widget is live on
  GH Pages."*
- **`In progress`** → state **what remains and why it stopped.** This is the more important of
  the two: a silent stop is exactly the case where Ry needs to know why. Link the follow-up
  task if one was created.
- **`Not started` revert** → state **what was done to the body and that no work started.** The
  revert leaves no other trace, so this comment is the *only* record that Claude touched the
  task — never skip it. (This is the exit for a prior-`Not started` body edit with no checked
  to-do and no inline work-comment; see `task-status-lifecycle.md`.)

**All three end states get a comment.** The status tells Ry *that* Claude left; the comment
tells him *where things stand*.

## Timestamps

Format: **`2026-07-14 3:42 PM PT`** — local date, 12-hour clock, zone abbreviation. Written as
**plain text** at the head of the comment (Notion's `<mention-date>` is date-only and can't
carry a time of day, so a live date-mention won't do the job).

> ⚠️ **The stamp is Pacific time — never assume the machine's clock is.** Ry is on Pacific; the
> box Claude runs on may not be (a cloud container typically runs UTC, and a local box's zone
> can change without anything in this repo noticing). A clock is a **per-machine fact**: don't
> trust a claim about it written down here or anywhere else — **measure it**. Derive the stamp
> from real UTC, converted to Pacific, so the box's own zone setting can't skew it:
>
> ```powershell
> # Windows (PowerShell)
> $pt = [System.TimeZoneInfo]::ConvertTimeBySystemTimeZoneId([datetime]::UtcNow, 'Pacific Standard Time')
> $pt.ToString('yyyy-MM-dd h:mm tt', [cultureinfo]::InvariantCulture) + ' PT'   # → 2026-07-14 11:45 AM PT
> ```
>
> ```bash
> # macOS / Linux
> LC_ALL=C TZ=America/Los_Angeles date '+%Y-%m-%d %-I:%M %p PT'   # → 2026-07-14 11:45 AM PT
> ```
>
> Both pin the locale (`InvariantCulture`, `LC_ALL=C`) on purpose: without it the AM/PM marker
> — and on some cultures the calendar itself — follows the machine's locale (a ja-JP box prints
> `午後` instead of `PM`), which breaks the fixed format.
>
> Use the command for the platform you are on. On Windows that is the PowerShell one even from
> Git Bash: Git Bash's `date` has no IANA zone data, so `TZ=America/Los_Angeles` silently falls
> back to UTC and prints a time 7–8 hours ahead.
>
> Comparing either against the box's plain `date` / `Get-Date` shows its offset from Pacific —
> zero on a box already set to Pacific, up to 8 hours on one set to UTC. Use the converted
> value either way.
>
> Always **PT** — not `PST`/`PDT`. Don't make daylight-saving a thing Claude has to get right.

Notion stamps every comment with its own creation time, so this is belt-and-braces — but the
Notion stamp is *relative* ("2 days ago") and decays. The written stamp is what survives.

## Which AI wrote it — the ` [codex]` suffix (published **A8**)

Claude and Codex both comment as **Main**. **Codex suffixes every comment it writes with
` [codex]`**, inside the comment and after the sentence; **Claude's comments stay unmarked.**
Neither ever adds the marker to the other's comment or removes it from one of its own. It
applies to the start comment, mid-work notes, the end comment, and the universal authorship
comment alike:

```
2026-09-03 9:25 AM PT — Working this task end to end. [codex]
```

Detail: `identity-and-attribution.md`.

## How this relates to "substance goes in the page body"

The reactive rule above says important things coming out of a comment thread get written into
the **page body**. That rule is about **decisions** — a decision that lives only in a thread is
a decision that gets lost.

Work-session comments are different: they are **receipts for work whose durable record lives
somewhere else** — in the code, the PR, the GitHub issue, or another Notion page. The comment
links to that record; it doesn't need to duplicate it into the body. Which is why Claude can
narrate a work session in comments without writing body content it wasn't asked for.

**The two rules don't conflict — they cover different things.** If a work session produces a
genuine *decision* about the task (scope changed, approach abandoned), that still belongs in
the body.

---

# Mechanics (Notion MCP)

- `notion-get-comments` with `include_all_blocks: true` — inline comments are anchored to
  child blocks, so the default (page-level only) will **miss them**.
- Each discussion carries a `discussion://…` id; reply with `notion-create-comment` passing
  that `discussion_id` (plus `page_id`) so the reply threads correctly instead of starting a
  new top-level comment.
- **Page-level comment:** `notion-create-comment` with `page_id` + `markdown` and **no**
  `selection_with_ellipsis` and **no** `discussion_id`. This is the start comment, the end
  comment, and any mid-work note with nothing to anchor to.
- **Inline comment:** `notion-create-comment` with `page_id` + `markdown` +
  `selection_with_ellipsis` — a `"first ~10ch...last ~10ch"` snippet of **existing** block
  text. There is no way to anchor to text that isn't on the page.
- Comments post under the acting identity — **Main** (see `identity-and-attribution.md`), so
  they are visibly Claude's.

# Related

- `task-status-lifecycle.md` — the status transitions these comments are bound to.
- `identity-and-attribution.md` — comments carry Claude's own identity (Main); also the
  silent `Created by` / `Last edited by` properties the universal rule (`A7`) supplements.
