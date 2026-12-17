# DTD — Status reports

Living log of statuses shared with client / leadership. Newest first under each entry; append new statuses at the top of the dated list.

---

## 2026-12-01 — Mapbox downloadable map demo (James)

**Audience:** Client (James)  
**Focus:** Downloadable Mapbox territory map with markers

- Showed James a Mapbox territory map that can be downloaded, with assigned-address markers listed on it.
- Licensing question already on record (Maps SDK MAU; year-1 about $0 / month at ~50 reps). Navigation assumption: native Google Maps / Apple Maps, not in-app Mapbox turn-by-turn.
- Client web page: Mapbox vs Google Maps, client-facing tab first, R&D tab second. Vendor confirm still open (**D-02**).

---

## 2026-12-01 — Mapbox client brief (final deliverable)

**Audience:** Client (Zito)  
**Focus:** Clean maps recommendation — [maps-mapbox-client-brief](../rnd/maps-mapbox-client-brief.md)

- Mapbox solution for in-app map + offline basemap; cost indication; navigation via Google/Apple only; Mapbox TBT excluded with reasons.
- No ask/history wording. Included in Github `zito-dtd/web-docs` pack.

## 2026-12-01 — Web docs moved to Github/zito-dtd

**Audience:** Internal / PM  
**Focus:** Client HTML pack location

- Client review HTML now in GitHub **`zito-dtd`** → `web-docs/` (local `Github/zito-dtd/web-docs`).
- Rebuild: `python3 build.py` there (reads Library `docs/DTD`). Project `docs/DTD/web-docs/` is a pointer only.
- Branch prepared: `cursor/update-web-docs-mapbox-f595` (push may need local credentials).

## 2026-12-01 — Mapbox R&D: cost reply + navigation out of scope

**Audience:** Client / PM / Flutter  
**Focus:** [maps-google-vs-mapbox](../rnd/maps-google-vs-mapbox.md) v0.4 · [client-decisions](../chats/client-decisions.md) · RAID **A-06** / **R-07**

- James Mapbox **cost ask** logged with full **reply** (public MAU tiers; year-1 ~ free tier).
- **Design locked:** Mapbox in-app turn-by-turn **out of scope** — hand-off to Google/Apple Maps outside the app. Offline Mapbox TBT possible but not feasible (Navigation SDK + routing tiles).

## 2026-11-30 — James asked Mapbox ongoing cost indication

**Audience:** Client (James) / PM  
**Focus:** Anticipated ongoing Mapbox licensing / usage fees — [client-decisions](../chats/client-decisions.md)

- Ask logged 2026-11-30; full reply + navigation note recorded 2026-12-01 (see above).

---

## 2026-12-01 — Offline map download demo scope (Faisal → Uzair)

**Audience:** Internal / Flutter  
**Focus:** Mapbox territory offline pack demo — [offline-map-download-demo](../sprints/m2/offline-map-download-demo.md); RAID **D-14** / **R-01**

- **Home card** when assigned territory map is not local; exact offline-visit copy with territory name.
- **Download:** background Mapbox pack + device/in-app success notify; homes API → local DB if missing.
- **Not M2 exit** — parallel to online map + assignment snapshot; open Qs on bounds, pack size, homes contract, card dismiss.

---

## 2026-11-30 — D-13 offline reassignment decided (Jim)

**Audience:** Internal / PM  
**Focus:** Jim reply on concurrent manager reassignment vs offline snapshot — [client-decisions](../chats/client-decisions.md); RAID **D-13**

- **Manager reassignment:** Online-only (agreed).
- **Concurrent managers:** Prefer warning if another manager already changed the assignment, if easy.
- **Reps:** Notify on reconnect when territory changed while offline; **preserve offline visit/sales**.
- **Status:** Decided — see manager-reps R&D locked path.

---

## 2026-11-30 — Client replies (roster ownership + push)

**Audience:** Internal / PM  
**Focus:** Jim replies logged in [client-decisions](../chats/client-decisions.md); RAID **D-09** + M2 `spike`

