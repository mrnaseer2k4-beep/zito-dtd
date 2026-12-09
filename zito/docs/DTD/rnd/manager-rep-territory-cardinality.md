# DTD R&D — Manager / Sales Rep / Territory DB cardinality

**Status:** Evidence extract, with the 2026-12-08 client answers on assignment cardinality and the 2026-12-09 home-visibility confirm  
**As of:** 2026-12-09 (Asia/Karachi)  
**Audience:** PM, backend schema, Flutter authz  
**Related:** [org-control-hierarchy](org-control-hierarchy.md) · [manager-reps-territory-access](manager-reps-territory-access.md) · [client-decisions](../chats/client-decisions.md) · [architecture-data-ownership](../architecture-data-ownership.md) · [M2 sprint](../sprints/m2/sprint-2026-11-30-m2-territories.md) · HLR v19 · Minimal Clarifications PDF (task plan + actor flows)

**Extraction rules applied:** Cite evidence; separate **active assignment** from **change-request / reassignment history**; do **not** invent cardinality where sources only describe visibility or ownership; mark **GAP** when silent.

---

## 1. Verdict (PM)

| Relationship | Active / membership cardinality (what sources support) | Confidence |
|--------------|--------------------------------------------------------|------------|
| **Contractor → Manager** | **1:N.** A contractor can have **two managers**, and **both can assign** (Chris, 2026-12-08). Not recorded as a cap of two. | High |
| **Contractor → Rep** | **1:N** (rep under one contractor) | High |
| **Manager → Rep** | **Control via contractor, not a separate org edge** — manager sees / reassigns **that contractor’s** reps. No documented exclusive 1:1 manager–rep reporting line. | High for control scope; **GAP** on subset reporting |
| **Rep → Territory / address group (active)** | **M:N.** One rep can hold **multiple territories** (Chris, 2026-12-08). One territory can have **several active reps.** Chris: areas have had **3 to 5 reps** working the same area at once. That is **rare**, but it happens. This **replaces** the old default of one exclusive primary assignee. A write still names the rep being added or removed. | High — client answer |
| **Manager → Territory** | **No ownership edge** — managers reassign; they do not “own” territories as SoR | High |
| **Territory ↔ Rep over time** | **Effective-dated assignment events** (history) independent of address visit history | High |

**Ownership (locked, not cardinality):** DTD Postgres owns contractor / manager / rep / territory–address org links + reassignment; ZiP = login + ERP access only (Leeanne 2026-11-27; Jim agree 2026-11-30).

---

## 2. Active assignment vs change requests

Keep these in separate tables / concepts in the schema. Do not collapse them into one mutable FK without history.

| Concern | What sources say | Evidence |
|---------|------------------|----------|
| **Active / operational assignment** | Rep works from **current** assigned territories / addresses / approved offline **assignment snapshot**. Dashboard shows **current territory**. Visit/sale work is scoped to the logged-in rep’s assignments. | HLR: “Sales rep: assigned addresses…”; Clarifications M2-F01 “current territory”; Clarifications actor flow Rep step 1 “authorized contractor and territory **assignments**”; M2 sprint US-M2-01…04 |
| **Change request / reassignment write** | Manager (within contractor) selects a **territory or address group**, **one** authorized target rep, **effective date + reason**; immutable **assignment audit**; address **visit history** stays on the address and is independent of who is currently assigned. | Clarifications M2-B02/B03, actor flow Contractor Manager steps 3–5; M2 US-M2-05; HLR section 6 “reassignment, time-bound access, overrides with reasons and historical assignment events”; HLR actor/assignment “effective-dated assignment events” |
| **Admin roster / territory link (before production)** | Light DTD admin (Option A): contractor/user CRUD, membership, ZiP auth link, **territory assignments** — Jim: **before production**; M2 may still **seed** for field app | client-decisions 2026-11-27 + Jim principles 2026-12-01 (**D-10**); org-control-hierarchy |

---

## 3. Pairwise evidence table

### 3.1 Contractor ↔ Manager

| Claim | Cardinality read | Status | Evidence |
|-------|------------------|--------|----------|
| Manager belongs **under** a contractor (not above contractors) | Manager **N:1** Contractor | **Supported** | org-control-hierarchy: “Managers and reps belong **under** a contractor”; “Manager \| Under one contractor…” |
| Contractor boundary contains managers | Contractor **1:N** Manager (at least allowed) | **Supported (plural)** | org-control-hierarchy: “all managers, reps, and assignments for that unit”; Can: “A **manager** belongs to a **contractor**” |
| Exactly one manager per contractor | 1:1 | **Closed — not required** | Chris, 2026-12-08: a contractor can have **two managers**, and **both can assign.** Seed may still use one manager. Not a cap of two. |

