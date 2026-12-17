# Sprint: M2 Territories, Assignments, Maps & Reassignment

## Sprint goal

By the end of this sprint, field reps can see their territories and assigned addresses on a list and a map, managers can reassign work without losing history, and reps can browse their assigned work offline (read-only) when connectivity is weak.

| Field | Value |
|-------|--------|
| **Sprint start** | Monday 2026-11-30 (Asia/Karachi) |
| **Sprint end** | Friday 2026-12-11 (2 weeks ≈ plan Weeks 3–4) |
| **Milestone** | M2 — Territories Assignments Maps and Reassignment |
| **Objective** | Rep work queue (dashboard, list, map) + manager minimal reassignment without losing history |
| **RAID** | Global log — [raid-log.md](../../raid/raid-log.md) (see D-01…D-07, **D-09** push spike, **D-14** offline-map demo homes API, R-01…R-04; capacity **D-12** holds event-bus / `critical-history` audit delivery — [RND](../../rnd/critical-history-broker.md)) |
| **Offline map demo** | Parallel (not exit) — [offline-map-download-demo.md](offline-map-download-demo.md) (Faisal → Uzair; Mapbox pack + homes local DB) · [maps R&D](../../rnd/maps-google-vs-mapbox.md) |
| **Definition of Done** | Global — [definition-of-done.md](../../definition-of-done.md) (all stories/subtasks) |
| **Tags** | Reassignment / assignment-write / audit → **`critical-history`** ([rules](../../rules.md)). Push assessment → **`spike`** (D-09). |

---

## 0. Mobile-first & cache strategy (decision)

DTD is a **mobile-first** field app: UI and data paths assume phone use, intermittent connectivity, and **local cache then sync**.

**Recommendation for M2:**  
1. **Week 1 — Online APIs first** for dashboard/list/reassignment against staging (correct contracts, scoping, authz).  
2. **Same sprint, not a later milestone — add assignment snapshot cache** as soon as read APIs stabilize (M2-F04 / M2-B04 are M2 exit criteria).  
3. Do **not** build a full offline write queue for visits/sales in M2 (that’s later); do **not** wait until “all flows clear” to add *any* cache — M2 explicitly needs an **approved assignment snapshot**.

**Why not cache-everything in parallel from day 1:** parallel cache without stable payloads causes double rework.  
**Why not APIs-only until “flows clear”:** you’d miss the M2 offline-snapshot exit and train the team on always-online habits.

**Pattern:** API = source of truth when online → write through to local store → UI reads store → show last-sync; mutations that exist in M2 (reassignment) stay online-first unless queued by a later story.

---

## 1. Inputs required (before / early sprint)

