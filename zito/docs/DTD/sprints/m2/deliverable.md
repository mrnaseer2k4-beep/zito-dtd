# M2 deliverable

**Sprint:** 2026-11-30 → 2026-12-11  
**Milestone:** Territories, assignments, maps, and reassignment  
**Source:** [Sprint plan](sprint-2026-11-30-m2-territories.md). Checked against the user journey and the snapshot plan on 2026-12-03.

M2 is the two-week sprint. The ask is territories, assignments, maps, and reassignment: a rep can see their work on a list and a map, a manager can reassign that work online without losing history, and the rep can still browse the assignment when the signal is weak.

That last part is a **read-only assignment snapshot**. It is the only offline piece M2 has to finish. The user journey and snapshot plan split the phone into three pieces. Only the first one is the M2 exit.

## What M2 has to ship

### Rep, online and from cache

- Dashboard for this rep and contractor: assignment totals, visits, follow-ups, sync queue, and current territory.
- Searchable, filterable list of every territory they hold and the homes in those territories: name and polygon, plus address, pin, status, and assignment.
- Map markers for that same set, a map/list switch that keeps the selection, and **Open in Maps** (Google or Apple). Turn-by-turn stays in those apps.
- One snapshot per rep, with a version and a last-sync time. The phone reads the cache first when offline. Pull-to-refresh updates it when online.
- Do-not-contact and suppressed homes are blocked. Campaign, priority, and eligibility show only if Beck’s data is there. If that feed is late, the feature stays off.

### Manager, online only

- Reassign a territory or address group inside the same contractor.
- Effective date and reason are required. The change is stored as an audit event: who, what, and when.
- The new rep can see permitted prior visit history for those addresses.
- A cross-contractor move is rejected.

### Backend behind that

- Staging schema and a pilot seed: contractors, reps, territories, assignments, addresses, visits, audit, sync.
- Scoped read APIs, a reassignment API, visit-history read, and immutable assignment audit.
- Snapshot plus incremental sync (`GET /v1/assignment-snapshot/status` with `If-None-Match`). One current snapshot head per rep. No stored history of snapshot bodies.
- Beck columns and a suppression guard, behind a flag. Contract tests for these APIs.

## What the journey describes, and a later sprint finishes

| Planned on the journey page | When it is due |
|---|---|
| Assignment snapshot (territories, homes, last disposition, packages) | **M2** |
| Mapbox street pack download | Demo only. Not an M2 exit. Polygon draw is still missing from that demo. |
| Phone outbox for new dispositions and sale drafts | **M3**, with visits, outcomes, follow-ups, and the offline write queue |
| Sale, packages, and pricing | **M4 or after** |
| Creating, drawing, updating, or deactivating territories, and creating homes | After M2. Manager edits stay online. |
| Push for new assignments, reassignments, and follow-up reminders | Spike only (D-09), until the spike says to include it |

The user journey is the full product path. M2’s exit is the rep work queue, online manager reassignment with history, and a thin read-only snapshot of the territories and homes that rep already holds.
