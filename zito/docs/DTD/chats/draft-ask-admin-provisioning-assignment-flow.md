# Draft — Client ask: admin provisioning + territory assignment flow

**To:** Leeanne / Jim (James) / Nick  
**From:** CodesOrbit (Faisal / team)  
**Status:** Answers logged 2026-12-08. One question still open: who creates the rep.  
**Date:** Ask 2026-11-30 (Jim principles 2026-12-01). Leeanne’s “please review” note about 2026-12-02. Leeanne’s PDF reply and Faisal’s recommendation about 2026-12-04. Chris’s answers about 00:30 PKT on 2026-12-08.  
**Note:** Conversational use-case check. **Seed** for current milestone app flows; **admin required before production** (Jim principle / **D-10**). App users from [Jim capacity](https://chat.zitomedia.net/residential-customer-app-review/pl/c57ckiwheirq7e4e1brbeuoose) (**D-12**). Principles: [Jim reply](https://chat.zitomedia.net/residential-customer-app-review/pl/w5p8k1yg9jrjxr835ke89wbzco). Posts: [client-decisions](client-decisions.md).

---

## Answers

The 30 Nov ask assumed **one exclusive primary** rep per territory. **Chris replaced that** on 2026-12-08. Territory ownership is **not** exclusive.

| Point | Answer | Who |
|-------|--------|-----|
| Contractor | The **company**, not a person. **No contractor login.** | Chris |
| Manager login | Managers use the **same login as reps.** | Chris |
| Admins | **Nick Wilson** and **Chris Ruding.** | Leeanne, on the PDF reply. Chris did not restate this. |
| ZiP link | **Create the ZiP user first**, then the admin **links** that account. | Leeanne, on the PDF reply. Chris did not restate this. |
| ZiP ERP | **No ZiP ERP use** in this app. | Leeanne, on the PDF reply. Chris did not restate this. |
| Rep and territories | One rep can hold **multiple territories.** | Chris |
| Two managers | A contractor can have **two managers**, and **both can assign.** | Chris |
| Territory ownership | **Not exclusive.** Areas have had **3 to 5 reps** working the same area at once. That is **rare**, but it happens. | Chris |
| First assignment of a new territory | **Admin or manager** (both). | Chris |
| Peer notify after reassignment | **Push and email.** Chris asked “can we do a push and email?” The client wants **both.** | Chris |
| Approval before a reassignment sticks | **No.** | Chris |
| Contractor boundary | Agents must **stay assigned to the proper contractor** for invoicing and area assignment. | Chris |
| Who stands the org up | The admin creates the **contractor** and the **manager**. The manager adds and deletes **territories**. | Leeanne |

**Still open — who creates the rep.** Do not treat either side as the rule.

- **Leeanne:** the manager adds and deletes reps.
- **Faisal:** the admin creates and updates the rep and sets the contractor, because a ZiP people list does not show the contractor, and people already in DTD under another contractor must be left off a manager’s list.
- **Chris did not choose.**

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
| **Contractor managers** | **Yes** | See / reassign that contractor’s reps and territories. **Same login as reps** (Chris, 2026-12-08). |
| **Contractor** | **No login** | The **company**, not a person (Chris, 2026-12-08). Admin maintains the record. |
| **Admin** | **Dashboard only** (later) | **Nick Wilson** and **Chris Ruding** (Leeanne). Not a field-app role. |

Cross-contractor isolation stands. Chris: agents must stay assigned to the proper contractor for invoicing and area assignment.

---

### 1) Admin (later) — provisioning

**Use case — stand up a contractor team**

1. Admin creates a **Contractor** company record (no login). Leeanne: the admin creates the contractor. Chris confirmed the contractor is the company, not a person.
2. Admin adds **Managers** under that contractor. They use the **same login as reps.** Leeanne: the admin creates the manager.
3. **Who creates the rep is still open.** Leeanne: the manager adds and deletes reps. Faisal: the admin creates and updates the rep and sets the contractor, because a ZiP people list does not show the contractor, and people already in DTD under another contractor must be left off a manager’s list. Chris did not choose.
4. Leeanne: **create the ZiP user first**, then the admin **links** that account. **No ZiP ERP use** in this app. Chris did not restate these.
5. **First assignment** of a new territory can be done by **admin or manager.** Leeanne: the manager adds and deletes territories.
6. On leave, deactivate in DTD; visit/sales history is kept. The person stays tied to the proper contractor.

**What we’re assuming**

- **ZiP = login / auth only for DTD.** Reps and managers use that same login so DTD can issue its own session. The DTD app does **not** use ZiP for ERP functions — no ZiP ERP screens or ERP APIs as part of DTD field work. Leeanne confirmed no ZiP ERP use. Chris did not restate it.
- **DTD** owns contractor, manager, rep, and territory assignment.
- Day-to-day joiners/leavers later run through light **DTD admin**, not ongoing CodesOrbit seed. Which role creates the rep is the open point above.

**Questions — answered, except who creates the rep**

1. **Contractor** is the company, not a person. No contractor login. **Answered (Chris).**
2. **Managers** use the same login as reps. **Answered (Chris).**
3. **Admins** are Nick Wilson and Chris Ruding. **Answered (Leeanne).** Chris did not restate this.
4. Create the ZiP user first, then the admin links that account. **Answered (Leeanne).** Chris did not restate this. This does not decide who creates the DTD rep.
5. No ZiP ERP use in this app. **Answered (Leeanne).** Chris did not restate this.

---

### 2) Managers assigning territories

**Use case — manager runs turf**

1. Manager (online) sees reps under their contractor.
2. Manager assigns a territory or address group to a rep (effective date + reason + who/what/when audit). A contractor can have two managers, and both can assign.
3. Assigning a rep **does not remove** the other reps already on that territory. The new rep gets the history they are permitted to see. The others stay.
4. Manager reassignment stays **online-only**; offline reps keep last snapshot until sync; offline visit/sales are preserved (as Jim confirmed).
5. After the reassignment completes, notify the other manager(s). Chris wants that notice by **push and email.** No approval before it sticks.

**Assignment rules (Chris, 2026-12-08, unless noted)**

- A **rep can hold more than one territory** at once (same contractor).
- Territory ownership is **not exclusive.** The 30 Nov ask had assumed one primary assignee. Chris replaced that. Areas have had **3 to 5 reps** working the same area at once. That is rare, but it happens.
- **Two managers** under the same contractor can both assign (with audit). Per Jim: show a **warning** when another manager already changed the assignment, if easy.
- **First assignment** of a new territory: **admin or manager.**
- Peer notify: **push and email.**
- **No approval** before a reassignment sticks.

**Questions**

6. Can one **rep** hold **multiple territories** at once? **Yes (Chris).**
7. Can **two managers** (same contractor) both assign? **Yes. Both can assign (Chris).**
8. Is territory ownership **exclusive**? **No (Chris).** Not one primary assignee. 3 to 5 reps on the same area has happened. Rare, and it happens.
9. Who does the **first** assignment of a new territory? **Admin or manager (Chris).**
10. Peer-manager notify: Chris asked “can we do a push and email?” **Push and email (Chris).**
11. Approval before a reassignment sticks? **No (Chris).**

---

### 3) Current milestone vs before production

| Now (field-app milestone) | Before production (**D-10**) |
|---------------------------|------------------------------|
| Seed: ≥1 contractor org, manager(s), ≥2 reps, territories, sample assignments | Functional **admin** CRUD, ZiP **auth** link, deactivate-with-history |
| Field app: **reps** + **managers**; same login; ZiP is not used for ERP in this app | Managers assign for their contractor; Zito admins are Nick Wilson and Chris Ruding; stop relying on CodesOrbit seed for routine roster changes |

We’ll seed what the app needs to demo and test. The numbered questions above are answered except **who creates the rep.**

Thanks,  
CodesOrbit

---

## Internal tracking

| Topic | Working assumption |
|-------|--------------------|
| App users | Reps + contractor managers; contractor = the company, no login (Chris 2026-12-08) |
| ZiP for DTD | Login only. Create the ZiP user first, then the admin links it. No ZiP ERP in this app (Leeanne; Chris did not restate) |
| Admins | Nick Wilson and Chris Ruding (Leeanne) |
| Cross-contractor | Agents stay on the proper contractor for invoicing and area assignment (Chris) |
| Territory cardinality | Rep holds multiple territories. Territory is **not** exclusive: 3 to 5 reps on one area has happened; rare (Chris). Replaces one primary assignee. |
| Managers | A contractor can have two managers; both can assign (Chris) |
| First assignment | Admin or manager (Chris) |
| Peer notify | Push and email (Chris). No approval gate (Chris) |
| Who creates the rep | **Open.** Leeanne: manager adds and deletes reps. Faisal: admin creates and updates the rep and sets the contractor. Chris did not choose. |
| Seed vs admin | Seed for current app milestone; **admin before production** (Jim principles / **D-10**) |
| Jim principles | Simple org/admin; manager self-serve; Zito full visibility/admin; history; minimize duplicate entry |

Related: [client-decisions](client-decisions.md) · [org-control-hierarchy](../rnd/org-control-hierarchy.md) · [manager-reps](../rnd/manager-reps-territory-access.md) · RAID **D-07 / D-08 / D-10 / D-12 / D-13 / D-09**
