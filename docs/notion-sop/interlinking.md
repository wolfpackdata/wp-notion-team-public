# Interlinking — Projects ↔ Products ↔ Tasks

> Captured 2026-07-09 (Ry's instruction, verbatim intent). These expectations bind **all** create-skills: `notion-create-task`, `notion-create-project`, `notion-create-product`.

## Required links on a new Task

Every new Wolfpack Task **must** link to a **Wolfpack Project** *and* a **Wolfpack Product**. Resolution order for each of the two links:

1. **Stated** — the request names the project and/or product → use them.
2. **Deduced** — for whichever link the request doesn't specify, try to deduce it by scanning the existing DBs: the **non-complete projects** (Wolfpack Projects where `Status` ≠ `Done`) and the **products** (Wolfpack Products; no status property, so scan all). Match on the task's subject matter (repo, product name, client, campaign…). A deduced project's own `Wolfpack Products` relation is a strong signal for the product link.
3. **Created as a `[NEW]` placeholder** (updated 2026-07-16, replacing the old ask-step) — if one or both can't be confidently matched to an existing page, **create one** and link it. Don't stop to ask.

## `[NEW]` placeholders — task linking only (added 2026-07-16)

When no existing Project or Product makes sense for a task being created, Claude has **standing permission to create one** — but **only after genuinely trying to match existing pages** (steps 1–2 above). Mechanics:

- **Name:** a best-guess name, prefixed **`[NEW] `** — e.g. `[NEW] Client Onboarding Portal`. The prefix is the review flag; Ry renames (dropping `[NEW]`) or re-points the task's link when he reviews.
- **Minimal placeholder:** created from the database's **designated template** (the templates-not-blank-pages rule still holds), with **only confidently-deducible properties and standing defaults filled** (a project's `Status = Not started` — unless the Rule 2a repo check says otherwise — and default dates today → +30 apply as usual) — everything that would normally be **asked about** (a project's `Repository URL`, a non-deducible product relation…) stays **empty** for Ry to fill on review, same as `Priority`, which is now optional and left empty by default even outside placeholders. Never best-guess those.
- **Product template choice:** deduce the audience (client-facing vs internal); if it isn't deducible, use the **internal** template and say so in the notification — a placeholder never stops to ask.
- **Tell Ry in the same reply** that the placeholder was created, with its name and what was left unfilled. A silent placeholder defeats the review flag.

**Scope:** this permission covers **task linking only**. Any other workflow that surfaces a missing Project or Product still asks first, presenting a best guess from existing pages — and a **Client is never created as a side effect anywhere** (ask, or Ry explicitly says "make a new client"). Ry explicitly saying "make a new project / product" remains, as always, direct permission — no placeholder ceremony needed, and no `[NEW]` prefix on a page Ry asked for by name.

## Link topology (for reference)

- **Task → Project** (`Wolfpack Projects` relation on Tasks): required; drives the per-project filtered task view inside each project page (the project template's linked DB).
- **Task → Product** (`Wolfpack Products` relation on Tasks): required; the reverse relation is the product's `Tasks Tracker`.
- **Project → Product** (`Wolfpack Products` relation on Projects): required at project creation (see `notion-create-project`); multiple allowed.

## Clients (added 2026-07-10)

The **Wolfpack Clients** database (see `databases.md`) relates to both Projects and Tasks:

- **Client → Project / Client → Task** (`Wolfpack Projects` / `Wolfpack Tasks` relations on Clients): surface on the client page via the two inline linked DBs in the "New Client X" template.
- **Task → Client / Project → Client** (`Wolfpack Clients` relation on Tasks and Projects): the reverse links.

A client link is **not required** on a new task or project (decided 2026-07-10). Set it only when the client is stated or obvious; never ask for it or block on it. See `notion-create-client`.
