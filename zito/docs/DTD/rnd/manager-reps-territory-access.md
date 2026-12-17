# DTD R&D — Manager / reps / territories access (M2 org roster)

**Status:** Decided (2026-11-27) — DTD owns manager ↔ reps ↔ territories/addresses roster and reassignment; ZiP = **DTD login/auth only** (no ZiP ERP functions for DTD reps in-app). **Jim agrees with Leeanne** on DTD data ownership. **Jim org/admin principles 2026-12-01** — see below.  
**Date:** 2026-12-01  
**Audience:** Client share (product + ops) + Flutter / backend implementation  
**Related:** [architecture / data ownership](../architecture-data-ownership.md) · [client-decisions](../chats/client-decisions.md) · [M2 sprint](../sprints/m2/sprint-2026-11-30-m2-territories.md) · [RAID D-03 / D-07 / D-08 / D-10 / D-13 / R-03 / A-01](../raid/raid-log.md) · [glossary](../glossary.md)

---

## Executive summary (client share)

M2 needs a **contractor manager** to pick a target **rep** when reassigning a territory or address group — and only within that manager’s **contractor boundary**. High-level requirements already state the manager sees their own contractor’s reps and territory assignments, with no access to another contractor’s data.

**Client decision (2026-11-27):** Manager ↔ reps ↔ territories/addresses (including joiners, leavers, and reassignment) are managed **inside the DTD application**. Historical client wording referenced ZiP for sales-rep ERP access requirements; **DTD product assumption (2026-11-30):** ZiP is used for **DTD login/auth only** — no ZiP ERP functions for DTD reps through this app. **Jim agrees with Leeanne** on DTD data-ownership posture for the roster.

Login identity still comes from **ZiP** (`AD_User` + DTD Role). Org structure for M2 is **not** listed or provisioned from ZiP.

| Approach | What it does | Fit after client decision |
|----------|--------------|---------------------------|
| **A. Live ZiP API** (org list) | Backend asks ZiP on each manager “list my reps / territories” | **Not chosen** for manager/rep/territory management |
| **B. Cron / batch sync from ZiP** | Scheduled pull of org roster from ZiP into DTD | **Not chosen** as org SoR; obsolete for M2 roster path |
| **C. SCIM provisioning** | IdP pushes user/group changes into DTD | Not required for M2 org roster; revisit only if Zito later standardizes IdP |
| **D. DTD-owned roster** (chosen) | DTD Postgres holds contractor / manager / rep / territory links; managers maintain assignments in DTD | **Chosen path** for M2 |

**Recommendation (locked):** Build and maintain the contractor manager ↔ reps ↔ territories roster **in DTD**. Do **not** wait on a ZiP live list or extract for org structure. Keep ZiP for **DTD auth/login only**. Assignment **operations** (effective-dated reassignment + audit) stay in DTD as already planned.

Commercial amounts are intentionally omitted.

---

## 1. Purpose (historical ask → decision)

Originally CodesOrbit asked whether ZiP could list reps under a contractor / related territories, and preferred discovering a live ZiP list (Option A) or thin cron sync (Option B).

**Client reply:** Scope review concluded this should be managed inside DTD; ZiP covers sales-rep ERP data access only.

**Closed for M2 org structure:** “Confirm with Ahmad whether ZiP can list reps under contractor” — no longer the path for roster/org. Identity still authenticates via ZiP `AD_User`.

This note supports RAID **D-03** (remaining non-auth ZiP matrix), **D-07** (DTD seed reps/territories), **D-08** (manager staging user), **R-03** / **A-01** (DTD owns roster + assignment ops).

**Out of scope for this R&D:** Full HR/IdP rollout; commissions/settlement rosters; advanced territory polygon editing; Zito-wide manager cross-contractor dashboards beyond MVP isolation rules.

---

## 2. Product need (manager UX + authz)

From high-level requirements and the M2 sprint:

| Actor | Must be able to | Must not |
|-------|-----------------|----------|
| **Contractor manager** | See own contractor’s **reps**; reassign territory / address group to a rep; require effective date + reason | See or reassign another contractor’s data |
| **Rep** | See own assignments | Enumerate other contractors’ reps |
| **Zito sales management** (later / broader) | Cross-contractor visibility as authorized | Bypass audit on assignment changes |

