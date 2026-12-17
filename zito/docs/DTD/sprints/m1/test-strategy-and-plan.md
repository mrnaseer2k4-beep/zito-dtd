# M1 — Test strategy and plan (QA)

**Audience:** Muhammad Usman (QA) and Flutter/backend  
**Scope:** Milestone 1 foundation — walkthrough UI, staging auth, regression. Not full offline visit/sale.

## 1. Strategy

| Layer | Approach |
|-------|----------|
| **Walkthrough / UI** | Manual exploratory + checklist on phone (or Flutter web if used); treat static data as intentional |
| **Auth** | Manual + Postman against staging Nest; then Flutter end-to-end with DTD test user |
| **Regression** | Re-run after any auth/env change |
| **Out of scope M1** | Full offline write sync, map provider E2E, Beck live events, Postgres assignment APIs |

**Environments:** Staging Nest + Flutter staging/dev build. Use Leeanne’s DTD test username/password only.

**Roles:** DTD Role on staging; confirm single-role vs multi-role when client decides post-login flow.

## 2. Entry criteria
- [ ] Staging Nest `/health` OK  
- [ ] Test credentials + DTD Role available  
- [ ] Flutter build pointed at staging  
- [ ] Known: pre-login role screen may still exist until client decides new flow  

## 3. Test plan — cases

### A. App shell / walkthrough (static)
| Id | Case | Steps | Expected |
|----|------|-------|----------|
| M1-UI-01 | Launch shell | Open app | Homes / Map / Follow-ups / More reachable |
| M1-UI-02 | Visit outcome | Complete a visit path with demo data | Flow completes; no crash |
| M1-UI-03 | New sale stepper | Walk sale steps | Completes with sample data |
| M1-UI-04 | Missing-home / serviceability | Open missing-home / customer-request sheets | UI usable; options visible |
| M1-UI-05 | Sync stub | Open synced-items / sync UI | Stub visible; does not claim full offline |
| M1-UI-06 | Outdoor readability | Check primary buttons | Labels readable (contrast/size) — log defects |
| M1-UI-07 | Dispositions | Open disposition list | Note gap vs client reference (Vacant, Business, etc.) |

### B. Auth (API)
| Id | Case | Steps | Expected |
|----|------|-------|----------|
| M1-API-01 | Health | GET health | 200 / healthy |
| M1-API-02 | Login success | POST login with test user | Token / session challenge per CSR pattern |
| M1-API-03 | Login fail | Wrong password | Clear error; no token |
| M1-API-04 | Select context | After login, select DTD role/context | Context accepted |
| M1-API-05 | Me | GET me with token | User + capabilities/role info |
| M1-API-06 | Refresh | Refresh token | New access token |
| M1-API-07 | Logout | Logout | Token invalidated / me fails |

### C. Auth (Flutter E2E)
| Id | Case | Steps | Expected |
|----|------|-------|----------|
| M1-APP-01 | Login happy path | Login with test user | Reaches app shell (or role screen if multi) |
| M1-APP-02 | Session expired | Force expired token if possible | Global session-expired handling |
| M1-APP-03 | Wrong creds | Bad password | User-visible error |
| M1-APP-04 | Role flow | Document current pre-login vs post-login behavior | Matches agreed UX once client decides |

### D. Boundaries (when data APIs exist — mark blocked until Postgres)
| Id | Case | Expected |
|----|------|----------|
| M1-SEC-01 | Rep A cannot see contractor B | **Blocked** until assignment APIs |
| M1-SEC-02 | Non-DTD ZiP user denied or no DTD role | No access to DTD field flows |

## 4. Defect severity
Use [rules](../../rules.md): Critical / High / Medium / Low. Auth break = Critical/High.

## 5. Exit for M1 QA sign-off
- [ ] A/C cases executed; defects logged  
- [ ] Staging auth login works for approved test role  
- [ ] Walkthrough defects from client (contrast, dispositions) triaged  
- [ ] Explicit note: offline = stub; full offline not tested in M1  
- [ ] Boundary cases marked Pass / Fail / Blocked  

## 6. Artifacts
Postman collection (backend) · staging URL · test user (private) · bug list · this plan checked off
