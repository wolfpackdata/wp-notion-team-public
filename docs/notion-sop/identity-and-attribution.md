# Identity & attribution — Claude acts as "Main"

Captured 2026-07-13. Governs **which Notion account Claude operates as** and how the
attribution properties on the Wolfpack databases should (and should not) be read.

## The problem this solves

Notion exposes **no per-property edit attribution**. Nothing in the API — REST or MCP — can
answer *"who set `Status` to `Done`?"*. The only attribution objects that exist are
**page-level**:

- `created_by` — who created the page.
- `last_edited_by` — who touched the page most recently (anything on it, last-writer-wins).

Per-edit, per-field attribution lives only in Notion's **UI page history** (retention-limited
by plan) and the **Enterprise audit log**. Neither is reachable from the MCP tools.

Worse, before 2026-07-13 the Notion MCP connection authenticated as **Ryan**
(`ryan@wolfstrategyllc.com`). Every page Claude had ever created was therefore stamped
`created_by: Ryan` and was indistinguishable from Ry's own work. **That history is not
recoverable** — the 117 tasks existing on 2026-07-13 split 94 `Ryan` / 23 `Ryan RML`, with no
way to tell which Claude authored.

## The identity

| | |
|---|---|
| **Account** | `main@wolfstrategyllc.com` |
| **Display name** | **Main** |
| **User ID** | `39cd872b-594c-817a-8412-00023f0d7dc8` |
| **Type** | Workspace **Member** (not a guest — guests cannot hold teamspace membership) |
| **Workspace** | Ryan Universe (`c9dc70e5-c7b4-817e-bdd5-000385b9c5df`) |

Ry's own accounts, for contrast: **Ryan** `255d872b-594c-8138-bcae-000259c16f42`
(`ryan@wolfstrategyllc.com`) and **Ryan RML** `2e4d872b-594c-81bb-835e-00023df2258a`
(`ops@ryanmusiclife.com`).

**Verify the identity with `notion-fetch` on the special id `self`** — it returns the
authenticated user. Everything Claude creates, edits, and comments now carries **Main**.

> **Hazard — a re-auth silently breaks attribution.** If the Notion MCP is ever
> re-authorized while the browser is signed in as `ryan@`, the OAuth flow will quietly
> re-authorize the assistant *as Ry* and the flow will look like it succeeded. **Confirm with
> `fetch(self)`** rather than trusting that it worked.
>
> **Claude** has an escape hatch: `claude mcp login notion --no-browser` **prints** the
> authorization URL instead of opening one, so the window signed in as Main is the one that
> gets bound — which is why the old "use an incognito window" instruction is no longer
> required.
>
> **Codex has none, and its trap is sharper.** `codex mcp add --url` does not merely write
> config: it probes the endpoint, detects OAuth, and runs the entire authorization flow
> against the **OS default browser** — no prompt, no confirmation, and no `--no-login` flag
> exists to stop it. Observed 2026-08-28: a bare `codex mcp add notion` bound Codex to Notion
> as **Ryan** (`255d872b-…`) and printed *"Successfully logged in."* Nothing in the output
> looked wrong. (With no Notion session in that browser it does not fail fast either — it
> blocks waiting for a human, observed hanging past three minutes.) The mitigation
> `wp-codex-init`'s `Install-CodexMcp.ps1` implements: **write the TOML stanza directly**
> — deterministic, non-blocking, and unable to authorize anything — then sign the **default**
> browser in as `main@` and authorize as a separate deliberate step (`-Login`), trusted only
> once `self` resolves to Main. Published as part of rule **A6**.

## Two assistants, one identity — the ` [codex]` suffix (published **A8**, added 2026-09-03)

Claude and Codex both write as **Main**, so `Created by` / `Last edited by` cannot tell them
apart — the same blind spot this whole doc exists to work around, one level in.

**Codex appends ` [codex]` to every comment it writes.** Claude's comments stay unmarked, so
the absence of the marker is Claude's signal and its presence is Codex's:

```
2026-09-03 9:25 AM PT — Working this task end to end. [codex]
2026-09-03 9:27 AM PT — Rewrote the wiring section; nothing else touched. [codex]
```

- The suffix goes **inside the comment, after the sentence** — never as a comment of its own,
  and never in the page body.
- Neither assistant ever adds the marker to the other's comment, or strips it from one of its
  own.
- It applies to every comment kind alike: the status bookends (**H5**, **H8**), mid-work notes
  (**H6**), and the universal authorship comment (**A7**).