**Minimum data for M2 manager picker**

| Field | Why |
|-------|-----|
| Stable user id (ZiP `AD_User_ID` or agreed Rep ID) | Reassignment target; audit; sale attribution; login tie |
| Display name | Manager UI |
| Active / DTD-eligible flag | Hide disabled users |
| Contractor id | Boundary checks |
| Optional: current territory codes | Helps picker / workload view; assignment detail still from DTD |

Territory **assignment history** (effective-dated events, prior visit history for the new assignee) remains a **DTD** concern. Joiner/leaver/territory changes are applied in DTD’s own store (admin/manager flows), not awaited from a ZiP org feed.

---

## 3. Ownership split (locked)

| Concern | System of record | Notes |
|---------|------------------|-------|
| Login identity, password, DTD Role | **ZiP** | **Auth only** for DTD app login — no ZiP ERP functions in DTD |
| Org membership: manager ↔ contractor ↔ reps | **DTD** | Client decided 2026-11-27; not ZiP-listed |
| Territory / address operational roster + reassignment | **DTD Postgres** | Managers maintain in DTD |
| Territory **tech-region codes ↔ Beck mapping** | Confirm in Beck/matrix as needed | Separate from DTD org roster ownership |
| Operational **assignments** (who works which addresses when) | **DTD Postgres** | Reassignment + immutable audit |
| Visit / sale events | **DTD** → Beck | Separate from roster |
| ZiP ERP / OSGi sales functions for DTD field reps | **Out of DTD app path** | DTD does not call ZiP ERP for rep fieldwork |

---

## 4. Option A — Live ZiP API (org list) — not chosen

**Idea (historical):** On manager login / reassignment screen, the DTD backend calls ZiP and receives the allowed rep list (and territory list if available).

**Status:** **Obsolete for M2 org structure** after client decision. Do not block M2 on discovering or building a ZiP “list reps under contractor” API.

Auth still uses ZiP portal APIs; that path is unchanged.

---

## 5. Option B — Cron / batch sync from ZiP — not chosen for org SoR

**Idea (historical):** Scheduled pull of contractor/user/territory membership from ZiP into DTD tables.

**Status:** **Not the org system of record.** DTD owns and edits the roster. A future one-way helper import (e.g. seed assist) is optional ops convenience only — not required to justify M2 design.

Useful tables below still apply to **DTD-side** assignment ops and seed (D-07), independent of ZiP sync.

**Freshness (product) — now a DTD ops concern**

| Change type | Guidance for M2 |
|-------------|-----------------|
| Rep deactivated / moved contractor | Update in DTD roster; hide from old manager picker |
| New hire needs reassignment target | Add in DTD with ZiP `AD_User_ID` after they can log in |
| Territory code rename / map change | Coordinate with Beck mapping as needed; DTD holds operational codes |

---

## 6. Option C — SCIM (provisioning)

**Idea:** SCIM or equivalent push so an identity source creates/updates/deactivates users and group membership in DTD.

**Status:** Not required for M2 org roster given DTD-owned management. Park unless Zito later standardizes enterprise provisioning.

**Note:** OIDC for **login** remains deferred until the client implements it. SCIM is **provisioning**, not a substitute for today’s username/password + DTD Role login.

---

## 7. Chosen path — DTD-owned roster + assignment ops

| Dimension | Locked approach |
|-----------|-----------------|
| Org roster (manager / reps / contractor boundary) | **DTD Postgres** + manager/admin UI/API |
| Assignment writes (effective date, reason, audit) | **DTD Postgres** — keep **territory-assignment + sales** history |
| Login | **ZiP** `AD_User` + DTD Role |
| ZiP role for DTD users | **Auth/login only** |
| Manager day-to-day | Self-serve own contractor’s reps + assignments **without routine Zito intervention** (Jim 2026-12-01) |
| Zito / Admin | Full visibility + admin across all contractors; light admin **before production** (**D-10**); keep org/admin **simple**; minimize duplicate entry |
| Offline manager reassignment | **Decided (Jim 2026-11-30, D-13)** + CodesOrbit notify: manager reassignment **online-only**; soft concurrent-manager **warning** if easy; **after change, notify other manager(s)** that XYZ reassigned; **notify reps on reconnect** if territory changed offline; **preserve offline visit/sales**; email/approval optional (draft ask) |
| Contractor boundary enforcement | Check DTD roster + assignment write; never trust client-only target list |