### 3.2 Contractor ↔ Sales Rep

| Claim | Cardinality read | Status | Evidence |
|-------|------------------|--------|----------|
| Rep under one contractor | Rep **N:1** Contractor | **Supported** | org-control-hierarchy: “Rep \| Under one contractor…”; Clarifications: manager “Login within **one** contractor boundary”; cross-contractor reassignment rejected for contractor manager |
| Contractor has multiple reps | Contractor **1:N** Rep | **Supported** | HLR: “own contractor’s **reps**”; M2 seed “≥2 reps”; org diagram Rep A / Rep B |

### 3.3 Manager ↔ Sales Rep

| Claim | Cardinality read | Status | Evidence |
|-------|------------------|--------|----------|
| Manager lists / controls reps **of the same contractor** | Control **1:N** within contractor (visibility + reassignment targets) | **Supported** | HLR: “Contractor manager: own contractor’s **reps**, territory assignments…”; Clarifications capability matrix: View assigned addresses = **Contractor**; Reassign = **Within contractor**; manager-reps R&D product table |
| Explicit manager–rep membership table separate from contractor | Dedicated M:N or 1:N reporting line | **GAP** | Sources describe “contractor’s reps,” not “reps reporting only to this manager.” Schema sketch says “`manager` link” without defining exclusivity ([manager-reps-territory-access](manager-reps-territory-access.md) section 7–8) |
| Manager can see another contractor’s reps | — | **Forbidden** | HLR + org-control-hierarchy Cannot list; Clarifications exit: unauthorized cross-contractor reassignment rejected |

### 3.4 Sales Rep ↔ Territory / address group

| Claim | Cardinality read | Status | Evidence |
|-------|------------------|--------|----------|
| A rep may have multiple assigned territories/addresses at once | Active Rep **1:N** Territory/address (group) | **Supported (wording)** | org-control-hierarchy: “owns assigned **territories/addresses**”; Clarifications Rep flow: “territory **assignments**” (plural); HLR “assigned addresses” |
| Reassignment targets a single rep | Write picks **one** target rep for a territory / address group | **Supported** | Clarifications: “choose an authorized **target representative**”; M2-F05 / M2-B02 “target contractor/rep”; US-M2-05 |
| Two reps may hold the **same** territory as concurrent **active** assignees | Active **M:N** | **Client answer (Chris, 2026-12-08)** | Not exclusive. Areas have had **3 to 5 reps** on the same area at once. Rare, and it happens. Do **not** enforce one active rep per territory. |
| Territory exclusive to one active rep after reassignment | Active Territory **N:1** Rep | **Retired** | The 30 Nov ask used this as the default. Chris replaced it. No unique “one active rep” constraint. |
| Assignment history over time | Temporal events (effective-dated), not overwrite-only | **Supported** | HLR: “effective-dated assignment events”; “historical assignment events”; Clarifications M2-B03 immutable assignment audit; address visit history **independent** of current assignment |
| Every assigned rep sees every home on a shared territory, including homes another rep already dispositioned | Visibility, not a new assignment edge | **Client answer (Chris, 2026-12-09)** | Door-by-door splitting stays outside the app. Managers and admins direct that activity outside the app. Do **not** add a home-by-home assignment row for that split. |

### 3.5 Manager ↔ Territory

| Claim | Cardinality read | Status | Evidence |
|-------|------------------|--------|----------|
| Manager owns territories as org parent | — | **Not supported** | Hierarchy: contractor is boundary; manager **reassigns** among that contractor’s reps |
| Manager may reassign multiple territories/address groups within contractor | Operational **1:N** control actions | **Supported** | Clarifications “Move territory or addresses”; capability matrix “Reassign territory/addresses … Within contractor” |

### 3.6 Cross-contractor (out of M2 contractor-manager model)

| Claim | Notes | Evidence |
|-------|-------|----------|
| Zito sales management may reassign **across** contractors | Later / broader actor — **not** MVP contractor-manager hierarchy | Clarifications actor flow 9.3; org-control-hierarchy “Later (out of M2)” |

---

## 4. Source coverage checklist

