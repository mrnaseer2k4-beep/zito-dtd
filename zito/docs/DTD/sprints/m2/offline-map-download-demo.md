# Faisal → Uzair — Offline Map Download Demo (Mapbox)

**Status:** Demo scope locked for Flutter (Uzair); not an M2 exit criterion  
**Date:** 2026-12-01  
**From:** Faisal (PM) → **Uzair** (Flutter)  
**Audience:** Flutter + backend + QA (internal demo)  
**Related:** [Mapbox R&D](../../rnd/maps-google-vs-mapbox.md) · [M2 sprint](sprint-2026-11-30-m2-territories.md) · [Parallel plan](parallel-two-week-plan.md) · [Test strategy](test-strategy-and-plan.md) · [Architecture](../../architecture-data-ownership.md) · [RAID R-01 / D-02 / D-14](../../raid/raid-log.md)

---

## 1. Purpose

Demonstrate **territory offline readiness** on the home screen: when a rep has an assigned territory whose Mapbox basemap is **not** available locally, prompt download; on Download, pull the **map pack** in the background and (if needed) pull **homes for that territory** into the local DB. Success surfaces via system notification + in-app toast on any screen.

This is a **CodesOrbit demo / thin path** aligned with the Mapbox offline direction (layer B in the maps R&D). It does **not** replace M2 exit criteria (online map markers + assignment snapshot). Do not imply full offline visit/sale.

**Not in this demo:** In-app Mapbox **turn-by-turn**. Navigation stays a hand-off to **Google Maps / Apple Maps** (user leaves the app). Offline packs here are **basemap + homes** only — see [maps R&D section 4a](../../rnd/maps-google-vs-mapbox.md) · RAID **A-06** / **R-07**.

---

## 2. Exact home-screen behavior

**When:** Home screen. Territory is assigned to the logged-in rep **and** that territory’s map is **not** available offline.

**Show** a top UI card with copy (use live `territory_name`):

> Territory **[territory_name]** assigned to you is not available locally for offline visit. Download the Map to use it without internet.

**Primary action:** **Download**

**Do not show** the card when:
- No territory is assigned to the rep, or
- The territory map pack is already present locally (and still valid — expiry/refresh rules TBD; see open questions).

---

## 3. On Download (exact)

Two parallel tracks start from the same tap:

### 3.1 Offline map pack (Mapbox)

1. Start the **offline map download in the background** (Mapbox TileStore / style pack / offline region for that territory).
2. When the pack finishes:
   - Fire a **device notification** that the download completed.
   - Show an **in-app notification on any screen**: **[territory_name]** map downloaded successfully.

### 3.2 Homes for the territory (local DB)

Call a **backend API** to download **homes for that territory** into the local DB **if they are not already present**.

- Skip the homes fetch when the territory’s homes are already cached locally (idempotent).
- Homes here means the territory’s address/home records needed for offline visit browse (same operational data family as the assignment snapshot — confirm contract in open questions).

---

## 4. Scope boundaries

| In demo | Out of demo / still M2-normal |
|---------|-------------------------------|
| Home card when assigned map missing offline | Full offline visit/sale write queue |
| Background Mapbox territory pack + success notify | Claiming M2 exit includes offline basemap tiles |
| Homes pull into local DB if missing | Advanced pack management UI (multi-territory, Wi‑Fi-only settings, storage scrubber) |
| In-app success toast on any screen | Production polish for pack expiry / quota UX |

**RAID:** Keep **R-01** honest — M2 critical path stays online map + assignment snapshot; this demo is a **tagged parallel** path under Mapbox (**D-02**) and homes API (**D-14**).

---

## 5. Implementation notes (Flutter)

| Concern | Guidance |
|---------|----------|
| Detect “map not available locally” | Query Mapbox offline region / TileStore for the territory’s pack id (or equivalent); treat missing/incomplete as not available |
| Background download | Use Mapbox offline APIs; do not block home UI on pack progress beyond a clear downloading state if shown |
| Notifications | Device notification on pack complete; in-app banner/snackbar on **any** route with the exact success wording |
| Homes API | Backend endpoint scoped to rep + territory; write into local store only when absent; reuse assignment/homes schema where possible |
| Auth / scope | Same contractor/rep scoping as other M2 reads; never download another contractor’s turf |
| Copy | Client-facing: **backend** (not Nest) |

---

## 6. Demo acceptance (thin)

- [ ] Assigned territory with no local map → home shows the exact card + territory name
- [ ] Download starts map pack in background; home remains usable
- [ ] On pack success: device notification + in-app “[territory_name] map downloaded successfully” from any screen
- [ ] Homes for that territory land in local DB when missing; second Download (or re-entry) does not duplicate
- [ ] Territory with pack already local → card not shown
- [ ] Messaging does **not** claim full offline visit/sale

---

## 7. Tile pack size (guidance)

Mapbox does **not** publish a fixed MB cap per region. Size is driven by **geometry + zoom bands + style density**. Hard platform constraints and a DTD target budget:

