# M2 — Test strategy and plan (QA)

**Audience:** Muhammad Usman (QA)  
**Scope:** Dashboard, address list, map, assignment snapshot/cache, manager reassignment, history/audit, campaign/suppression if Beck ready.  
**Related sprint:** [sprint-2026-11-30-m2-territories.md](sprint-2026-11-30-m2-territories.md)  
**DoD:** [definition-of-done.md](../../definition-of-done.md)  
**Tag:** Reassignment / assignment-write / audit cases → **`critical-history`** ([rules](../../rules.md)). Push assessment → **`spike`** (D-09).  
**Org note:** Jim principles 2026-12-01 — assignment/sales history on reassignment; M2 uses **seed** (admin before production is **D-10**, not M2 exit).

## 1. Strategy

| Focus | Approach |
|-------|----------|
| Mobile-first | Primary checks on phone-sized viewport |
| Online first (week 1) | Validate APIs + UI against staging with seed data |
| Cache / snapshot (week 2) | Airplane mode / network off: assignment browse from cache; freshness visible |
| Security | Rep A must not see contractor B; cross-contractor reassignment rejected |
| Beck | If schemas missing, mark campaign cases Blocked / N/A with flag off |

**Out of scope M2 exit:** Full offline visit/sale write queue; advanced dashboards. Full production push is out of M2 exit until the **D-09 `spike`** recommends include — then only the three event types (assignments / reassignments / follow-up reminders).

**Parallel demo (not M2 exit):** Offline Mapbox territory pack + homes local DB — [offline-map-download-demo.md](offline-map-download-demo.md). Run thin cases in section I when FL-4b is exercised; do not block M2 exit if demo slips.

## 2. Entry criteria
- [ ] Staging backend healthy; Flutter on staging  
- [ ] DTD Postgres + seed (contractor, 2+ reps, territories, addresses, sample visits)  
- [ ] Test users: rep, contractor manager (and Zito manager if available)  
- [ ] Map key available or map cases marked Blocked with list-only path verified  

## 3. Test cases

### A. Dashboard (US-M2-01)
| Id | Case | Expected |
|----|------|----------|
| M2-UI-01 | Rep dashboard loads | Totals for assignments/visits/follow-ups/sync/territory; own data only |
| M2-UI-02 | Empty contractor | Empty state, no crash |
| M2-UI-03 | Offline after snapshot | Dashboard from cache + last-sync |

### B. Address list (US-M2-02)
| Id | Case | Expected |
|----|------|----------|
| M2-UI-10 | Search / filters | Results correct |
| M2-UI-11 | Status / detail | Visible per row |
| M2-UI-12 | Suppressed address | Cannot start visit / clearly blocked |
| M2-UI-13 | Scope | No other contractor addresses |

### C. Map (US-M2-03)
| Id | Case | Expected |
|----|------|----------|
| M2-UI-20 | Markers vs list | Same set |
| M2-UI-21 | Map ↔ list switch | Context kept |
| M2-UI-22 | Navigate | External Google/Apple (or geo) maps opens — user leaves app; **not** in-app Mapbox TBT (**A-06**) |
| M2-UI-23 | No map key | List works; map unavailable message |

### D. Snapshot / cache (US-M2-04)
| Id | Case | Expected |
|----|------|----------|
| M2-SYNC-01 | Pull snapshot online | Stored locally |
| M2-SYNC-02 | Offline browse | List/dashboard from cache |
| M2-SYNC-03 | Freshness | Last-sync shown; pull-to-refresh when online |
| M2-SYNC-04 | Messaging | Does not claim full offline visit/sale |

### E. Reassignment (US-M2-05) `critical-history`
| Id | Case | Expected | Tags |
|----|------|----------|------|
| M2-MGR-01 | Reassign territory/group | Success with effective date + reason | `critical-history` |
| M2-MGR-02 | Cross-contractor | Rejected | `critical-history` |
| M2-MGR-03 | Unauthorized user | Rejected | `critical-history` |
| M2-MGR-04 | New rep history | Permitted prior visits visible | `critical-history` |
| M2-MGR-05 | Audit | Immutable assignment audit present (who / what / when) | `critical-history` |
| M2-MGR-06 | Offline reassign | Fails clearly (online-only; **D-13**) | `critical-history` |
| M2-MGR-07 | Concurrent manager change | Prefer warning when another manager already changed assignment (if easy) | `critical-history` |
| M2-MGR-08 | Reconnect after offline territory change | Notify rep; preserve offline visit/sales | `critical-history` |

### F. Beck / suppression (US-M2-06)
| Id | Case | Expected |
|----|------|----------|
| M2-BECK-01 | Fields present | Campaign/priority/eligibility/suppression shown |
| M2-BECK-02 | Suppressed | Not actionable |
| M2-BECK-03 | Beck deferred | Flag off; no crash; N/A logged |

### G. Regression
| Id | Case | Expected |
|----|------|----------|
| M2-REG-01 | Login / me / logout | Still works (M1) |
| M2-REG-02 | Role / context | Matches agreed post-login flow |

### H. Spike — Push notifications (D-09) `spike`
**Not M2 exit** until spike recommends include. ~1 day after SP-1/SP-2. See [sprint spike](sprint-2026-11-30-m2-territories.md#spike-push-notifications-d-09).

| Id | Case | Expected | Tags |
|----|------|----------|------|
| M2-SPIKE-01 | New assignment notify | Thin path fires or residual risk documented | `spike` |
| M2-SPIKE-02 | Reassignment notify | Thin path fires or residual risk documented | `spike` |
| M2-SPIKE-03 | Scheduled follow-up reminder | Thin path fires or residual risk documented | `spike` |
| M2-SPIKE-04 | Fit note | Written recommend: include in M2 vs defer | `spike` |

### I. Demo — Offline map download (not M2 exit)
See [offline-map-download-demo.md](offline-map-download-demo.md). Depends on **D-02** (Mapbox) + **D-14** (homes API).

| Id | Case | Expected |
|----|------|----------|
| M2-DEMO-MAP-01 | Assigned territory, map not local | Home top card with exact offline-visit copy + territory name |
| M2-DEMO-MAP-02 | Download | Map pack starts in background; UI stays usable |
| M2-DEMO-MAP-03 | Pack success | Device notification + in-app “[territory_name] map downloaded successfully” from any screen |
| M2-DEMO-MAP-04 | Homes pull | Territory homes land in local DB when missing; no duplicate on re-run |
| M2-DEMO-MAP-05 | Pack already local | Card not shown |
| M2-DEMO-MAP-06 | Messaging | Does not claim full offline visit/sale |

## 4. Exit criteria (QA)
- [ ] Cases executed; defects logged by severity ([rules](../../rules.md))  
- [ ] Exit: new rep sees history; cross-contractor blocked; snapshot usable offline  
- [ ] `critical-history` cases (M2-MGR-*) show durable who/what/when audit evidence  
- [ ] Demo note: live vs cached vs mocked  
- [ ] D-09 `spike`: SP-3 / M2-SPIKE-* done; milestone recommend recorded (include vs defer) — push not required for M2 exit unless recommended in  

## 5. Artifacts
Seed notes · staging URL · role accounts · bug list · this checklist
