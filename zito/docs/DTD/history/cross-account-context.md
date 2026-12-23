# DTD — Cross-account context

**Read this file first** in a new chat or on another account. It records what is already verified so the next session does not repeat the same reading.

**Last verified:** 2026-12-14  
**Repo:** `Github/zito-dtd` · branch **`zito-req`** · https://github.com/mrnaseer2k4-beep/zito-dtd  
**Active sprint:** **Sprint 2 / M2** (2026-11-30 → 2026-12-11)

Internal only. Do not add `history/` to the client web-docs pack.

---

## 1. Where things live (verified 2026-12-01)

The old Documents folder `~/Documents/projects/zito` was **moved** into this repo. It is no longer at that path.

| Role | Path now | Notes |
|------|----------|--------|
| Working markdown | `zito/docs/DTD/` | Decisions, architecture, RAID, R&D, sprints, rules |
| Beck data exchange | `zito/docs/DTD/beck/` | Drafts Beck sends. v0.1 is the LLM feed and the web-docs page `#/bigquery`. Not the final contract |
| Client HTML | `web-docs/` | Generated. Open `index.html`. Do not hand-edit HTML |
| This session log | `zito/docs/DTD/history/` | Later sessions and other accounts |
| CSR (other product) | `zito/docs/CSR/` | Commercial Business security thread. Not DTD |

`rules.md` still names the Agent Store as the markdown source of truth and `~/Documents/projects/zito/docs/DTD/` as the mirror. That Documents path is **gone**. Treat `zito/docs/DTD/` in this repo as the copy to edit until the rules are updated.

`web-docs/build.py` reads markdown from `zito/docs/DTD/` (`DTD_DOCS_ROOT` overrides that). Run `python3 build.py` from `web-docs/` after a client-pack source changes.

**In the client pack:** admin provisioning ask, client decisions, architecture, glossary, environments, stakeholders, RAID, shareable R&D, Zito clarifications, definition of done.

**Out of the pack:** `history/`, `rules.md`, `status-reports/`, `rnd/timezone-sync-cron-planning.md`, PDF/DOCX in `client-requirements/`. Sprint plans are in the pack. Beck's data-exchange draft is in the pack as `#/bigquery`.

Client-facing copy says **backend**, not Nest. Never use the § symbol; write “section”.

---

## 2. Where to log a client message or a requirement change

Do not invent a new log. Use the file that matches the change.

| Kind of change | Log it in |
|----------------|-----------|
| Mattermost message, decision, or requirement change | `zito/docs/DTD/chats/client-decisions.md` (newest first). Client sees the decisions topic in `web-docs` |
| Beck data-exchange draft | `zito/docs/DTD/beck/` and a log line in `chats/client-decisions.md` |
| Draft not yet the decision record | `zito/docs/DTD/chats/draft-*.md` |
| Formal plan clarification already accepted | `zito/docs/DTD/zito-clarifications.md` |
| Signed requirement file (DOCX/PDF) | `zito/docs/DTD/client-requirements/` |
| Ownership or route change | `zito/docs/DTD/architecture-data-ownership.md` |
| Risk, dependency, assumption, issue | `zito/docs/DTD/raid/raid-log.md` (one global RAID) |
| Status already sent to client or leadership | `zito/docs/DTD/status-reports/status-log.md` |
| Working context for the next chat or another account | `zito/docs/DTD/history/` |
| New file created in a session | **This file**, section 6, with date, path, and purpose |

If a decision also changes RAID, architecture, or an R&D note, update those in the same change. Rebuild `web-docs` only after `build.py` can see `zito/docs/DTD/`, and only when the edited file is in the pack.

CSR messages stay in `zito/docs/CSR/chats/client-decisions.md`.

---

## 3. Product context already verified

**M1 (foundation) is largely done.** Sales-rep clickable journey was client-reviewed (static data; offline there is a stub). Staging login is live: `http://zipsand-csr-staging-base.zito.media/dtd-api` (health on `/health`). Auth is ZiP username/password plus DTD Role, then a backend session (login, select context, refresh, me, logout). Disposition colors are on the home list card; the sale sheet is names only. Still open from M1: ZiP route matrix beyond auth, DTD Postgres, contractor-boundary proof at the API, post-login role UX (picker vs checkbox). Beck's data-exchange draft v0.1 arrived 2026-12-02 (`beck/2026-12-02-dtd-data-exchange-draft-v0.1.md`). It is not the final contract. He publishes a full home list each day and reads events from the DTD server. DTD does not build a sender. Comments on the draft are not sent yet. James asked about a regular BigQuery-to-ZiP check for orders, cancellations, and completed installs. Beck said that daily compare is on his side, using the ZiP order number on each app sale. His October plan is ready and he can send it separately. DTD does not build that reconciliation. Outcome codes were locked on 2026-12-04 in `chats/client-decisions.md`. The app stores the rep knock statuses, including Not Interested, and puts that code on each visit. Beck maps those codes to Hard no, Not home, Some interest, and Converted in BigQuery. The app does not store those four marketing labels. A follow-up is a time the rep schedules, and it applies to Follow Up / Go Back and Talk to Spouse. Do Not Contact was not answered and stays off the list. The 2026-11-27 color rule still stands (tint and colored text on the home card; names only on the sale sheet). The earlier log never stored the full code names, only Vacant and Business.

