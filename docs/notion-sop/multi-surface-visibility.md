# Making the Notion SOP visible across surfaces & devices

**Sub-SOP.** How to get the Wolfpack Notion SOP — authored and maintained in this repo
and in `~/.claude/CLAUDE.md` — to actually govern Claude's behavior when Ry prompts Notion
work from the **claude.ai apps** (web, desktop, iOS/Android), not just from Claude Code.

Related: [`personal-preferences-pointer.md`](personal-preferences-pointer.md) (the paste-ready
Preferences paragraph, maintained on its own for convenient updating),
[`publishing.md`](publishing.md) (how the SOP page itself is built and kept in sync),
[`identity-and-attribution.md`](identity-and-attribution.md),
[`published/wolfpack-notion-sop.md`](published/wolfpack-notion-sop.md) (the canonical page payload).

---

## Executive summary — the where / what / why

### The core concept: memory is *surface-scoped*

There is **no single "Claude memory."** Each surface Claude runs on has its own persistence
layer, and they **do not automatically sync to one another.** The strong SOP built in Claude
Code's memory surface (`~/.claude/CLAUDE.md`, project `CLAUDE.md`, `.claude/skills/`) is a set
of **files on the local machine**, read by the **Claude Code harness at session start**. The
claude.ai apps are a **different runtime with a different persistence model** — they never read
those `CLAUDE.md` files.

So the task is **not to migrate** the SOP across platforms. It is to **re-home the same single
source of truth onto a surface the apps actually read.**

### The persistence-layer map

| Persistence layer | Surface that reads it | Good for a big structured SOP? |
|---|---|---|
| `CLAUDE.md` + skills (files) | Claude Code (CLI / IDE) only | ✅ (what we already have) |
| **Personal Preferences** (account Profile) | claude.ai **every** chat, incl. general — always-on & global | ⚠️ a **thin pointer only**, not the whole SOP |
| **Project instructions + Project knowledge** | claude.ai web / desktop / mobile — **only inside that Project** | ✅ **best fit for focused sessions** |
| Memory (cross-conversation recall) | claude.ai (plan-gated, rolling out) | ❌ lossy / summarized — not authoritative |
| Connectors (MCP) — e.g. Notion | claude.ai + Claude Code | ✅ as a **live source of truth** to fetch |

