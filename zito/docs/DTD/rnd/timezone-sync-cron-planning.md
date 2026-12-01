# DTD R&D — Timezones → sync / cron intervals

**Status:** Internal planning — updated after Jim capacity reply (**D-12** partial)  
**Date:** 2026-11-30  
**Audience:** Backend / DevOps / PM (CodesOrbit only — not a client ask)  
**Related:** [architecture / data ownership](../architecture-data-ownership.md) · [M2 parallel plan](../sprints/m2/parallel-two-week-plan.md) · [environments](../environments.md) · [client-decisions — capacity](../chats/client-decisions.md)

---

## Executive summary

Sync freshness windows, assignment snapshot cron, and any scheduled backend jobs must pick a **reference timezone** (or UTC) so “daily” / “every N hours” means the same thing for ops and QA.

**Jim (2026-11-30):** field activity may span **all four continental US time zones**, with peak **3 PM–8 PM local**, multi-hour offline, and **concurrent reconnect sync**. That is a **field / product** footprint — it does **not** by itself mean multi-region **deployment**. Until multi-region deploy is confirmed, keep **one deployment region** and **UTC** for server cron; design sync to tolerate staggered local peaks and sync storms.

This note stays **internal planning** — do **not** re-ask the client for a timezone product rule solely for cron.

---

## 1. Working assumption

| Assumption | Implication |
|------------|-------------|
| **Single-region deploy (pilot)** | One staging/prod region until multi-region HA is confirmed |
| **Multi-TZ field work (Jim)** | Reps may be in ET / CT / MT / PT; UI may show local time |
| **UTC for cron / server intervals** | Scheduled jobs and freshness math use UTC; map “business day” per local TZ only in UI/reporting if needed |
| **Peak 3–8 PM local** | Load follows sunset across zones — expect rolling peak, not one UTC spike only |
| **Offline hours → sync storm** | Size APIs and queues for many reps reconnecting near the same time after rural offline |

---

## 2. What this affects

| Area | Stance |
|------|--------|
| Assignment snapshot / incremental sync | Absolute intervals (UTC / server clock); resilient to burst reconnect |
| Backend cron | UTC schedules; avoid ambiguous “midnight” without TZ |
| QA (M2-SYNC-*) | One server clock; optional later fixtures for staggered local peaks |
| Map / geography | Continental US footprint informs Mapbox coverage & rural offline risk (see maps R&D / **R-01**) |

---

## 3. What this does *not* decide

- Not a request for the client to pick a single product timezone.
- Does not change M2 online-first reassignment or snapshot UX ([manager-reps](manager-reps-territory-access.md)).
- Does not unlock multi-region HA or geo-routed sync — those wait explicit deploy confirmation.

---

## 4. Close / revisit criteria

1. Multi-region **deployment** confirmed, **or** single-region remains the locked ops model.  
2. If multi-region deploy is confirmed: revisit cron ownership, sync SLA wording, and QA fixtures.  
3. Mark this R&D **done** or **superseded** when deploy topology is locked in architecture / environments.