**Locked decisions (do not re-ask):**

- DTD Postgres owns contractor, manager, rep, territory, and assignment. ZiP is **login only** for this app.
- Contractor is the org boundary, not a login. Managers and reps sit under one contractor. A manager cannot see another contractor.
- Jim principles (2026-12-01): keep admin simple; contractor managers self-serve; Zito keeps full visibility and admin; keep assignment and sales history; minimize duplicate data entry; light admin **before production** (RAID **D-10**). M2 may still **seed** the roster. On 2026-12-04 Chris added that agents must stay on the right contractor for invoicing and area assignment. Leeanne answered four admin questions in the same thread: the contractor is an organization only and has no login, Nick and Chris are the admins, the ZiP user is created first so Admin only links it, and no ZiP use is expected. The other numbered questions are still open. Logged in `chats/client-decisions.md`.
- Reassignment is **online-only**. Warn if another manager already changed it, when cheap. Notify the other managers. On reconnect, tell the rep if territory changed, and keep offline visit/sale work (RAID **D-13**). Tag those stories `critical-history`.
- Maps: CodesOrbit recommends **Mapbox** for the in-app map and offline basemap packs (~25–80 MB). Turn-by-turn opens **Google Maps or Apple Maps**. Mapbox Navigation is out of scope. Vendor confirm is still open (RAID **D-02**).
- Year-1 baseline from Jim: ~50 reps via contractors, peak 10–15 concurrent (≤20), 3–5 managers, 30–40 visits and 2–5 sales per rep per day, four continental US time zones, peak 3–8pm local, sync storms after rural offline. Server cron stays UTC on one region.
- Push (new assignment, reassignment, follow-up reminder) is a **spike** (RAID **D-09**), not an M2 exit until the spike says so.
- Outside MVP: territory drawing, auto workload balancing, commissions, campaign authoring, FieldOS migration, advanced dashboards.

**Sprint 2 exit:** rep dashboard, address list, map with list switch, read-only assignment snapshot, manager reassignment with audit. The offline Mapbox pack demo (`sprints/m2/offline-map-download-demo.md`) is parallel work, not the exit. Full offline visit/sale writes are Milestone 3.

Sprint detail: `zito/docs/DTD/sprints/m2/`.

**Staging deploy (2026-12-14):** Repo `zitomedia-corp/dtd-sales-app-flutter`. Backend work is a pull request from `backend` into `staging`. Flutter work is a pull request from `dev-flutter` into `staging`. `staging` is the branch deployed for the APIs and the admin panel (`/dtd-admin`). Logins are on the Environments page: `chris@zito.local` and `nick@zito.local`, the DTD app user `dtd.sales` (role Residential CSR DTD Sales Team), the manager `manager.demo@example.com`, and the shared sales-rep password.

**Sale packages (2026-12-23):** The admin looks up a ZiP package and associates it with Gig Sale or Mega Sale. Add-ons for that sale apply to every package of that sale and are calculated into the total. Leeanne confirmed association works for Lookup, Activate, and Inactivate. Still open: whether a 1st Month Free discount is a one-time credit that does not reduce the monthly total, and whether admin lookup can use the Search Key instead of the record id. Logged in `chats/client-decisions.md`.

**In app stats dashboard (2026-12-23):** Proposed manager flow, not locked. Four cards, a home listing, search, and a filter screen with Reps, Territories, Dates, and Actioned. Sales sits on the Actioned tab as one parent check, with Gig Sale and Mega Sale under it. There is no separate Sales tab. Exceptions on this dashboard are that contractor’s Not Interested homes, reached through the filter. Cross-contractor exceptions sit with Zito sales management. The manager can set Not Interested back to available. The confirm note to Leeanne is composed and not sent. Source: `locked-requirements.md` and `chats/draft-ask-in-app-stats-dashboard.md`. `web-docs/build.py` does not currently emit `#/requirements`, so that page is updated in `web-docs/index.html` by hand. Do not run a full rebuild unless the requirements page is restored in `build.py`.

**UI lineage for the review build (2026-12-14):**