| Source | Readable? | Cardinality-relevant yield |
|--------|-----------|----------------------------|
| [client-decisions](../chats/client-decisions.md) | Yes | **Ownership** lock (DTD roster). **2026-12-08 (Chris):** rep M:N territory, not exclusive (3 to 5 reps on one area, rare); two managers, both can assign. **2026-12-09 (Chris):** every assigned rep sees every home, including homes another rep already dispositioned. Door splitting stays outside the app. |
| [org-control-hierarchy](org-control-hierarchy.md) | Yes | Strongest membership wording (under one contractor; plural territories on rep; control within contractor) |
| [manager-reps-territory-access](manager-reps-territory-access.md) | Yes | Roster SoR + reassignment to one target rep; schema sketch names without FK cardinalities |
| [architecture-data-ownership](../architecture-data-ownership.md) | Yes | DTD Postgres owns roster + assignment events; no pairwise cardinality |
| HLR v19 (`DTD_Sales_Application_High_Level_Requirements_v19.docx`) | Yes (docx extract) | Role visibility; assignment workflow; effective-dated events; time-bound access |
| Project Overview v6 | Yes | DTD owns field capture and assignments; no Manager–Rep–Territory numbers |
| Minimal Clarifications PDF (task plan + actor flows) | Yes (PDFKit text extract 2026-11-30) | M2 reassignment to one target; capability matrix; actor flows |
| M2 sprint / parallel plan | Yes | Stories match Clarifications; seed ≥2 reps; no new cardinality beyond that |
| Postgres schema / migrations | **Not present yet** | architecture: schema not applied; cannot verify implemented FKs |

---

## 5. Gaps (do not guess in schema)

1. **Concurrent active assignees:** **Closed (Chris, 2026-12-08).** More than one rep can be active on the same territory. He cited **3 to 5** reps on one area. Rare, and it happens.  
2. **Rep multi-territory:** **Closed (Chris, 2026-12-08).** One rep can hold multiple territories at once.  
3. **Manager count per contractor:** **Closed for the asked case (Chris, 2026-12-08).** A contractor can have two managers, and both can assign. Not recorded as a maximum of two.  
4. **Manager–rep subset:** Does a manager see **all** contractor reps, or only a reporting subset?  
5. **Assignment grain:** Territory-only vs address-group as the assignable unit (Clarifications/M2 allow territory **or** address group). **Closed for door splitting (Chris, 2026-12-09):** the app does not assign homes one by one. Every agent assigned to a territory sees every home, including homes another agent has already statused. Managers and admins direct that activity outside the app. Territory versus address-group stays open.  
6. **Time-bound access:** HLR mentions it; M2 stories require effective date + reason — confirm end-date / temporary grant rules for MVP.  
7. **Physical DB constraints:** No applied DTD schema yet to verify unique indexes or junction tables.

---

## 6. Draft client questions

1. At any given effective date, may **more than one** sales rep be **actively** assigned the same territory (or same address group)? **Answered 2026-12-08 (Chris): yes.** Not exclusive. 3 to 5 reps on one area has happened. Rare, and it happens.  
2. May one sales rep hold **multiple** territories as **concurrent active** assignments (not only sequential history)? **Answered 2026-12-08 (Chris): yes.**  
3. Can a contractor have **multiple** managers, each with full reassignment rights over **all** of that contractor’s reps? **Answered 2026-12-08 (Chris): a contractor can have two managers, and both can assign.** Not a cap of two. Whether every manager sees every rep (versus a subset) is still question 4.  
4. Should manager visibility be **all reps under the contractor**, or a **named manager↔rep** roster subset?  
5. For M2, is the assignable unit always **territory and/or address group** as in the Clarifications actor flow? **Door-by-door splitting is outside the app (Chris, 2026-12-09).** Territory versus address-group is still open.  
6. Does “time-bound access” in HLR require an **end date** on M2 reassignment, or is effective **start** + reason enough for first release?

---

## 7. Schema implication (non-prescriptive)

Until gaps close, prefer modeling that **does not invent** exclusivity:

- Membership: `contractor_id` on manager and on rep (**N:1**).  
- Active assignment: explicit assignment row(s) with effective dating. **M:N** (Chris, 2026-12-08): several reps may be active on one territory, and one rep may hold several territories. Do **not** add a unique constraint of one active rep per territory. Agents stay on the proper contractor for invoicing and area assignment.  
- Home list for an assigned rep: every home on that territory, including homes another rep has already dispositioned (Chris, 2026-12-09). No home-level assignment row for door splits. Managers and admins direct that activity outside the app.  
- Reassignment / audit: append-only change events (`critical-history`), separate from visit history.  
- Manager→rep picker: filter by **same contractor** until Q4 answers a subset link.

---

## 8. Version

| Version | Date | Change |
|---------|------|--------|
| 0.1 | 2026-11-30 | Initial evidence extract from client-decisions, org hierarchy, manager-reps R&D, architecture, HLR v19, Clarifications PDF (PDFKit), M2 sprint; gaps + draft client questions |
| 0.2 | 2026-12-08 | Chris: not exclusive (3 to 5 reps on one area, rare); one rep, multiple territories; two managers, both can assign. Retires the one-primary default. |
| 0.3 | 2026-12-09 | Chris: every assigned rep sees every home, including homes another rep already dispositioned. Door splitting stays outside the app. |
