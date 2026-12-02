# DTD — Cross Milestone Controls and Backlog Rules

Source: [Zito_DTD_Minimal_Clarifications_Final_review.pdf](/cursor/stores/self/docs/DTD/client-requirements/Zito_DTD_Minimal_Clarifications_Final_review.pdf) section 8. Apply across all milestones.

**Writing rule:** Never use the § symbol. Always write “section” or “sections” (e.g. sections 3–5).

## Ask before implementing

Before implementing, ask any open question. With each question, give a **suggestion**: the option you recommend and why. Do not only list questions.

Do not start the implementation while those questions are unanswered. Proceed without asking only when the request already names the file, the behavior, and the content, or the user says to proceed.

## Document locations (edit here)

| What | Path | Notes |
|------|------|--------|
| **Library markdown (source of truth)** | Project Agent Store **`docs/DTD/`** | Absolute on agents: `/cursor/stores/self/docs/DTD/` (same store as Project Context). Example: `docs/DTD/rnd/maps-mapbox-client-brief.md` |
| **Documents mirror** | `~/Documents/projects/zito/docs/DTD/` | Same CSR/DTD layout; run `~/Documents/projects/zito/sync-docs.sh` after Library edits |
| **Client HTML pack** | **`Github/zito-dtd/web-docs/`** | Repo [`zito-dtd`](https://github.com/mrnaseer2k4-beep/zito-dtd); rebuild with `python3 build.py` after Library markdown that feeds the pack changes |
| **Do not treat as markdown SoT** | `docs/DTD/web-docs/` | Pointer only — HTML no longer lives here |
| **Chat session history** | `docs/DTD/history/` | Context for later sessions and across accounts. Start with `history/cross-account-context.md`. Internal — do not add to the client web-docs pack |

**Edit rule:** Change **Library** `.md` under `docs/DTD/…` first. Then (1) sync Documents mirror, (2) rebuild **`Github/zito-dtd/web-docs`** if the file is in the web-docs catalog. Do **not** edit only the generated `.html` in Github and skip the Library `.md`.

## Chat session history

All history maintained from chat sessions lives in **`docs/DTD/history/`**. That folder is the shared chat context for **later sessions** and **across accounts**. A new chat, or a chat on another account, reads this folder instead of depending on a transcript it cannot see.

- Read **`docs/DTD/history/cross-account-context.md`** at the start of DTD work, including when the chat is new or the account is different. Do not treat one chat transcript as the only record. Do not repeat discovery already recorded there.
- Write a dated markdown note in `history/` when a session records something later sessions or another account must see (decisions, changes, open follow-ups, working context).
- **New file rule:** whenever a session creates a file, append one row to the registry in `history/cross-account-context.md` (section “Files created in chat”) with the date, path, and purpose, before the session ends. An edit to an existing file does not need a new row unless that file’s purpose changed.
- Product **`critical-history`** (reassignment, roster, deactivate, territory assignment) stays in the delivery rules below. `history/` is the session log, not the product audit store.
- Do **not** add `history/` to the client web-docs pack.

## Defect priority and carryover

| Severity | Meaning | Required action |
|----------|---------|-----------------|
| **Critical** | Security exposure, data corruption, system unavailable, or duplicate authoritative sale/order | Stop affected release path; fix and retest immediately |
| **High** | Core representative workflow cannot complete or produces materially incorrect operational data | Fix within the active milestone; cannot carry into release without explicit Zito acceptance |
| **Medium** | Workaround exists and core data remains correct | Prioritize in next sprint and track owner/date |
| **Low** | Cosmetic or minor usability issue | Schedule according to impact and available capacity |

## Critical action history (`critical-history`)

Maintain a **history of critical actions** (who did what, when) for operational changes that alter coverage, roster, or authority. Tag: **`critical-history`**.

**Ops that require immutable history (who / what / when, plus reason or effective date when the product already requires it):**
- Territory / address **reassignment** (and other assignment writes)
- **Roster / admin** changes (add, modify, membership, ZiP link)
- **Deactivate** contractor or user (preserve visit/sales history per client decision)
- **Territory assignment** (link / unlink territories to reps or contractors)

**Delivery rule:** Stories, system stories, subtasks, and QA cases that implement or verify these ops must carry tag **`critical-history`**. Acceptance is incomplete without durable audit/history evidence (not only UI success). Apply across milestones, including M2 reassignment and light-admin roster work (**D-10**). Jim (2026-12-01): also **maintain history of territory assignments and sales** on reassignment.

**Admin before production:** Light DTD admin needed to operate DTD (**D-10** / Jim principles) must be available **before production**. M2 may still **seed** roster for field-app flows. Keep org/admin **simple**; contractor managers self-serve; Zito full visibility + admin; minimize duplicate data entry. Detailed Qs: Leeanne + Nick + Faisal.

**Production audit delivery (broker / bus):** Choice of NATS JetStream vs Redpanda vs Postgres outbox + Redis Streams / LISTEN-NOTIFY is **RND open**. Jim year-1 volumes landed (**D-12** partial); lock still waits audit **retention** / **access patterns** (or a recorded provisional pick). Pure fire-and-forget brokers are not ideal. See [critical-history-broker](rnd/critical-history-broker.md) · [client-decisions](chats/client-decisions.md) · [RAID D-12](raid/raid-log.md).

## Backlog rules

1. Do not start optional scope while an unresolved critical/high defect affects completed work.
2. Every story links to an acceptance criterion, API contract, and QA test case before development is considered ready.
3. Any scope addition must identify the task removed or the agreed schedule impact (commercial terms stay outside this Project log).
4. **Outside MVP:** advanced territory drawing, automatic workload balancing, commissions, campaign authoring, historical FieldOS migration, and advanced dashboards.
5. **Inside MVP:** minimum reassignment workflow, appointment rescheduling, and Beck campaign/suppression consumption.
6. Ops covered by **`critical-history`** (above) must ship with audit/history — tag those backlog items accordingly.

## Sprint planning

When planning a sprint, each story or task that has **Acceptance criteria** also gets a separate **Edge cases** section beside it. Do not fold edge cases into the acceptance list.

- **Acceptance criteria** stay the bar for done on the main path.
- **Edge cases** name the boundaries and failures around that story and the expected behavior: empty or missing data, overlapping writes, offline and reconnect, permission and contractor boundaries, and partial failure.
- If a case is out of scope, say so in **Edge cases** instead of leaving it unstated.

## Recommended delivery ceremonies

| Cadence | Participants | Outcome |
|---------|--------------|---------|
| Daily 15-minute delivery sync | Flutter, Backend, QA; DevOps as needed | Dependencies, defects, same-day integration decisions |
| Twice-weekly integration check | Backend, QA, Beck/Zito integration contacts | Contract compatibility, failures, reconciliation |
| Weekly demonstration | Team and Zito product owners | Working software, decisions, acceptance feedback |
| End-of-milestone gate | Team, Zito owners, QA | Evidence review, defect status, authorization to proceed |

## Web docs (client review pack)

Client-facing HTML lives in the GitHub repo **`zito-dtd`** under [`web-docs/`](https://github.com/mrnaseer2k4-beep/zito-dtd/tree/docs/web-docs) (`index.html` hub). Local path: **`Github/zito-dtd/web-docs`**. **Sprint plans are excluded** from this pack.

**Tabs:** always folder tabs (flat bottom, attached to the panel). Do not use pill tabs.

Library markdown under `docs/DTD/` remains the source of truth. The former `docs/DTD/web-docs/` folder is only a pointer — do not regenerate HTML there.

**Sources mirrored into web-docs** (non-exhaustive; see `Github/zito-dtd/web-docs/build.py` catalog):

| Area | Library paths |
|------|----------------|
| Asks / chat | `chats/draft-ask-admin-provisioning-assignment-flow.md`, `chats/client-decisions.md` |
| Core | `architecture-data-ownership.md`, `glossary.md`, `environments.md`, `stakeholders.md`, `zito-clarifications.md`, `definition-of-done.md` |
| RAID | `raid/raid-log.md`, `raid/README.md` |
| R&D (client-shareable) | `rnd/org-control-hierarchy.md`, `rnd/manager-reps-territory-access.md`, `rnd/manager-rep-territory-cardinality.md`, `rnd/maps-google-vs-mapbox.md`, `rnd/maps-mapbox-client-brief.md`, `rnd/critical-history-broker.md` |

**Update rule:** When any of the source docs above (or other pages listed in `build.py`) **change**, regenerate the HTML pack in the **same change set**:

1. Edit the Library markdown under `docs/DTD/…` (source of truth).  
2. Run `python3 build.py` from **`Github/zito-dtd/web-docs`** (set `DTD_DOCS_ROOT` if the Library is not at the default Agent Store / Documents path).  
3. Commit and push the `zito-dtd` repo (`docs` branch).  
4. Run `~/Documents/projects/zito/sync-docs.sh` so the Documents mirror includes Library markdown.  
5. Do **not** hand-edit generated `web-docs/*.html` except via the builder (or update `build.py` / `styles.css` deliberately).  

**Do not** add sprint markdown into the web pack unless product explicitly asks for a client sprint readout. Internal-only notes (e.g. `rnd/timezone-sync-cron-planning.md`, `history/`) stay out of the pack unless promoted.