1. Fahad presented [Zito FieldConnect Mobile UI Flow](https://zito-dtd-mobile-flow-e7nuo6olta-uc.a.run.app/). Saved copy: `client-requirements/html_walkthrough/fieldconnect-mobile-ui-flow.html`. Web pack: `web-docs/fieldconnect-flow.html`. That share is the ~2026-11-12 entry in `chats/client-decisions.md`. Seven role journeys, synthetic data. The rep journey covers assigned addresses, the map, a missing address, a visit, eligibility, packages, the customer, consent, an appointment, confirmation, reschedule, and sync. The manager journey covers reassignment and exceptions.
2. The client changed some of those flows and returned another UI as HTML. Stored copy: `client-requirements/html_walkthrough/Zito_DTD_v6_Clickable_Prototype.html`. Web pack: `web-docs/client-v6-prototype.html`. Title: “Zito DTD | v6 Clean Field Workflow Prototype.” Its manager screen reassigns either one address or a whole territory. The Desktop file `Zito_DTD_v6_Clickable_Prototype (1).html` could not be copied in this session.
3. CodesOrbit took some flows from the client HTML, merged them with the FieldConnect flow, and put that into the app as the changes sent for review.

---

## 4. People

Zito: James Rigas (owner), Leeanne Bertrand (day-to-day), Nick (admin detail with Leeanne and Faisal), Beck (analytics), Chad (tech, unconfirmed).  
CodesOrbit: Fahad (CEO), Faisal Naseer (PM), Ahmad Imran (CSR / staging), Noman (backend), Uzair (Flutter), Muhammad Usman (QA).

---

## 5. Working rule (2026-12-02)

Before implementing, ask any open question and include a suggested option. This is in `rules.md` under **Ask before implementing**. Do not build while those questions are unanswered.

**Sprint planning (2026-12-03):** Each story keeps **Edge cases** as its own section beside **Acceptance criteria**. Do not merge edge cases into the acceptance list. This is in `rules.md` under **Sprint planning**.

## 6. Do not repeat

- Do not re-scan the whole doc set to rediscover the log locations in section 2.
- Do not look for docs in `~/Documents/projects/zito`. That folder was moved.
- Do not treat `web-docs/*.html` as the source of truth.
- The client pack is one page: `web-docs/index.html` with hash routes (`#/mapbox`, `#/decisions`, …). `web-docs/404.html` sends a known old address into that hash and shows a not-found note otherwise. Do not add per-topic HTML files back. Mapbox still has Client facing and R&D tabs inside `#/mapbox`.
- GitHub Pages workflow (`.github/workflows/pages.yml`) publishes `web-docs` as a static site (`index.html`, `404.html`, `styles.css`, `.nojekyll`). Automatic deploys run on pushes to the **`docs`** branch. A manual run publishes the branch selected in the workflow UI. The SHA-256 repo still clones by branch name, not `actions/checkout`.
- Do not put `history/` into the client pack. Sprint plans are in the pack (`#/sprints` and the M1/M2 pages) as of 2026-12-02.
- Do not commit unless the user asks.

---

## 7. Files created in chat (log new files here)

When a session creates a file, append a row before the session ends: date, path, purpose. One row per file. Edits to an existing file do not need a new row unless the purpose of that file changed.

| Date | Path | Purpose |
|------|------|---------|
| 2026-12-01 | `zito/docs/DTD/history/README.md` | States that `history/` is the shared chat context for later sessions and across accounts, and that it stays out of the client web pack |
| 2026-12-01 | `zito/docs/DTD/history/cross-account-context.md` | Verified layout, log locations, Sprint 2 context, and this file registry so the next account does not repeat the same reading |
| 2026-12-02 | `web-docs/404.html` | GitHub Pages missing-page file. Known old doc addresses redirect into the hash app; other addresses show not found |
| 2026-12-03 | `zito/docs/DTD/beck/2026-12-02-dtd-data-exchange-draft-v0.1.md` | Beck's BigQuery data-exchange draft v0.1. LLM feed, and the web-docs page `#/bigquery`. Not the final contract |
| 2026-12-03 | `zito/docs/DTD/sprints/m2/deliverable.md` | M2 exit in plain language: rep work queue, online reassignment, and the read-only assignment snapshot. Later journey items stay out of the exit |
| 2026-12-14 | `zito/docs/DTD/client-requirements/html_walkthrough/fieldconnect-mobile-ui-flow.html` | Saved copy of the FieldConnect flow Fahad presented |
| 2026-12-14 | `web-docs/fieldconnect-flow.html` | Same FieldConnect flow, linked from the client web pack |
| 2026-12-14 | `web-docs/client-v6-prototype.html` | Client-returned v6 prototype, linked from the client web pack |
| 2026-12-23 | `zito/docs/DTD/chats/draft-ask-in-app-stats-dashboard.md` | Client confirm note for the proposed in app stats dashboard. Not sent. |