Codex's own copy of this procedure is the `wp-notion-write` skill in `wolfpackdata/wp-codex-sop-public`
— a thin pointer at the published page, not a copy of it.

## Preflight — mandatory before writes (added 2026-07-21, issue #35)

Because the re-auth hazard is silent and the skills otherwise **fail open** (they assume
Main and write anyway), verification is not just a debugging step — it is a **required
preflight** (published rule **A6**, carried in every write skill):

- **Before the session's first Notion write**, fetch the special id `self` and confirm the
  user id is `39cd872b-594c-817a-8412-00023f0d7dc8` (**Main**). One check per session
  suffices — cache the result.
- **Re-verify immediately before any destructive operation** (trashing, overwriting,
  structural changes), and whenever attribution looks wrong.
- **Any other identity is a hard stop.** Do not write. Tell Ry which identity the connector
  is bound to and point at the re-auth hazard above — the fix is his (reconnect in an
  incognito window), not something to work around.
- Notion AI is exempt: it always acts as the signed-in person by design (published **I1**).
- **Preferred path:** when the `private-repo` MCP server is connected, its `whoami` tool may
  replace the raw `self` fetch (`notion.is_main` true means Main; anything else is the same
  hard stop). The raw `self` fetch remains the fallback, and the hook preflight is unchanged.
  Spec: `wolfpackdata/private-repo` `docs/spec/02-identity-model.md`.

## The attribution properties

`Created by` and `Last edited by` exist on **Wolfpack Tasks, Projects, Products, and
Clients** (added 2026-07-13). They are **system-managed**:

- **Never write them by hand.** They are set by whichever identity performs the action.
- **They backfill retroactively.** Adding the property to an existing database populates it
  from system metadata — old rows are not blank.
- Both are queryable in SQL as `notion_user-<uuid>` strings.

Currently surfaced in: **All Tasks** and **All Projects** (`Created by`), and **Recent
Edits** (`Created by` + `Last edited by`). Made visible 2026-07-13 at Ry's request while he
evaluates them; may be hidden later.

## What attribution does NOT mean — read this before "simplifying" anything

<!-- This section exists because the redundancy is tempting and the conclusion is wrong. -->

**`Created by` records who *created the page*, not who *finished the work*.**

For a task **Ry writes** and **Claude completes**, `Created by` will always read `Ryan`.
`Last edited by` is even weaker: it flips to whoever touched the page last, so a later typo
fix by Ry erases the signal entirely.

Therefore:

- **Attribution does not replace the `AI Done` vs `Done` split.** That status convention
  remains the *completion* marker and is strictly stronger for the purpose, because it is
  explicit, deliberate, and immune to later edits. See `task-status-lifecycle.md`.
- **Attribution is also silent** — nothing surfaces a `Created by`/`Last edited by` change
  unless Ry goes and checks the property. The **universal authorship-comment rule**
  (published `A7`, `comments.md`) supplements this for every page outside Wolfpack Tasks: a
  brief page-level comment on creation or edit, visible in the same place Ry already looks.
- The two are **complementary**, not redundant:

| Question | Answered by |
|---|---|
| Who *created* this page? | `Created by` |
| Who *completed* this task? | `Status` — **AI Done** (Claude) vs **Done** (Ry) |
| Who *owns* this task? | `Assignee` — set by Ry only |

## The `Assignee` convention

**Claude never self-assigns.** `Assignee` stays empty unless Ry states a value.

Ry uses `Assignee = Main` as his own **secondary marker of Claude-completed work**. That
signal is only meaningful *because* Claude never sets it: if Claude auto-stamped `Assignee`
on every task it created, the property would collapse into a duplicate of `Created by` and
stop carrying information. Ry assigns; Claude doesn't.

## Standing rule — silent access gaps

**Anything Main cannot see, Claude cannot see — and the failure is quiet.** A page outside
Main's access does not raise an error; it simply is not in the results, so it reads as *"that
doesn't exist"* rather than *"you can't see that."*

- When adding a database, teamspace, or private page, **grant Main access** or Claude goes
  blind to it without warning.
- If Claude ever reports something missing, **suspect Main's permissions before believing the
  data is gone.**

## Related

- `task-status-lifecycle.md` — the `AI Done` / `Done` completion split (the *other* half of
  provenance, and the one that actually answers "who finished it").
- `comments.md` — the comment-reply convention, and the universal authorship-comment rule
  (`A7`) that supplements the silent `Created by`/`Last edited by` properties.
- `databases.md` — where the properties live.
