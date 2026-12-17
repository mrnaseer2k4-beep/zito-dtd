# DTD — Architecture and data-ownership decision record (M1)

**Status:** Ready for Zito review (share 2026-11-27)  
**Date:** 2026-11-27 (updated 2026-12-01 — Jim org/admin principles; offline map tiles demo note)  
**Related:** [glossary](glossary.md) · [rules](rules.md) · [zito-clarifications](zito-clarifications.md) · [client-decisions](chats/client-decisions.md) · [environments](environments.md) (staging Base URL / Health) · [org-control-hierarchy](rnd/org-control-hierarchy.md) · [maps Google vs Mapbox](rnd/maps-google-vs-mapbox.md) · [offline map download demo](sprints/m2/offline-map-download-demo.md)

---

## 1. Purpose

Record which system owns which data and integration concerns for the Door-to-Door (DTD) MVP so Flutter, backend, ZiP, and Beck work against a shared model before feature milestones.

---

## 2. Systems in scope

| System | Role |
|--------|------|
| **DTD Flutter app** | Field UI (reps / managers); talks to DTD backend |
| **DTD backend** | Nest API; **DTD Postgres** planned for operational data (not iDempiere) |
| **ZiP (Zito Portal)** | Extended/modified iDempiere — authoritative ERP for users, customers, products, pricing, orders, appointments |
| **Beck** | Campaign / eligibility input; consumes outbound visit/sale field events |

---

## 3. Data ownership

| Concern | System of record | Notes |
|---------|------------------|-------|
| User login identity (username / password) | **ZiP / AD_User** | CSR-style; authenticate via Zito portal APIs. OIDC not implemented yet |
| DTD Role / who may use the field app | **ZiP** (DTD Role) + DTD session context | Staging DTD Role + test user provided by Leeanne |
| Session after login (JWT, refresh, me, logout) | **DTD backend** | Portal credentials → role/context → JWT |
| Manager ↔ reps ↔ territories/addresses (org roster + reassignment) | **DTD Postgres** (planned) | **Client decided 2026-11-27:** owned/managed in DTD. **DTD path (2026-11-30):** ZiP = **login/auth only** for app users (no ZiP ERP functions for DTD reps in-app). **Jim 2026-12-01:** managers self-serve own reps/assignments; Zito full visibility + admin; keep assignment/sales history; light **admin before production** (**D-10**); keep admin simple. See [client-decisions](chats/client-decisions.md) · [draft ask](chats/draft-ask-admin-provisioning-assignment-flow.md) |
| Light DTD admin (roster CRUD, ZiP auth link, deactivate) | **DTD** (before production) | Jim Option A + 2026-12-01 principles; M2 may seed (**D-07**); Leeanne + Nick detailed Qs pending |

| Contractors, reps (`AD_User_ID` keys), territory codes, assignment events | **DTD Postgres** (planned) | Schema not applied yet — current build is auth without DTD DB; `AD_User_ID` still links login identity to ZiP |
| Visits, corrections, sync events | **DTD Postgres** (planned) | Not in use yet |
| External ID mappings (`dtd_request_id` ↔ ZiP entities) | **DTD Postgres** (planned) | Bridge keys; not implemented yet |
| Customer master, matching | **ZiP** | Route TBD in integration matrix |
| Serviceability, products, pricing | **ZiP** | Authoritative for sale path |
| Order creation | **ZiP** | Idempotent order path TBD in matrix |
| Appointment booking / **rescheduling** | **ZiP** (reuse or narrow OSGi) | In MVP; path confirmed in matrix |
| Campaign / eligibility / suppression | **Beck** → DTD | Draft v0.1 (2026-12-02): one full home list per day, not a change feed. A home missing from today's list is not visited. No separate suppression field in the draft. Not final |
| Outbound visit / sale events | **DTD server**, Beck reads | Draft v0.1: Leeanne confirmed Beck reads from the DTD server. DTD does not push. `event_id` is stable; sales also carry `dtd_request_id`. Not final |
| Missing-address exception | **DTD** capture · **Zito** validation | Clarification accepted; no new approval module |
| Customer legal forms | **Existing Zito forms & delivery** | M5; no new document system |

---

## 4. Authentication decision (current)

1. Username / password (ZiP-style).  
2. DTD backend validates via Zito portal / OSGi credentials → role/context selection → **JWT**.  
3. Endpoints: login, select context, refresh, me, logout, health.  
4. **As of 2026-11-27 (today’s work treated complete for handoff):** Nest auth deployed to **staging**; Flutter app wired to staging auth for integration/testing with the DTD test role.  
5. OIDC: not used until client implements it.  
6. No DTD database required for this auth path.

---

## 5. Integration routing (M1)

