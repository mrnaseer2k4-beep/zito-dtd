# DTD R&D — Critical-history audit delivery (broker / bus choice)

**Status:** RND open — Jim year-1 volumes landed (**D-12** partial); still wait audit **retention** / history **access patterns** before locking bus  
**Date:** 2026-11-30  
**Audience:** Backend / DevOps / PM (architecture hold; not a client pricing ask)  
**Related:** [rules — `critical-history`](../rules.md) · [client-decisions — capacity D-12](../chats/client-decisions.md) · [RAID D-12](../raid/raid-log.md) · [architecture / data ownership](../architecture-data-ownership.md)

---

## Executive summary

Ops tagged **`critical-history`** (reassignment, roster/admin changes, deactivate, territory assignment) need **durable** who / what / when audit delivery — not only a UI success path.

**Jim capacity (2026-11-30):** ~50 active reps; peak concurrent **10–15 (≤20)**; **3–5** managers; **30–40** visits and **2–5** sales per rep/day; multi-hour offline then **concurrent reconnect sync**; design for **significant growth**. Modest year-1 write QPS for audit fan-out, but **sync storms** and growth matter more than steady-state.

**Do not lock** Kafka vs lightweight queue yet — **retention** and audit **access patterns** still open (Leeanne may also supplement volumes).

Commercial / pricing amounts are intentionally omitted.

---

## 1. Decision ask (remaining)

| Need | Status |
|------|--------|
| Peak / typical field + sync shape | **Received (Jim)** — see client-decisions capacity table |
| Read / query access patterns for audit history | **Still open** — affects replay / search vs append-only |
| Retention (how long immutable history must stay queryable) | **Still open** — affects stream retention vs Postgres-as-SoR + thin bus |

Until retention / access patterns land (or CodesOrbit documents a provisional pick), treat **production event-bus** selection as **architecture hold**. M2 local audit rows remain unblocked.

---

## 2. Non-negotiable for `critical-history`

From [rules](../rules.md): acceptance is incomplete without **durable** audit/history evidence.

| Requirement | Implication |
|-------------|-------------|
| Who / what / when (plus reason / effective date when product requires it) | Persist authoritative record; bus alone is not enough |
| Immutable operational history | Prefer at-least-once + durable log / outbox over best-effort notify |
| QA / DoD evidence | Reconstructible after process restart |

**Pure fire-and-forget brokers are not ideal** for this path: dropped or unacked messages break audit completeness. Prefer durable streams, outbox + consumer ack, or transactional write of the audit row as system of record with a reliable notify side-channel.

---

## 3. Options (open)

| # | Option | Fit | Notes |
|---|--------|-----|--------|
| **1** | **NATS JetStream** | Best **lightweight** durable stream for audit fan-out | Small ops footprint; JetStream retention/ack suits audit consumers without full Kafka stack |
| **2** | **Redpanda** | **Future-proof** Kafka-API compatible bus | Strong if later workloads need Kafka ecosystem tooling; heavier than JetStream for audit-only today |
| **3** | **Postgres outbox + Redis Streams / LISTEN-NOTIFY** | **Strong year-1 fit** on Jim’s modest concurrent QPS | Audit row (+ outbox) in Postgres is SoR; Redis Streams or `LISTEN`/`NOTIFY` for wake-up. Prefer if retention stays in DB; must still handle reconnect sync bursts |

No production option is locked until **retention / access patterns** land (or a provisional CodesOrbit pick is recorded). Year-1 volumes lean lightweight (**3** or **1**); Jim’s growth note argues against a dead-end that cannot scale later.


---

## 4. What this does *not* decide

- M2 can still ship **immutable audit rows** in DTD Postgres for reassignment / history stories tagged `critical-history` — that local write path is not blocked by this R&D.
- This note only holds the **production delivery / bus** choice (how events leave the write path to consumers, search, or cross-service fans).
- Map provider, OTel sink, and notification channels remain separate RAID items.

---

## 5. Close criteria

1. ~~Client returns year-1 volumes / sync shape~~ — **done (Jim 2026-11-30)**; Leeanne may still supplement.  
2. Guidance (or CodesOrbit provisional) on audit **access patterns** and **retention**.  
3. CodesOrbit picks option **1 / 2 / 3** (or a documented hybrid) and records it in [client-decisions](../chats/client-decisions.md).  
4. Update RAID **D-12** and [architecture-data-ownership](../architecture-data-ownership.md) “Still open” → decided.  
5. Mark this R&D **done** with the locked choice (still no pricing amounts in Project docs).