- **Roster / data ownership:** Jim agrees with Leeanne — DTD owns manager ↔ reps ↔ territories roster; ZiP = login + ERP access.
- **Push (D-09):** Jim — basic push useful for new assignments, reassignments, scheduled customer follow-up reminders; asks M2 vs later. CodesOrbit adding **2-day spike** (FE+BE) + **1 day testing**; milestone decision after spike. See [M2 sprint spike](../sprints/m2/sprint-2026-11-30-m2-territories.md#spike-push-notifications-d-09).

---

## 2026-11-27 — Status for share (M1) — assuming 26 Nov completion

**Audience:** Leadership / client as needed  
**Focus:** Milestone 1 progress after staging auth day  
**Assumption:** 26 Nov work completed — Nest auth on staging (Ahmad); Flutter wired to staging login (Uzair).

### Summary
- Flutter clickable journey: done and client-reviewed (static data; offline = stubs).
- Auth track: username/password via Zito portal APIs → Nest JWT; staging live; Flutter integrating against staging with DTD test role.
- Architecture / data-ownership decision record drafted for Zito review ([architecture-data-ownership](../architecture-data-ownership.md) v0.2).
- Beck contract: ask sent to Leeanne (26 Nov); awaiting schemas.
- Still open for full M1 exit: ZiP decision matrix (non-auth rows), DTD Postgres schema, contractor-boundary proof, Beck signed contract, maps choice.

### Flutter (M1)
- Sales-rep clickable walkthrough delivered and reviewed; feedback on dispositions, outdoor readability, offline/sync expectations, serviceability follow-through, manager views/reporting.
- Clarified: M1 walkthrough ≠ full offline client.
- Leeanne CR (dispositions / colors) **implemented in M1 deliverables:** expanded disposition list; home list card uses tint background + colored disposition text; sale sheet shows names only (no color marks).
- Remaining follow-ups: contrast pass, role-flow docs before remaining roles; manager views next.
- Auth session against staging: **done** (assumed complete for this status).

### Auth / backend (M1 foundation)
- Login = ZiP portal APIs (CSR pattern); DTD Role + test user from Leeanne; OIDC not in use.
- Nest auth (login, select-context, refresh, me, logout, health) **deployed to staging**.
- Flutter **integrated** against staging auth.
- No DTD Postgres yet — auth does not require it; schema remains planned (M1-B02).

### M1 checklist

| Area | Item | Status |
|------|------|--------|
| Flutter | App shell + clickable journey (mock OK) | Done — client reviewed |
| Flutter | Auth session against staging | **Done** (26 Nov) |
| Flutter | Shared UX states (incl. sync stub) | Done in walkthrough (visual stubs) |
| Backend | Auth Nest + health on staging | **Done** (26 Nov) |
| Backend | Auth proof (login → token → me) | **Done** on staging |
| Backend | DTD Postgres schema / migrations | Not done yet |
| Backend | ZiP interface validation + decision matrix | Partial — auth confirmed; other routes TBD |
| Backend | Beck contracts | Asked; awaiting client/Beck |
| Backend | Contractor boundary proof at API | Not done yet (needs data model) |
| Joint | Staging Nest API + authenticated shell | **Done** (26 Nov) |
| Joint | Architecture / data-ownership record | Draft ready to share |
| Open | Maps (Google vs Mapbox) | Pending recommendation |
| Open | Firebase/GCP access | Pending map choice |

### Next
- Share architecture/ownership record with Zito for ack.
- Complete ZiP matrix (non-auth capabilities + reschedule).
- Land Beck schemas when client replies.
- Plan DTD Postgres + contractor-boundary proof.

---

## 2026-11-26 — Internal status for boss meeting (M1)

**Audience:** Leadership (26 Nov meeting)  
**Focus:** Milestone 1 — pre-staging-auth day snapshot (superseded by 27 Nov status above for sharing)

### Flutter (M1)
- Sales-rep clickable walkthrough delivered and reviewed by client.
- Clarified with client: M1 is UI walkthrough / stubs — not a fully functional offline client yet.
- Follow-ups accepted: expand dispositions, contrast pass, role-flow docs; manager views next.
- (Superseded note: disposition list + home-card colors / sale-sheet names-only landed in M1 — see 27 Nov status.)

### Auth / backend (M1 foundation)
- Nest auth in repo; plan was staging deploy (Ahmad) + Flutter integrate same day.

---


## 2026-11-17 / ~2026-11-25 — Status shared with client (Flutter walkthrough)

**Audience:** Client (@leeanne.bertrand)  
**Shared by:** Faisal Naseer

**Status given:**
- Milestone 1 Flutter UI prototype for sales-rep journey complete (role selection, login, shell: Homes / Map / Follow-ups / More, visit outcomes, new-sale stepper, missing-home / customer-request / sync sheets, offline/manager demo controls).
- Walkthrough build used static sample/demo data for journey screens; M1 foundation and login APIs are completed.
- QA verified against M1 test plan; interactive build shared for client review.
- Flutter login API integrated successfully against the backend using credentials / test user provided by the client team.
- Architecture / data-ownership decision diagram completed and attached as an M1 exit artifact ([architecture-data-ownership](../architecture-data-ownership.md)).

**Client outcome:** Walkthrough feedback received (dispositions, readability, offline confusion, serviceability follow-through, manager views). We clarified offline stub vs later milestone; accepted product notes.

**Follow-through (Leeanne CR → M1):** Disposition list + colors on home list card (tint bg + colored text); sale sheet names only, no color marks — implemented by CodesOrbit in M1 deliverables (see 27 Nov status + [client-decisions](../chats/client-decisions.md)).