Each required ZiP capability must be recorded in the **integration decision matrix** as:

- reuse existing WS/API, or  
- Nest-owned operation, or  
- new narrow OSGi transaction  

**Must include:** authentication, customer matching, serviceability, products/pricing, order creation, appointment booking, **rescheduling**.

| Capability | Route (current) |
|------------|-----------------|
| Authentication | **Confirmed** — Zito portal APIs via Nest (CSR pattern) |
| Customer matching | TBD |
| Serviceability | TBD |
| Products / pricing | TBD |
| Order creation | TBD |
| Appointment booking | TBD |
| Rescheduling | TBD (reuse ZiP or narrow OSGi) |

*Completing the TBD rows remains an M1 exit item.*

---

## 6. Explicit non-ownership (MVP)

DTD MVP does **not** own: advanced territory drawing, automatic workload balancing, commissions, campaign authoring, historical FieldOS migration, advanced dashboards, or a new document-management system.

---

## 7. Progress vs open items

### Done / in place for M1 foundation (auth track)
- Flutter clickable journey reviewed by client  
- Auth design agreed (username/password + DTD Role)  
- Backend auth service + staging deploy + Flutter staging login integration  
- This architecture / ownership draft for Zito review  

### Still open
| Item | Owner |
|------|--------|
| ZiP integration decision matrix (all TBD rows + reschedule) | Backend + Zito tech |
| Versioned Beck in/out schemas + retry policy | Draft v0.1 in hand (2026-12-02). Pull, not push. Comments not sent. Not final — [draft](beck/2026-12-02-dtd-data-exchange-draft-v0.1.md) |
| DTD Postgres schema / migrations (M1-B02) | Backend |
| Contractor boundary proof at API | Backend + QA (needs DTD data model) |
| Map provider (Google Maps vs Mapbox) | CodesOrbit recommends **Mapbox** → James / Leeanne confirm (**D-02**); see [maps R&D](rnd/maps-google-vs-mapbox.md) |
| Offline basemap tiles / territory packs (Mapbox TileStore) | **Demo path** (Faisal → Uzair): home card when pack missing → background download + notify; homes for territory → local DB if missing ([demo](sprints/m2/offline-map-download-demo.md)). **Not** M2 exit; product still confirms offline basemap requirement. Pack geography open (**D-14** / **R-01**). Packs = **basemap only** — not turn-by-turn |
| Turn-by-turn navigation | **Out of app** — deep-link to **Google Maps / Apple Maps** (clarifications M2-F03 launch-to-navigation). **Mapbox Navigation SDK** / offline in-app TBT **out of scope** (possible later with Routing tiles + Navigation SKU; **not feasible** for current plan) — [maps R&D](rnd/maps-google-vs-mapbox.md) · RAID **A-06** / **R-07** |
| Territory homes / addresses for offline browse | **DTD Postgres** via backend snapshot/homes APIs → Flutter local store; demo may call a territory-homes pull alongside Mapbox pack |
| Production event bus / `critical-history` audit delivery (NATS JetStream vs Redpanda vs Postgres outbox + Redis Streams / LISTEN-NOTIFY) | **Hold** — Jim year-1 volumes in (**D-12** partial); still need audit retention / access patterns before lock (see [critical-history-broker](rnd/critical-history-broker.md) · [client-decisions](chats/client-decisions.md) · [raid-log](raid/raid-log.md) · [rules](rules.md)) |
| Timezones → sync / cron intervals | **Internal planning** — single-region **deploy** + UTC cron; Jim: field work may span **4 continental US TZs**, peak 3–8pm local, sync storms after offline (see [timezone-sync-cron-planning](rnd/timezone-sync-cron-planning.md)) |
| Light DTD admin milestone / permissions (**D-10**) | **Before production** (Jim principles accepted); detailed Qs → Leeanne + Nick + Faisal ([client-decisions 2026-12-01](chats/client-decisions.md) · [draft ask](chats/draft-ask-admin-provisioning-assignment-flow.md)) |

### Closed / accepted (commitment kept)
| Item | Note |
|------|------|
| Ease-of-use check with a real DTD rep on the journey | Closed — M1. Walkthrough reviewed; client no blocking UX issues; CodesOrbit confirms. (Was Demo/UAT clarification — not a new feature.) |

---

## 8. Handover / acceptance

| Step | Who | Evidence |
|------|-----|----------|
| Share this record | Faisal → Leeanne / James | Mattermost + this file |
| Acknowledge ownership model | Zito | Written ack |
| File as M1 deliverable | PM | Library + Documents; M1 exit pack |
| Revise when matrix / Beck / DB land | Backend lead | Update sections 3–5 |

**Approvers:** CodesOrbit — Fahad / Faisal · Zito — James / Leeanne  
