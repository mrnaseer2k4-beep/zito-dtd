# M2 — Parallel 2-week plan (Mon–Fri)

| Field | Value |
|-------|--------|
| **Window** | Mon 2026-11-30 → Fri 2026-12-11 (10 working days) |
| **Milestone** | M2 — Territories, Assignments, Maps & Reassignment |
| **Team** | Noman (backend) · Uzair (Flutter) · Usman (QA) · Ahmad (support / staging) |
| **Related** | [Sprint](sprint-2026-11-30-m2-territories.md) · [Test strategy](test-strategy-and-plan.md) · [Offline map download demo](offline-map-download-demo.md) · [RAID](../../raid/raid-log.md) · [Environments](../../environments.md) · [Mapbox R&D](../../rnd/maps-google-vs-mapbox.md) |

**Goal:** Ship rep dashboard + list + map (or list-only interim) + assignment snapshot cache + manager reassignment with history/audit. Beck campaign/suppression if ready; otherwise flag-off and defer.

**Tag:** Reassignment / assignment-write / audit work carries **`critical-history`** ([rules](../../rules.md)). Capacity **D-12** — Jim volumes in (partial); do not lock audit event bus until retention/access patterns land ([critical-history-broker](../../rnd/critical-history-broker.md)). Design sync for multi-hour offline + concurrent reconnect. Push (**D-09**) is a tagged **`spike`** (~2d FE+BE + 1d testing) — milestone decision after spike; not an M2 exit until recommended in ([section 11](#11-spike-push-notifications-d-09)).

**Org / admin (Jim 2026-12-01):** Principles accepted — keep admin simple; managers self-serve own reps/assignments; Zito full visibility + admin across contractors; keep assignment **and sales** history; minimize duplicate entry; **DTD admin before production** (**D-10**). M2 still **seeds** roster (**D-07**). Detailed Qs: Faisal ↔ Leeanne + Nick ([client-decisions](../../chats/client-decisions.md)).

**Spike (D-09):** Client (Jim) wants **basic push** — new assignments, reassignments, follow-up reminders; asks M2 vs later. CodesOrbit runs ~**2-day** Flutter + backend spike + **1 day** testing in this sprint window; **milestone after spike** (not an automatic M2 exit item). See [client-decisions](../../chats/client-decisions.md) · [RAID D-09](../../raid/raid-log.md).

---

## 1. Parallel tracks (who owns what)

| Track | Owner | Focus |
|-------|--------|--------|
| **T1 Backend** | Noman | Schema, seed, read APIs, reassignment, audit/history, snapshot API, Beck stub/flag; **D-09 push spike (SP-1)** |
| **T2 Flutter** | Uzair | Staging wire, dashboard, list, map, cache UI, reassignment UI, Beck badges if ready; **D-09 push spike (SP-2)**; optional **offline map download demo** (FL-4b / **D-14**, not exit) |
| **T3 QA** | Usman | Cases from day 1; API smoke → UI → security → snapshot → exit criteria; **D-09 spike test (SP-3, ~1 day)** |
| **T4 Support** | Ahmad | Staging health, Postgres/migrations assist, map keys/env, metrics/backup checks; assist push staging if needed |

Client chase (maps, Beck, seed, reassignment rules, role UX) sits with PM / Leeanne; CodesOrbit does not idle behind those — see slip playbooks below.

---

## 2. What can run in parallel

| Work | With | Blocked by | Notes |
|------|------|------------|--------|
| Schema + migrations (BE-1) | Staging DB (Ahmad) | D-04 Postgres | Day 1 start — critical path |
| Seed fixtures (BE-2) | Schema | D-07 client seed (or CodesOrbit mock) | Mock unblocks QA if client late |
| Read APIs (BE-3) | Flutter shells (FL-2/3 mocks) | BE-1 | Contract freeze early for Flutter |
| Flutter env + auth shell (FL-1) | API smoke (QA-4) | D-06 staging URL | Independent of territories |
| Dashboard + list UI (FL-2/3) | BE-3 (or mocks → live) | — | Swap mocks when APIs land |
| Map UI scaffold (FL-4) | List | D-02 keys | Scaffold without keys; unavailable state |
| Snapshot API design (BE-6) | Read API stabilize | BE-3 | Design W1; implement W2 |
| Reassignment API (BE-4) + UI (FL-6) `critical-history` | Audit/history (BE-5 / FL-7) `critical-history` | BE-1; rules ack preferred | Online-first; immutable who/what/when |
| Beck columns + flag (BE-7/8) | Badges (FL-8) | D-01 | Stub if late — do not block exit |
| QA visibility / regression | Every merge to staging | Seed + users | **Not** deferred to last 2 days |
| Map keys / DevOps (DO-1) | FL-4 integrate | D-02 | Parallel chase Week 1 |
| Push spike SP-1/SP-2 (~2d FE+BE) | Core list path | D-09 (client replied) | Parallel capacity; not on critical path for M2 exit |
| Push spike test SP-3 (~1d) | After SP-1/SP-2 smoke | SP-1, SP-2 | Then recommend M2 vs later |

**Critical path:** Postgres → schema → read APIs → Flutter dashboard/list → reassignment → snapshot. **Map is parallel** once keys exist; **Beck is optional** for M2 exit if flagged off. **D-09 push spike** is parallel assessment — full push not an M2 exit item until milestone is chosen after the spike.

---

## 3. Client dependencies (needed Week 1)

| Dependency | RAID | If late |
|------------|------|---------|
| Map vendor + keys | D-02 | Ship list-only; map “unavailable”; keep R-01 scoped (no offline tiles) |
| Beck schemas or written deferral | D-01 | Feature-flag off; M2-BECK-03 N/A; no crash (R-02) |
| Seed / pilot contractor data | D-07 | CodesOrbit mock seed; swap when client CSV lands |
| Reassignment rules (who / effective date) | — | Implement sensible defaults; confirm with Leeanne/Chad before demo |
| Login role UX | D-05 / I-01 | Keep current post-login flow until client decides |
| Ownership ack (DTD owns assignment ops) | R-03 / A-01 | **Jim agrees with Leeanne** on DTD roster ownership — proceed; escalate only if ZiP conflict |
| Push notifications (assignments / reassignments / follow-up reminders) | D-09 | Tagged **`spike`** (~2d FE+BE + 1d test); decide M2 vs later after spike — do not block critical path |

---

## 4. Day-by-day plan

### Week 1 — Online foundation (Mon 11-30 → Fri 12-04)

| Day | Noman (backend) | Uzair (Flutter) | Usman (QA) | Ahmad |
|-----|-----------------|-----------------|------------|--------|
| **Mon 11-30** | Kickoff; start BE-1 schema + migrations | FL-1 staging env; auth shell; confirm D-06 | Entry checklist; M1 auth regression (QA-4 / M2-REG-*) | Confirm staging health; Postgres provision (D-04) |
| **Tue 12-01** | BE-1 finish; BE-2 seed (mock if needed) | FL-2 dashboard shell (mock → API when ready) | Seed validation; role accounts; case prep A/B | Assist migrations; chase map keys (D-02) |
| **Wed 12-02** | BE-3 read APIs (territories, assignments, addresses, workload) | FL-2 wire live; start FL-3 list | Smoke read APIs; M2-UI-01/02 draft | Staging deploy; Postman/env notes |
| **Thu 12-03** | BE-3 harden scoping; start BE-6 snapshot design; **SP-1 push spike start** if capacity | FL-3 search/filters; FL-4 map scaffold (unavailable if no key); **SP-2** if capacity | M2-UI-10/11/13; scope checks (QA-1 start) | Map/env if keys land; metrics sketch (DO-2); assist push staging if SP-1 starts |
| **Fri 12-04** | Contract freeze for reads; BE-9 contract tests; Beck stub plan (BE-7 flag); continue **SP-1** | Polish FL-2/3; walkthrough UX if capacity (I-02); continue **SP-2** | Mid-sprint: dashboard + list + auth pass; log defects | Backup plan for assignment tables (DO-3 prep) |

**Week 1 exit bar:** Staging has schema + seed; read APIs scoped; Flutter dashboard + list usable online; QA has executed visibility/regression cases; map keys chased (integrated or list-only path confirmed); push spike started or scheduled for Week 2 without blocking core path.

### Week 2 — Reassignment, snapshot, map, exit (Mon 12-07 → Fri 12-11)

| Day | Noman (backend) | Uzair (Flutter) | Usman (QA) | Ahmad |
|-----|-----------------|-----------------|------------|--------|
| **Mon 12-07** | BE-4 reassignment API + authz `critical-history`; finish **SP-1** if still open | FL-6 reassignment UI start `critical-history`; finish **SP-2** if still open | M2-MGR-02/03 (reject paths) early `critical-history` | Deploy reassignment; map keys if still open |
| **Tue 12-08** | BE-5 history + audit events `critical-history` | FL-6 finish; FL-7 history for new assignee `critical-history` | M2-MGR-01/04/05 `critical-history`; continue QA-1; start **SP-3** if SP-1/SP-2 ready | Staging data for manager scenarios |
| **Wed 12-09** | BE-6 snapshot + incremental endpoints | FL-5 local store + freshness UI; FL-4 map if keys | M2-SYNC-01–04; M2-UI-20–23 (or Blocked); continue **SP-3** | DO-1 keys; DO-2 latency/sync metrics |
| **Thu 12-10** | BE-7/8 Beck if ready else flag; BE-9 finalize | FL-8 badges if ready; polish + offline browse | Full suite pass; severity triage; **SP-3** wrap + M2 vs later note | DO-3 backup/restore check |
| **Fri 12-11** | Fix P0/P1; demo data freeze | Demo build; list-only if map still blocked | Exit criteria sign-off; demo note (live vs cache vs mock); **D-09 milestone recommendation after spike** | Staging stable for demo |

**Week 2 exit bar (M2):** New assignee sees permitted history; cross-contractor reassignment rejected; assignment snapshot usable offline; map shipped or list-only with clear unavailable; Beck on or explicitly deferred; **D-09 spike complete with M2-vs-later recommendation** (full push not required for M2 exit).

---

## 5. QA baked in (not last 2 days only)

| When | QA focus | Cases |
|------|----------|--------|
| Days 1–2 | Entry + auth regression | M2-REG-01/02, entry criteria |
| Days 3–5 | Online dashboard/list + scope | M2-UI-01/02/10/11/13; QA-1 start |
| Days 6–7 | Reassignment security first (`critical-history`) | M2-MGR-02/03 then 01/04/05/06 |
| Days 8–9 | Snapshot + map consistency | M2-SYNC-*; M2-UI-20–23 |
| Day 10 | Exit + Beck N/A if deferred | Exit criteria; M2-BECK-03 if needed |

Usman logs defects by severity per [rules](../../rules.md). Do not wait for “feature complete” to start QA-1 / QA-4.

---

## 6. Slip playbooks

| If… | Do this | Do **not** |
|-----|---------|------------|
| **Maps slip (D-02)** | List + navigate-via-external if coords exist; map unavailable state; FL-4 integrate when keys arrive | Block dashboard/list/reassignment/snapshot; treat offline Mapbox pack as **demo only** ([offline-map-download-demo](offline-map-download-demo.md)), not M2 exit (R-01 / D-14) |
| **Beck slips (D-01)** | Columns stubbed + flag off; document deferral; QA marks Beck N/A | Block M2 exit; invent campaign rules without contract (R-02) |
| **Postgres late (D-04)** | Ahmad + Noman escalate day 1; no mock-only “done” for persistence stories | Build Flutter-only demos as exit |
| **Client seed late (D-07)** | CodesOrbit mock ≥1 contractor, 2+ reps, territories, addresses, sample visits | Idle QA waiting for CSV |
| **Reassignment rules unclear** | Ship effective date + reason + contractor boundary; note open questions | Cross-contractor or ZiP-as-SoR without ack (R-03) |

---

## 7. Ceremony / check-ins (lightweight)

| When | What |
|------|------|
| Daily | 15-min standup: blockers only (esp. D-02, D-01, D-04) |
| Fri 12-04 | Mid-sprint: online path demo; decide map interim vs integrate |
| Fri 12-11 | M2 exit review vs sprint exit criteria |

---

## 8. One-page ownership checklist

- [ ] **Noman:** BE-1…BE-9 (schema → reads → reassignment → snapshot → Beck flag)
- [ ] **Uzair:** FL-1…FL-8 (env → dashboard/list → map → cache → manager UI); FL-4b offline-map **demo** if capacity ([demo](offline-map-download-demo.md))
- [ ] **Usman:** QA-1…QA-4 continuous; exit sign-off Fri 12-11
- [ ] **Ahmad:** Staging, Postgres, map env, metrics, backup check
- [ ] **Client chase:** maps, Beck, seed, rules, role UX; ownership ack (**Jim agrees with Leeanne** on DTD roster — closed for planning); admin/org detailed Qs with **Leeanne + Nick** (Jim principles / **D-10** before prod)
- [ ] **Spike (D-09):** SP-1…SP-3 push assessment; milestone call after spike (`spike`)

---

## 9. PM chase schedule (Faisal) — client deps one day early

**Rule:** PM chase date = one working day before needed-by. Friday chase covers Monday need. Confirm “received” the morning of the need date so Backend / Flutter / QA do not discover a miss mid-day.

**Audience:** Faisal (PM). Client owners from [stakeholders](../../stakeholders.md) and [RAID](../../raid/raid-log.md).

### 9.1 Client dependency chase table

| Client dependency | RAID | Who on client | Needed-by | PM chase date | Track impact | Fallback if still pending |
|-------------------|------|---------------|-----------|---------------|--------------|---------------------------|
| Staging backend URL stable + Flutter env | D-06 | Ahmad / Uzair (confirm); Leeanne if access blocked | Mon 2026-11-30 | Fri 2026-11-28 | Flutter, QA | Use last known staging URL; log A-02 verify at kickoff; block only if auth smoke fails |
| DTD Postgres on staging | D-04 | Ahmad / DevOps (escalate via Leeanne if Zito-side) | Mon 2026-11-30 | Fri 2026-11-28 | Backend | Escalate day 1; no persistence “done” on mock-only; schema work waits |
| Seed / pilot contractor data (CSV or written OK to mock) | D-07 | Leeanne | Tue 2026-12-01 | Mon 2026-11-30 | Backend, QA | CodesOrbit mock seed (≥1 contractor, 2+ reps, territories, addresses, sample visits); swap when CSV lands |
| Map vendor decision (Google vs Mapbox) | D-02 | James / Leeanne | Tue 2026-12-01 | Mon 2026-11-30 | Flutter | Proceed list-first; scaffold map unavailable; keep R-01 (no offline tiles in M2) |
| Login role UX preference (picker vs CSR checkbox) | D-05 / I-01 | Leeanne | Wed 2026-12-02 | Tue 2026-12-01 | Flutter | Keep current post-login flow until client decides |
| Ownership ack (DTD owns assignment ops) | R-03 / A-01 | James / Leeanne | Wed 2026-12-02 | Tue 2026-12-01 | Backend | **Jim agrees with Leeanne** — treat roster ownership closed; formal architecture-record ack still welcome |
| Push spike (assignments / reassignments / follow-up reminders) `spike` | D-09 | Jim replied; CodesOrbit spike | After ~3 working days of spike | Start when capacity parallel to list/reassignment | Flutter, Backend, QA | Milestone decision after spike; do not block M2 critical path |
| Map keys / Firebase–GCP access | D-02 | James / Leeanne / DevOps | Thu 2026-12-03 | Wed 2026-12-02 | Flutter, QA | Ship list-only; map “unavailable”; integrate when keys arrive |
| Beck schemas **or** written deferral to M2+1 | D-01 | Beck / Leeanne | Fri 2026-12-04 (deferral/stub plan); Thu 2026-12-10 (on or flag-off) | Thu 2026-12-03 (deferral); Wed 2026-12-09 (final) | Backend, Flutter, QA | Feature-flag off; stub columns; M2-BECK-03 N/A; no invented campaign rules (R-02) |
| Reassignment rules (who may reassign; effective date) `critical-history` | — | Leeanne / Chad | Mon 2026-12-07 | Fri 2026-12-04 | Backend, Flutter, QA | Sensible defaults (reason + effective date + contractor boundary); confirm before demo; audit who/what/when |

### 9.2 Day-by-day matrix (Backend | Flutter | QA | PM)

| Day | Backend | Flutter | QA | PM (Faisal) |
|-----|---------|---------|-----|-------------|
| **Mon 11-30** | Schema/migrations start; blocked without Postgres | Staging env + auth shell; confirm D-06 | Entry checklist; M1 auth regression | Confirm D-06 / D-04 received. Chase D-07 seed + D-02 vendor decision (tomorrow’s need) |
| **Tue 12-01** | Finish schema; seed (mock if needed) | Dashboard shell (mock → API) | Seed validation; role accounts | Confirm seed / vendor decision received. Chase D-05 role UX + ownership ack (tomorrow’s need) |
| **Wed 12-02** | Read APIs (territories, assignments, addresses, workload) | Wire dashboard live; start list | Smoke read APIs | Confirm role UX / ownership received (or proceed on fallback). Chase D-02 map keys (tomorrow’s need) |
| **Thu 12-03** | Harden scoping; snapshot design start | List filters; map scaffold | Scope / UI cases | Confirm map keys received **or** list-only path locked. Chase Beck deferral/stub plan (tomorrow’s need) |
| **Fri 12-04** | Contract freeze; Beck stub plan | Polish dashboard/list | Mid-sprint online path pass | Confirm Beck deferral/stub written. Chase reassignment rules (Monday’s need). Mid-sprint: map interim vs integrate |
| **Mon 12-07** | Reassignment API + authz | Reassignment UI start | Manager reject paths early | Confirm reassignment rules received (or defaults). Re-chase D-02 keys if map still open |
| **Tue 12-08** | History + audit events | Finish reassignment; history UI | Manager happy-path cases | Confirm rules in use on staging. Chase any open map-key follow-ups for Wed integrate |
| **Wed 12-09** | Snapshot + incremental endpoints | Local store + freshness; map if keys | Snapshot + map consistency | Confirm map status (integrated vs unavailable). Chase Beck final schemas **or** written deferral (tomorrow’s need) |
| **Thu 12-10** | Beck on **or** flag-off; contract tests | Badges if ready; polish | Full suite; severity triage | Confirm Beck received **or** flag-off documented. Confirm no new client blockers for exit |
| **Fri 12-11** | P0/P1 fixes; demo data freeze | Demo build; list-only if map blocked | Exit sign-off | Confirm demo note (live vs cache vs mock; Beck on/off; map status). No open chase that blocks exit |

### 9.3 Quick reminder for standup

Daily standup (15 min): Faisal reports chase status for **tomorrow’s** needed-by rows in 9.1, then confirms anything due **today**. Escalate D-04 / D-02 / D-01 first — those hit Backend, Flutter, and QA together.

---

## 10. Open planning (internal — not client chase)

| Topic | Stance | Note |
|-------|--------|------|
| Timezones → sync / cron intervals | **Single-region deploy** + UTC cron; Jim: field work may span **4 US TZs**, peak 3–8pm local, sync storms after offline | [timezone-sync-cron-planning](../../rnd/timezone-sync-cron-planning.md) · capacity **D-12** |
| Org / light DTD admin (**D-10**) | Jim principles accepted; **admin before production**; M2 = seed only for field-app exit | [client-decisions 2026-12-01](../../chats/client-decisions.md) · [draft ask](../../chats/draft-ask-admin-provisioning-assignment-flow.md) · Leeanne/Nick detailed Qs |
| Offline map download demo (Faisal → Uzair) | **Parallel demo**, not M2 exit — home card + Mapbox pack + homes → local DB | [offline-map-download-demo](offline-map-download-demo.md) · [maps R&D](../../rnd/maps-google-vs-mapbox.md) · RAID **D-14** / **R-01** |


---

## 11. Spike — Push notifications (D-09)

**Tag:** `spike` — assessment only; full push is **not** an M2 exit until the spike recommends inclusion.

| Field | Value |
|-------|--------|
| **RAID** | **D-09** |
| **Client (Jim)** | Basic push useful for **new assignments**, **reassignments**, **scheduled customer follow-up reminders**; asks M2 vs later |
| **Effort** | ~**2 days** app FE + backend + **1 day** testing |
| **Subtasks** | SP-1 (BE) · SP-2 (Flutter) · SP-3 (QA) — see [sprint spike](sprint-2026-11-30-m2-territories.md#spike-push-notifications-d-09) |
| **Scheduling** | Parallel to critical path when capacity allows (prefer after read APIs stabilize); do not slip dashboard/list/reassignment/snapshot for the spike |
| **Outcome** | Written recommend: include thin push in M2 **or** defer — **milestone decision after spike** |

Related: [client-decisions](../../chats/client-decisions.md) · [RAID](../../raid/raid-log.md) · [test strategy](test-strategy-and-plan.md)