**M2 implementation sketch**

1. Manager JWT carries ZiP user id + selected DTD context.  
2. `GET …/managers/me/reps` (DTD) → read DTD roster filtered by contractor.  
3. Reassignment write validates contractor boundary server-side.  
4. Schema tables for `contractor`, `rep` (`ad_user_id`), `manager` link, `territory` / address assignment — seed for staging (**D-07**).

---

## 8. What CodesOrbit builds for M2

1. Schema tables for `contractor`, `rep` (`ad_user_id`), `manager` link, `territory` code — populated from **seed/mock** or DTD admin (**D-07**).  
2. Reassignment API enforces **contractor_id** on manager session vs target rep.  
3. Roster source for org = **DTD** (not `zip_live` / `zip_sync` for org structure).  
4. Staging **manager** user from Leeanne (**D-08**) for QA.  
5. Document joiner/leaver as DTD roster updates (no ZiP org feed lag).

---

## 9. Remaining open items (narrowed)

Org-structure questions for ZiP list/API are **closed**. Still useful:

1. Staging pilot: **one contractor, ≥2 reps, manager user** + seed territories/addresses (**D-07** / **D-08**).  
2. Non-auth ZiP matrix rows still open (**D-03**) — customer match, serviceability, orders, appointments, etc.  
3. Beck territory-code mapping where sale/install path needs it — separate from DTD org roster ownership.  
4. Optional later: whether any IdP/SCIM program should provision *login-eligible* users into DTD (not required to unblock M2).  
5. Concurrent reassignment vs offline snapshot — **closed (D-13, Jim 2026-11-30)** + peer-manager notify: online-only; soft warning if easy; **notify other managers** after XYZ reassigns; reconnect notify; preserve offline visit/sales; email/approval TBD in draft ask.  
6. **D-10 admin before production** — Jim principles accepted; **Leeanne + Nick** still answering detailed provisioning Qs ([draft ask](../chats/draft-ask-admin-provisioning-assignment-flow.md)).

---

## 10. Decision path (completed)

1. Client decided DTD manages manager/reps/territories inside the app.  
2. Close ZiP-list path for M2 org structure; keep ZiP for **DTD auth only**.  
3. Recorded in [client-decisions](../chats/client-decisions.md); RAID **R-03** / **A-01** aligned.  
4. Proceed with DTD schema + seed + manager reassignment APIs.  
5. **D-13 (Jim 2026-11-30):** online-only; soft warning; peer-manager notify after reassignment; reconnect notify; preserve offline visit/sales.

---

## 11. Version

| Version | Date | Change |
|---------|------|--------|
| 0.1 | 2026-11-27 | Initial R&D: manager → reps under contractor + territories; live ZiP API vs cron sync vs SCIM; open questions for Chad/Leeanne |
| 0.2 | 2026-11-27 | Client decided DTD-owned roster/org; Option A/B not chosen for org; ZiP = auth/ERP access only; Ahmad ZiP-list ask closed for M2 org structure |
| 0.3 | 2026-11-30 | Jim agrees with Leeanne on DTD data ownership for roster; push D-09 spike noted in M2 sprint docs |
| 0.4 | 2026-11-30 | **D-13 decided (Jim):** manager reassignment online-only; prefer concurrent-manager warning if easy; notify reps on reconnect if territory changed offline; preserve offline visit/sales |
| 0.5 | 2026-11-30 | ZiP = **DTD auth only** (no in-app ZiP ERP for reps); D-13 + **notify other managers** after XYZ reassigns; email/approval optional in draft ask |
| 0.6 | 2026-12-01 | Jim org/admin principles: simple admin; manager self-serve; Zito full visibility; history; **admin before production** (**D-10**); Leeanne/Nick detailed Qs |