> **"Persistence layer" and "Memory" are distinct.** The *persistence layer* is the deterministic,
> verbatim store a given surface reads (files, project instructions, a connected page). *Memory*
> (cross-conversation recall) is a summarized, probabilistic feature — fine for soft preferences,
> **wrong** for a precise SOP where casing ("AI Processing"), exact rules ("templates, not blank
> pages"), and identity ("Main") must survive verbatim.

### Why this architecture (and we're already most of the way there)

This repo already publishes the SOP to a Notion page — **Wolfpack Notion SOP**
(`39dc70e5-c7b4-8107-8ab8-e2f2de4603b8`) — precisely so "Notion AI, Claude, and ChatGPT can all
read the same rules." (**Codex** — CLI and VS Code extension — was validated against the SOP on
2026-09-03, #71; **ChatGPT the chat product is a different surface** and remains unvalidated,
#40.) That is the correct instinct: **one canonical source,
mirrored to each surface.** Do **not** copy the SOP into four independent memories that drift; keep **one
authoritative artifact and point every surface at it.**

The professional pattern (and the CCA-F point): personalization isn't one global blob — it lives in
**layers**, some global (Personal Preferences), some scoped (a Project), each read by different chats.
So:

1. **One source of truth** — the published Notion page / this repo mirror.
2. **Thin pointers on each surface** — a directive that says "go read it."
3. **A live connector** — so the pointer resolves to *current* truth, not a stale copy.

### The recommended setup on claude.ai (works on mobile too)

Set up the layers **from the global floor up**:

1. **Personal Preferences first (the global floor).** Paste a thin, conditional pointer into your
   account Profile so it reaches *every* chat — general *and* Project — on every device. Details +
   steps in **Layer 1** below.
2. **Enable the Notion connector** (same workspace, shared with the account) so the pointer is
   *executable* — Claude can open the live SOP page from your phone.
3. **Add a Project only if you want more** — a scoped home with optional cached SOP knowledge. This is
   an **optional enhancement**, not required; see **Layer 2** below.
4. **Do not rely on the Memory feature** for the SOP — it paraphrases and drifts.

**Live-fetch primary, cached copy fallback** is the recommended default: it matches the
one-way-publish model this repo already runs and minimizes drift.

---

## Layer 1 (the global floor) — Personal Preferences

This is the **first layer**: account-global, always-on, read by **every** chat on every device —
general chats *and* chats inside a Project. It's where the thin pointer lives.

A common question: *from a plain general chat on mobile or desktop — not inside a Project — is
there no persistence layer at all, so I'd have to paste the SOP link into every prompt?*

**Almost, but no.** The full SOP text won't live in a general-chat layer, but two **account-global**
layers fire on **every** chat, including general ones:

- **Personal Preferences** (account Profile) — an always-on instruction field. Small (a paragraph,
  not a whole SOP), but it reaches every chat on every device. This is where a **thin pointer** goes.
- **Connectors** (Notion) — account-level, so a general chat can read the SOP page directly.

So the SOP *content* is persisted (on the Notion page, reachable via the connector), and the
*instruction to consult it* is persisted (in Personal Preferences). Joined, they mean a general
chat auto-consults the SOP — **no per-prompt link required.**

### The three workflow tiers (worst → best friction)

1. **Manual (the floor).** Set nothing up; paste the SOP page link into each general chat and say
   "follow this." Works, but highest friction.
2. **Preferences + connector (recommended baseline).** A one-line conditional pointer in Personal
   Preferences + the Notion connector on → every chat already carries "for Wolfpack Notion work, go
   read the SOP page and follow it," and has the pipe to do it. You type only your real request.
   **This alone is sufficient** — a Project is optional on top (Layer 2).
3. **Project (optional enhancement).** The same pointer, but **scoped** to a Project, plus a place for
   cached knowledge. Icing, not a requirement — see Layer 2.

> **Why the pointer is written *conditionally.*** Personal Preferences fires on *every* chat —
> including ones with nothing to do with Notion. Wording it "*when a request touches my Wolfpack
> Notion workspace…*" keeps it quiet (and saves tokens) on unrelated conversations.

### Drop-in Personal Preferences pointer (paste into the Profile field)

The paste-ready paragraph is maintained as a single canonical file —
[`personal-preferences-pointer.md`](personal-preferences-pointer.md). Copy it from there; it is kept
deliberately short (a pointer, not a copy of the SOP), so it fits the Preferences field and can be
updated in one place.

### Steps to edit Personal Preferences (teachable, cross-platform)

> UI labels shift slightly between app versions; the canonical field is titled **"What personal
> preferences should Claude consider in responses?"** — find that and you're in the right place.

**Desktop / web (claude.ai):**

1. Open **claude.ai** (or the desktop app) and sign in.
2. Click your **name / initials** (profile menu, bottom-left of the sidebar).
3. Choose **Settings**.
4. Open the **Profile** tab.
5. Find the field **"What personal preferences should Claude consider in responses?"**
6. **Paste** the Personal Preferences pointer (above) into that field.
7. **Save** (some versions save automatically).
8. Verify the **Notion connector** is enabled: **Settings → Connectors** → confirm Notion is
   connected and the SOP page's workspace is shared with this account.
9. **Test:** start a brand-new general chat and ask it to do a small Notion task ("make a Wolfpack
   task for X") — confirm it consults the SOP (acts as Main, uses the template) without you pasting
   any link.

**Mobile (Claude iOS / Android app):**

1. Open the **Claude** app and sign in.
2. Tap your **profile / menu** (avatar or hamburger).
3. Tap **Settings**.
4. Tap **Profile** (or **Personalization**, depending on version).
5. Open the **personal preferences** field (same canonical title as above).
6. **Paste** the pointer and **Save**.
7. Confirm the **Notion connector** is enabled under **Settings → Connectors**.
8. **Test** with a new general chat as in step 9 above.

---

## Layer 2 (optional, scoped) — a Claude Project

> **Projects inherit Personal Preferences — they don't replace it.** A chat inside a Project sees your
> global Layer 1 pointer **plus** the Project's own instructions and knowledge; the layers **stack**.
> So the Project is an **optional enhancement**, not a requirement — with the Layer 1 pointer already
> in place, add a Project only for what Preferences can't do: **cached SOP knowledge** (an
> offline-of-Notion fallback) and an **organized container** for Wolfpack-Notion sessions.

To set one up:

1. **Create a Claude Project** — e.g. *"Wolfpack — Notion SOP."* Every chat started **inside it**
   inherits both your Personal Preferences and the Project's instructions, from any device.
2. **Paste the thin directive** below into the Project's custom instructions (not the whole SOP).
3. **Optionally** attach the published SOP markdown as Project **knowledge** as a cached fallback;
   re-sync it whenever the page changes (same one-way publish discipline as `publishing.md`).

### Drop-in Project instructions (paste into the claude.ai Project)

> Paste verbatim into the custom-instructions field of the *"Wolfpack — Notion SOP"* Project on
> claude.ai. It is deliberately a **thin pointer**, not a copy of the SOP — the authoritative rules
> live on the Wolfpack Notion SOP page and in the repo mirror.

```text
You operate under the Wolfpack Notion SOP whenever this Project touches Notion.

SOURCE OF TRUTH
- The authoritative rules live on the Notion page "Wolfpack Notion SOP"
  (id 39dc70e5-c7b4-8107-8ab8-e2f2de4603b8), maintained in the wp-notion-team repo.
- Before you create, edit, comment on, or link anything in the Wolfpack team space,
  open that page via the Notion connector and follow it exactly. When your assumptions
  and the page disagree, THE PAGE WINS. If you cannot reach the page, say so and stop —
  do not improvise Wolfpack conventions from memory.

THE NON-NEGOTIABLES (read the page for the full rules; these are the ones to never miss)
- IDENTITY: You act in Notion as "Main" (main@wolfstrategyllc.com), your own account —
  never as Ry. Everything you create/edit/comment carries Main. Verify with notion-fetch
  on id "self" if attribution ever looks wrong.
- TEMPLATES, NOT BLANK PAGES: Every new page in a database is created from that database's
  designated template — never a blank page. Fetch the data source schema first.
- UNIFORM ICONS: Every entry in a database gets that database's single uniform icon
  (Projects blue iterate, Tasks orange grid, Products green, Clients brown meeting).
  Per-type distinctions live on multi-select tag colors, not page icons.
- INTERLINKING: Every task links BOTH a Project and a Product. Match existing pages
  first; if none fits, create a minimal placeholder from the designated template, name
  prefixed "[NEW] ", and tell Ry you made it. Never create a Client as a side effect.
- TASK STATUS LIFECYCLE: When you work a task, drive its Status (Not started -> AI
  Processing -> AI Done / In progress), and every transition carries a timestamped
  one-sentence comment. Run the completion gate (all to-do checkboxes checked) before
  AI Done. "AI Done" means DONE — it is terminal, not "pending review." Never set "Done"
  (that is Ry's marker). Never write Created by / Last edited by.
- REQUIRED VS OPTIONAL ON CREATE: Follow the page. Never infer Priority (especially not
  High). Task body is empty by default — add body content only when Ry asks for it.
- TIMESTAMPS: "2026-07-14 3:42 PM PT" — local Pacific, 12-hour, plain text, always PT.

Prefer the dedicated Wolfpack skills/workflows over ad-hoc page creation where available.
Reply to comments Ry points you at; put anything durable in the page body, not the thread.
```

---

## Why memorizing this is context engineering, not trivia

Knowing *which layer reaches which surface* — and therefore *where a given instruction has to live to
fire at the right time* — **is** the discipline of **AI context engineering**. Context engineering is
deciding, deliberately, what the model has in front of it at the moment it acts: not too little (it
improvises), not too much (it drifts and burns tokens), and **scoped** so the right context loads in
the right place. This whole file is one worked example of that discipline:

- **Right content, right layer** — verbatim rules on the Notion page (a connector-reachable source),
  a *pointer* (not a copy) in the small always-on layer, the fat version only where scope justifies it.
- **Scope = blast radius** — a global pointer fires everywhere (safety net, some noise); a Project
  pointer fires only in-container (clean, but you must be in it). Choosing between them *is* the craft.
- **Layers stack** — a Project chat reads the global floor *and* its own scoped context; knowing what
  composes with what is how you predict the model's behavior.
- **DRY across surfaces** — one source of truth, many thin pointers, so nothing drifts.

Being able to recite the persistence-layer map and place an instruction in the correct layer on demand
is a core, teachable AI-context-engineering competency — worth committing to memory the same way you'd
memorize the parts of a gate or what idempotent means.

---

## Maintenance

- When the SOP changes, the repo mirror + published page are updated per
  [`publishing.md`](publishing.md). Both pointers (**Layer 1 Preferences** and **Layer 2 Project**)
  only *point* at the page, so most SOP edits need **no** change here.
- Revisit the pointers only when a *non-negotiable* is added/removed or the page id changes.
- If a cached copy is attached as Project knowledge, re-upload it after each SOP publish.
