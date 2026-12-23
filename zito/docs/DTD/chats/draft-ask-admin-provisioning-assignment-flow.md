# Draft — Client ask: admin provisioning + territory assignment flow

**To:** Leeanne / Jim (James) / Nick  
**From:** CodesOrbit (Faisal / team)  
**Status:** Sent — Jim principles accepted 2026-12-01. The locked flow is [Locked user requirements](../locked-requirements.md). Jim, 9 Dec 2026, 11:41 PM: managers and reps sign in with Keycloak. A manager connects reps to territories and homes. Creating territories and homes is the admin panel. A sales rep is enrolled the same way as a manager. The working enrollment and the Keycloak login are on the Flow tab of [Authentication flow using SSO](../sso-authentication.md). Docs is the first tab. Dustin said on 23 December 2026 that admins use the same SSO and MFA sign-in. See [that note](client-decisions.md#2026-12-23-dustin-admins-use-the-same-sso-and-keycloak-admin-rest-api-is-enough).  
**Date:** 2026-11-30 (reply logged 2026-12-01)  
**Note:** Conversational use-case check. **Seed** for current milestone app flows; **admin required before production** (Jim principle / **D-10**). App users from [Jim capacity](https://chat.zitomedia.net/residential-customer-app-review/pl/c57ckiwheirq7e4e1brbeuoose) (**D-12**). Principles: [Jim reply](https://chat.zitomedia.net/residential-customer-app-review/pl/w5p8k1yg9jrjxr835ke89wbzco).

---

## Message (paste)

Hi Leeanne / Jim —

Wanted to walk through how we’re picturing the DTD people/org flow, and confirm a few points before we lock schema and seed data for territories / reassignment.

**Upfront:** For the **current milestone** we will **seed** the contractor org, managers, reps, and territories the app needs. A **functional admin panel** ships on a milestone that lands **before production** (Jim: admin needed to operate DTD must be available before prod) — same rules; M2 may still seed for field-app demos.

**Jim guiding principles (accepted 2026-12-01 — Leeanne/Nick may challenge):** keep org/admin simple; contractor managers run their own reps + assignments without routine Zito help; Zito keeps full visibility + admin across all contractors/reps/territories/sales; keep history of territory assignments and sales on reassignment; minimize duplicate data entry; admin before production.

---

### 0) Who uses the DTD app

From Jim’s capacity note, field/app users are:

| Who | In the app? | How we read it |
|-----|-------------|----------------|
| **Reps** | **Yes** | Work through contractors (not Zito employees); primary field users |
| **Contractor managers** | **Yes** | See / reassign that contractor’s reps and territories |
| **Contractor** | **No login** | Org / company boundary only — Admin maintains the record later |
| **Admin** | **Dashboard only** (later) | Provisions people and links; not a field-app role |

Cross-contractor isolation is assumed throughout (managers only see resources under their own contractor) — we won’t re-ask that.

---

### 1) Admin (later) — provisioning

**Use case — stand up a contractor team**

1. Admin creates a **Contractor** org record (boundary only — not a login).
2. Admin adds **Managers** under that contractor (they log into the DTD app).
3. Admin adds **Reps** under that contractor and **links** each to a **ZiP login** so they can sign into DTD.
4. Admin and/or managers set initial territories / address assignments.
5. On leave, Admin **deactivates** in DTD; visit/sales history is kept.

**What we’re assuming**

- **ZiP = login / auth only for DTD.** Reps (and managers, if they also use ZiP) authenticate with ZiP username/password so DTD can issue its own session. The DTD app does **not** use ZiP for ERP functions for these users — no ZiP ERP screens or ERP APIs as part of DTD field work.
- **DTD** owns contractor ↔ manager ↔ rep ↔ territory/assignment.
- Day-to-day joiners/leavers later run through light **DTD admin**, not ongoing CodesOrbit seed.

**Questions**

1. Confirm: **Contractor** is org-only (no contractor person login on the DTD app)?
2. Do **managers** also log in via **ZiP auth** (same pattern as reps), or DTD-only accounts (invite email + password)?
3. Who is **Admin** — DTD-only operator, or reuse an existing ZiP/iDempiere admin for the dashboard?
4. When Admin adds a **rep**, is it always “link an existing ZiP user,” or can Admin create someone who is not in ZiP yet?
5. Please confirm **ZiP auth-only for DTD** (no ZiP ERP functions for DTD reps through this app) — or tell us if any ZiP ERP use is still expected for reps.

---

### 2) Managers assigning territories

**Use case — manager runs turf**

1. Manager (online) sees reps under their contractor.
2. Manager assigns / **reassigns** a territory or address group to a rep (effective date + reason + who/what/when audit).
3. New assignee gets permitted history; prior assignee loses that turf after the change.
4. Manager reassignment stays **online-only**; offline reps keep last snapshot until sync; offline visit/sales are preserved (as Jim confirmed).

**What we’re assuming for assignment rules**

- A **rep can hold more than one territory** at once (same contractor), unless you say otherwise.
- **One primary assignee** per territory / address group at a time; reassignment moves it (unless you want shared turf).
- **Two managers under the same contractor** can both reassign that contractor’s reps (with audit). Per Jim: show a **warning** when another manager already changed the assignment, if easy. **After the reassignment completes**, we will **notify the other manager(s)** that an already-assigned rep / territory was reassigned by **Manager XYZ** (e.g. in-app and/or push once that channel exists).

**Questions**

6. Can one **rep** hold **multiple territories** at once? (Default: **yes**.)
7. Can **two managers** (same contractor) both assign territories to the **same** rep? (Default: **yes**, with audit + warning + peer notify as above.)
8. Is territory ownership **exclusive** (one primary assignee), or can two reps share overlapping turf? (Default: **exclusive** / one primary.)
9. Who does the **first** assignment of a new territory — **Admin**, **Manager**, or both?
10. For the peer-manager notify after reassignment — is **in-app + push** (when push lands) enough, or do you also want **email**?
11. Should any reassignment require **approval** (e.g. second manager or Admin) before it sticks, or is notify-after-the-fact enough?

**Update 2026-12-09 (Jim), item 3:** Creating and editing a territory, including adding or removing homes, is for Chris and Nick on the administrative dashboard. A contractor manager assigns and reassigns that contractor’s reps to territories already allocated to the contractor, and does not modify the territory. He asked whether this resolves item 3. See [client decisions](client-decisions.md#2026-12-09-jim-who-creates-a-territory-item-3).

**Open, same day:** How Chris and Nick sign in to that dashboard, and how it loads the rep and manager lists. Either each has a ZiP admin-role account that can list reps and managers, or the dashboard uses its own sign-in and reads those lists the way CSR does, with a super-admin account held on the server. Not sent. See [client decisions](client-decisions.md#2026-12-09-how-chris-and-nick-sign-in-to-the-admin-dashboard).

---

### 3) Current milestone vs before production

| Now (field-app milestone) | Before production (**D-10**) |
|---------------------------|------------------------------|
| Seed: ≥1 contractor org, manager(s), ≥2 reps, territories, sample assignments | Functional **admin** CRUD, ZiP **auth** link, deactivate-with-history |
| Field app: **reps** + **managers**; ZiP used for **login only** | Managers self-serve own reps/assignments; Zito cross-contractor visibility + admin; stop relying on CodesOrbit seed for routine roster changes |

We’ll seed what the app needs to demo and test. Detailed answers on **1, 2, 5, 6–8, 10, 11** (and any challenge to Jim’s principles) from **Leeanne / Nick** unblock architecture.

Thanks,  
CodesOrbit

---

## Internal tracking

| Topic | Working assumption |
|-------|--------------------|
| App users | Reps + contractor managers; contractor = org only (**D-12** Jim) |
| ZiP for DTD | **Auth / login only** — no ZiP ERP functions for DTD reps in this app |
| Cross-contractor | Understood / not re-asked |
| Concurrent managers (**D-13**) | Soft warning if easy + **notify other manager(s)** that XYZ reassigned; optional ask: email / approval |
| Seed vs admin | Seed for current app milestone; **admin before production** (Jim principles / **D-10**) |
| Jim principles | Simple org/admin; manager self-serve; Zito full visibility/admin; history; minimize duplicate entry |

Related: [client-decisions](client-decisions.md) · [org-control-hierarchy](../rnd/org-control-hierarchy.md) · [manager-reps](../rnd/manager-reps-territory-access.md) · RAID **D-07 / D-08 / D-10 / D-12 / D-13 / D-09**