| Input | From | Why |
|-------|------|-----|
| Stable staging Nest base URL + health | Ahmad / DevOps | Flutter env; M1 auth regression |
| DTD test users + DTD Role on staging | Leeanne (done) / confirm still valid | Login + role boundaries |
| Decision: login → role screen vs CSR checkbox | Leeanne | Flutter auth UX (I-01) |
| **DTD Postgres** provisioning on staging | DevOps / Ahmad | Persist territories, assignments, audit |
| Seed data: ≥1 contractor, ≥2 reps, territories, addresses, sample visits | Leeanne / Zito or CodesOrbit mock | Demo & QA |
| Map provider choice + API keys (or interim Google for staging) | James / Leeanne / DevOps | M2-F03 / M2-D01 (D-02) |
| Beck campaign/suppression field list or “defer to M2+1” | Beck / Leeanne | M2-B05/B06 (D-01) |
| Ack on architecture / data-ownership (DTD owns assignment ops) | James / Leeanne | **Jim agrees with Leeanne** on DTD roster/data ownership (R-03 / A-01); formal architecture-record ack still welcome |
| Disposition reference (from walkthrough feedback) | Leeanne (attached earlier) | UX pass if scheduled |
| Push notifications milestone fit (assignments / reassignments / follow-up reminders) | Jim replied; CodesOrbit **spike** | Assess M2 vs later — see [spike](#spike-push-notifications-d-09) (D-09) |
| Offline reassignment conflict rule (online-only + reconnect notify + preserve visit/sales) | **Jim decided (D-13)** | Manager reassignment online-only; soft concurrent-manager warning if easy; notify on reconnect; preserve offline visit/sales |
| Org / admin principles + detailed provisioning Qs | Jim principles 2026-12-01; Leeanne + Nick | Keep admin simple; managers self-serve; Zito full visibility; history; **admin before production** (**D-10**). M2 still seeds (**D-07**). See [client-decisions](../../chats/client-decisions.md) |

---

## 2. Client / Zito dependencies

| Dependency | Client owner | Needed by | Blocked work if late |
|------------|--------------|-----------|----------------------|
| Map vendor + credentials / Firebase-GCP access | James, Leeanne | Week 1 | Map integrate (can ship list-only interim) |
| Beck schemas (or written deferral) | Beck via Leeanne | Week 1 | Campaign/suppression on cards |
| Staging seed / pilot contractor data | Leeanne | Week 1 | End-to-end QA & demo |
| Confirm reassignment rules (who may reassign; effective date rules) | Leeanne / Chad | Week 1 | M2-B02 / M2-F05 |
| Login role UX preference | Leeanne | ASAP | Auth shell update |
| Ownership record ack | James / Leeanne | Week 1 | Schema confidence — **Jim agrees with Leeanne** on DTD roster ownership; proceed |
| Push milestone (M2 vs later) after **spike** | Jim / CodesOrbit | After spike (~3 working days) | Full push channel not committed until spike reports (D-09) |

---

## Spike — Push notifications (D-09)

**Tag:** `spike` — **not** an M2 exit deliverable until the spike recommends inclusion.

| Field | Value |
|-------|--------|
| **RAID** | **D-09** |
| **Client input** | Jim: basic push useful for **new assignments**, **reassignments**, **scheduled customer follow-up reminders**; asks M2 vs later |
| **Effort** | ~**2 days** app FE + backend spike + **1 day** testing |
| **Owners** | Flutter (Uzair) + Backend (Noman) + QA (Usman) for the test day |
| **Outcome** | Fit/risk note: ship thin push in M2 **or** defer to later milestone — **milestone decision after spike** |
| **Out of spike** | Production polish, full preference center, rich media, or unrelated notification types |

**Spike acceptance (thin):**
- [ ] Identify provider path + device-token registration sketch (staging-safe)
- [ ] Event triggers listed for assignment create, reassignment, scheduled follow-up reminder
- [ ] FE/BE thin path exercised end-to-end or clearly blocked with residual risks
- [ ] 1-day test pass documents what works, what fails, and M2 capacity impact
- [ ] Written recommend: **include in M2** / **defer** (with rationale)

Related: [client-decisions](../../chats/client-decisions.md) · [parallel plan section 11](parallel-two-week-plan.md#11-spike-push-notifications-d-09) · [test strategy](test-strategy-and-plan.md)

---

## 3. User stories

### US-M2-01 — Rep sees my work
**As a** DTD sales rep  
**I want** a dashboard of my assignment totals, visits, follow-ups, sync queue, and current territory  
**So that** I know what to work today.

**Acceptance criteria:**
- [ ] Shows only data for the logged-in rep/contractor context
- [ ] Totals match list/API for visits, follow-ups, queued sync, current territory
- [ ] Loading / empty / error states on phone layout
- [ ] After snapshot exists: opens from cache if offline, with last-sync shown
- [ ] Global DoD satisfied

### US-M2-02 — Rep browses addresses
**As a** rep  
**I want** a searchable/filterable territory & address list with status and assignment detail  
**So that** I can pick the next door.

**Acceptance criteria:**
- [ ] Search and filters work on staging seed data
- [ ] Status/assignment detail visible per row
- [ ] Suppressed / do-not-contact addresses not startable as a visit (or clearly blocked)
- [ ] Scoped to assignments; no other contractor’s addresses
- [ ] Usable from cached snapshot when offline (read-only)
- [ ] Global DoD satisfied

### US-M2-03 — Rep uses map + list
**As a** rep  
**I want** map markers, map/list switch, and open-in-maps navigation  
**So that** I can navigate my turf.

**Acceptance criteria:**
- [ ] Markers consistent with list for the same assignment set
- [ ] Switch map ↔ list keeps selection context
- [ ] Launch-to-navigation opens **external** maps (**Google Maps / Apple Maps** / geo) with coordinates/address — user leaves the app (**not** in-app Mapbox Navigation; RAID **A-06**)
- [ ] Missing map key: list still works; map shows clear unavailable state
- [ ] Global DoD satisfied

### US-M2-04 — Rep works from cached assignments
**As a** rep  
**I want** a cached assignment snapshot with last-sync / freshness  
**So that** I can see assigned work when connectivity is weak.

**Acceptance criteria:**
- [ ] Backend serves approved snapshot (+ incremental cursor/version)
- [ ] Client persists snapshot locally; UI reads cache first when offline
- [ ] Freshness / last-sync visible; user can pull-to-refresh when online
- [ ] Does **not** claim full offline visit/sale — assignment browse only
- [ ] Global DoD satisfied

### US-M2-05 — Manager reassigns work `critical-history`
**As a** contractor manager  
**I want** to reassign a territory or address group to a rep with effective date and reason  
**So that** coverage stays correct without losing history.

**Acceptance criteria:**
- [ ] Only authorized manager roles can reassign within contractor boundary
- [ ] Cross-contractor reassignment rejected with clear error
- [ ] Effective date + reason required; immutable audit event stored (`critical-history`: who / what / when)
- [ ] Newly assigned rep sees permitted prior visit history for those addresses
- [ ] Online-first for M2 (reassignment requires connectivity unless later story queues it) — **D-13 decided**
- [ ] Prefer warning if another manager already changed the assignment (if easy) — **D-13**
- [ ] On reconnect, notify rep if territory changed while offline; preserve offline visit/sales — **D-13**
- [ ] Global DoD satisfied

### US-M2-06 — Campaign / suppression visibility
**As a** rep  
**I want** campaign/priority/eligibility/suppression attributes on assignments when Beck provides them  
**So that** I don’t work do-not-contact or wrong campaign doors.

**Acceptance criteria:**
- [ ] Fields shown when Beck contract/data present
- [ ] Suppressed addresses cannot enter actionable visit flow
- [ ] If Beck late: feature-flagged off with no crash; documented deferral
- [ ] Global DoD satisfied

---

## 4. System stories

### SS-M2-01 — Scoped read APIs
Territory, assignment, address, workload reads with contractor/rep scoping (M2-B01).

### SS-M2-02 — Reassignment transaction `critical-history`
Atomic reassignment + effective date + reason + target (M2-B02).

### SS-M2-03 — History & audit `critical-history`
Address-level visit history independent of assignment; immutable assignment audit (M2-B03).

### SS-M2-04 — Offline snapshot API
Approved assignment snapshot + incremental cursor/version (M2-B04).

### SS-M2-05 — Beck field consumption
Ingest/store campaign, suppression, priority, eligibility, effective-date (M2-B05); enforce suppression (M2-B06).

### SS-M2-06 — Observability & map config
Map keys/env restrictions; metrics for latency, sync, reassignment failures; backup/restore for assignment/audit (M2-D01–D03).

---

## 5. Subtasks (by stream)

### Backend (Noman + Ahmad)
| Id | Subtask | Story | Dep | Tags |
|----|---------|-------|-----|------|
| BE-1 | Finalize M1-B02 DTD schema (contractors, reps, territories, assignments, addresses, visits, audit, sync) + migrations on staging | SS-M2-01 | D-04 | `critical-history` (audit tables) |
| BE-2 | Seed script / fixtures for pilot contractor | SS-M2-01 | D-07 | |
| BE-3 | Read APIs: territories, assignments, addresses, workload + scoping | US-M2-01/02 | BE-1 | |
| BE-4 | Reassignment API + authz (no cross-contractor) | US-M2-05 | BE-1 | `critical-history` |
| BE-5 | Visit history read + assignment audit events | US-M2-05 | BE-1 | `critical-history` |
| BE-6 | Assignment snapshot + incremental sync endpoints | US-M2-04 | BE-3 | |
| BE-7 | Beck field columns + ingest stub or real (flag) | US-M2-06 | D-01 | |
| BE-8 | Suppression enforcement in visit-entry guard | US-M2-06 | BE-7 | |
| BE-9 | Contract tests + Postman updates | All | — | |

### Flutter (Uzair)
| Id | Subtask | Story | Dep | Tags |
|----|---------|-------|-----|------|
| FL-1 | Wire staging env; post-login role flow per client decision | M1 carry | D-05 | |
| FL-2 | Dashboard (totals, follow-ups, sync count, territory) | US-M2-01 | BE-3 | |
| FL-3 | Address/territory list + search/filters/status | US-M2-02 | BE-3 | |
| FL-4 | Map view + markers + list switch + navigate | US-M2-03 | D-02 | |
| FL-4b | **Demo (not M2 exit):** home card when assigned territory map missing offline; Download → background Mapbox pack + success notify; homes API → local DB if missing | [offline-map demo](offline-map-download-demo.md) | D-02, D-14 | |
| FL-5 | Local assignment store + snapshot cache + freshness UI (after BE-3 stable; parallel to FL-2/3 polish) | US-M2-04 | BE-6 | |
| FL-6 | Manager reassignment UI | US-M2-05 | BE-4 | `critical-history` |
| FL-7 | Show prior visit history for new assignee | US-M2-05 | BE-5 | `critical-history` |
| FL-8 | Campaign/suppression badges (if fields ready) | US-M2-06 | BE-7 | |
| FL-9 | Walkthrough UX fixes (contrast, dispositions) if capacity | I-02 | — | |

### QA (Usman)
| Id | Subtask | Story | Tags |
|----|---------|-------|------|
| QA-1 | Visibility boundaries (rep / contractor mgr / Zito mgr) | M2-Q01 | |
| QA-2 | Reassignment + effective date + history + audit | M2-Q02 | `critical-history` |
| QA-3 | Map/list consistency, filters, suppression, snapshot freshness | M2-Q03 | |
| QA-4 | Auth regression from M1 | M2-Q04 | |

### DevOps
| Id | Subtask | Tags |
|----|---------|------|
| DO-1 | Map keys + env restrictions | |
| DO-2 | Staging metrics (API latency, sync, reassignment failures) | |
| DO-3 | Backup/restore check for assignment + audit tables | `critical-history` |

### Spike — Push notifications (**D-09**) `spike`
See [Spike — Push notifications (D-09)](#spike-push-notifications-d-09). Scope: new assignments · reassignments · scheduled customer follow-up reminders. ~2 days FE+BE + 1 day testing. Milestone decision after spike — not an M2 exit until recommended in.

| Id | Subtask | Owner | Dep | Tags |
|----|---------|-------|-----|------|
| SP-1 | Backend: device token registration + send path stub for the three event types | Noman (+ Ahmad if staging) | D-09 | `spike` |
| SP-2 | Flutter: permission / token register / receive smoke for the three events | Uzair | SP-1 or parallel contract | `spike` |
| SP-3 | Spike test: happy path + failure modes; M2 fit note (include vs defer) | Usman | SP-1, SP-2 | `spike` |

---

## 6. Suggested 2-week plan

| Window | Focus |
|--------|--------|
| **Week 1 (Nov 30–Dec 4)** | Schema + seed; **online** read APIs; Flutter dashboard + list against API; chase map/Beck; start snapshot API design; **start D-09 push spike** (SP-1/SP-2) if capacity parallel to list path |
| **Week 2 (Dec 7–11)** | Reassignment + audit + history; **assignment snapshot + local cache**; map; suppression if Beck ready; **finish push spike + SP-3 testing**; QA + demo; **milestone call for push (M2 vs later) after spike** |

---

## 7. Milestone deliverables / exit (from plan)

**Deliverables:** Rep dashboard + list + map · minimal manager reassignment · preserved history + audit · campaign/suppression displayed & enforced (or explicitly deferred with flag).

**Exit criteria:**
- Newly assigned rep sees permitted prior address history  
- Unauthorized cross-contractor reassignment rejected  
- Assigned work usable from approved offline snapshot  
- (+ plan may list further criteria on following PDF page)

---

## 8. Summary — dependencies, risks

**Hard dependencies on client:** map choice/keys, Beck schemas (or defer), seed/pilot data, reassignment rules, role UX preference; ownership ack **partially closed** (Jim agrees with Leeanne on DTD roster ownership); push milestone **after D-09 spike**. Org/admin: Jim principles accepted; **Leeanne + Nick** still own detailed provisioning Qs; light admin (**D-10**) required **before production** (not an M2 field-app exit item — M2 seeds).

**Biggest risks:** Map offline expectations (keep M2 scoped — offline Mapbox pack demo is parallel, not exit; see [offline-map-download-demo](offline-map-download-demo.md) · **D-14** / **R-01**); Beck delay (flag fields); building without Postgres (start schema day 1); client confusing assignment-snapshot offline with full offline app; push scope creep if spike expands beyond three event types.

**CodesOrbit critical path:** Postgres → read APIs → Flutter list/dashboard → reassignment → snapshot. Map parallel once keys exist. Push **`spike`** (D-09) is parallel assessment only until recommend include/defer.