| Constraint | What it means for DTD |
|------------|------------------------|
| **~750 unique tile packs / account** (SDK default; Mapbox can raise) | Cap is on **tile packs**, not “territories.” One territory region can consume several packs (zoom bands). Exceed → `loadTileRegion` fails until packs/regions are deleted. |
| **Zoom bands (not arbitrary zooms)** | Packs come in bands: **0–5**, **6–10**, **11–14**, **15–16**. Asking for e.g. 8–15 still pulls **6–16**. Prefer a range that fits the fewest bands. |
| **TileStore diskQuota** | Default = unlimited. Set an app quota (e.g. **500 MB–1 GB**). Eviction starts at ~50% of quota; at full quota new packs fail until regions are removed. |
| **Style pack** | Usually a few MB, once per style — not the main cost. |
| **Estimate before download** | Flutter `TileStore.estimateTileRegion` → show expected size; after download use completed resource size. |

**Ideal size for one DTD territory pack (streets / outdoors style, not satellite):**

| Target | Size | When |
|--------|------|------|
| **Ideal** | **~25–80 MB** | Typical contractor turf / neighborhood polygon, zoom **11–16** (street + building detail for door finding) |
| **Acceptable** | **~80–150 MB** | Larger turf or denser suburban; warn on cellular; prefer Wi‑Fi |
| **Too large — redesign** | **>~150–200 MB** | Shrink geometry (precise polygon, not fat bbox), drop satellite, or split / lower max zoom |

**Why this band:** Mapbox city-radius (~15 km) examples land around **~75–145 MB** for maps styles. A DTD **territory** should be smaller than a city radius, so **under ~80 MB** is the healthy default. Rural fiber turf is often lighter than dense urban; still estimate per pilot seed.

**Demo defaults (Uzair):**
1. Geometry = **territory polygon** (or tight bbox around seed turf) — never a county-sized box for the demo.
2. Zoom = **11–16** (or **12–16** if estimate is bloated).
3. Style = vector streets (no satellite for demo).
4. Call **estimate** → if **>100 MB**, show size and prefer Wi‑Fi / confirm; if **>200 MB**, refuse and log (bounds too wide).
5. App `diskQuota` ≈ **1 GB** for demo (room for 1–3 territories + style pack).

Failure UX: if pack limit (750), quota, or network fails — clear error on home card / download state; do not claim map is offline-ready.

---

## 8. Retention when territory changes (recommendation)

**Suggestion: keep the old territory map pack.** Do **not** delete it just because the rep was reassigned. Managers reassign and often bounce coverage; re-downloading 25–80 MB (or more) on cellular is worse than keeping a few packs on disk.

| Policy | Rule |
|--------|------|
| **On reassignment / new region assigned** | Keep prior Mapbox tile region(s). Download the **new** assigned territory if missing (home card). |
| **Home card** | Only for territories **currently assigned** and not local. Old packs stay silent in TileStore. |
| **If reassigned back** | Pack already local → **no card**, no re-download. |
| **Eviction** | Only under **disk pressure** (approaching `diskQuota`) or an explicit “Clear offline maps” / manage-storage action. Evict **least-recently-used / oldest non-current** packs first — never drop the **currently assigned** pack(s) to free space for a new download. |
| **Cap (soft)** | Aim to retain **current + last N** (demo: **N = 2**, so ~3 packs ≈ 75–240 MB under ideal sizes). Above that, LRU-evict before a new download if quota is tight. |
| **Homes / assignment data** | Separate from map tiles. Follow assignment-snapshot / **D-13** rules (reconnect notify; preserve offline visit/sales). Stale **homes for an unassigned territory** may be pruned or left until snapshot refresh — do not treat map-pack keep as permission to keep working unassigned doors. |
| **Security** | Only packs the device downloaded for this rep/contractor context. Never retain another contractor’s turf. Logout / deactivate may clear offline packs (product confirm later). |

**Why not delete immediately:** Reassignment is common; pack cost is dominated by download time + cellular, not by keeping 1–2 idle regions under a **1 GB** quota. Mapbox TileStore already prefers evicting packs that are not part of an active region when quota bites — align app policy with that.

**Demo (Uzair):** keep old region; download new if needed; no pack-manager UI required beyond optional clear-all for QA.

---

## 9. Open questions

1. **Mapbox region bounds source** — Who supplies the geography for the pack (backend territory polygon/bbox, hardcoded demo bbox, or Mapbox Studio region)? Required before pack size is predictable.
2. **Homes API contract** — Endpoint shape, pagination, fields, and whether this is the same as M2 assignment snapshot / address list or a separate territory-homes pull.
3. **Card dismiss after download** — Auto-hide when pack is local; manual dismiss; or keep until next home refresh? (Recommended default: hide once pack is present locally.)
4. **Confirm size guardrails** — Lock ideal **≤80 MB**, warn **>100 MB**, block **>200 MB** for demo — or adjust after first seed-turf estimate?
5. **Confirm retention N** — Soft keep **current + last 2** OK, or keep all until quota only?

Also confirm with product: success notification is **map pack only**, or also when homes finish (if homes lag the pack).

---

## 10. Version

| Version | Date | Change |
|---------|------|--------|
| 0.1 | 2026-12-01 | Faisal → Uzair demo scope: home offline-map card, background Mapbox download + notify, homes API → local DB |
| 0.2 | 2026-12-01 | Tile pack size guidance: Mapbox 750-pack / zoom-band / diskQuota; ideal **~25–80 MB** per territory |
| 0.3 | 2026-12-01 | Retention: **keep** old territory packs on reassignment; LRU/quota eviction; soft cap current + last 2 |
| 0.4 | 2026-12-01 | Clarify: offline packs = basemap + homes only; Mapbox in-app TBT out of scope (external Google/Apple) |
