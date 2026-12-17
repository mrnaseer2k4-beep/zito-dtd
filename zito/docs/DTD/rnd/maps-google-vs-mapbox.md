# DTD R&D — Google Maps vs Mapbox (Flutter, offline-first)

**Status:** RND done — CodesOrbit recommends **Mapbox** for DTD; awaiting client confirm (James / Leeanne)  
**Date:** 2026-11-27 (recommendation locked; assessment dated 2026-11-26; updated 2026-12-01 — cost reply + navigation scope)  
**Audience:** Client share (product + ops) + Flutter / DevOps implementation  
**Related:** **Client deliverable (clean):** [maps-mapbox-client-brief](maps-mapbox-client-brief.md) · [architecture / data ownership](../architecture-data-ownership.md) · [client-decisions](../chats/client-decisions.md) · [M2 sprint](../sprints/m2/sprint-2026-11-30-m2-territories.md) · [Offline map download demo](../sprints/m2/offline-map-download-demo.md) · [RAID D-02 / D-14 / A-06 / R-01 / R-07](../raid/raid-log.md) · [environments](../environments.md)

---

## Executive summary (client share)

DTD’s field app is Flutter, mobile-first, and designed for **intermittent cellular**. Mapping has two different jobs:

1. **M2 (near-term):** Show assigned addresses as markers, switch map ↔ list, and hand off turn-by-turn to the phone’s external maps app. If the map API key is missing, **list still works** and the map shows a clear unavailable state. Assignment data can be browsed offline from an **approved snapshot**; that is **not** the same as offline map tiles.
2. **Later milestones:** Fuller offline work (visit/sale write queue) plus, if product requires it, **downloadable map tiles / offline packs** so the basemap still draws without network.

| Dimension | Google Maps Platform | Mapbox |
|-----------|----------------------|--------|
| M2 markers + list ↔ map | Strong — mature Flutter plugin | Strong — official Flutter Maps SDK |
| “Open in Maps” navigation | Strong — deep-link to Google / Apple Maps | Same pattern (external app; Mapbox is not required for turn-by-turn) |
| Offline **assignment** snapshot | Independent of map vendor (DTD local store + backend snapshot) | Same |
| Offline **basemap tiles** | Not a supported product path for custom offline packs; ToS restricts bulk tile caching | First-class offline regions / TileStore / style packs in Flutter |
| Rural basemap completeness | Generally strong in US markets; field check still needed for pilot turf | Generally strong; vector styles tunable; field check still needed |
| Credentials / ops | GCP project + Maps API keys; often paired with Firebase for other mobile services | Mapbox access tokens (public vs secret); no Firebase requirement for maps |
| Fit for James’s offline concern | Fine for **online** map UI in M2; weak for **true offline basemap** later | Better aligned if DTD will auto-download territory basemaps for no-cell work |

**CodesOrbit recommendation (locked for client confirm):** **Mapbox** for DTD — mobile-first Flutter field app with a clear path to **offline territory basemap packs** (TileStore / style packs) when product needs basemap without cellular. For M2 alone, either vendor can ship markers + list switch + external navigation; Mapbox is the better fit for the offline/mobile-first product direction James raised. **Status:** RND done; awaiting James / Leeanne confirm, then Zito Mapbox account + tokens (staging interim keys OK so US-M2-03 is not blocked).

**Navigation (design locked):** Turn-by-turn is **not** in-app Mapbox Navigation. DTD **hands off** to native maps apps (**Google Maps / Apple Maps**), which take the user **outside the app**. Offline Mapbox packs = **basemap** only (see section 4a / 7a).

**Commercial indication:** James asked 2026-11-30 for ongoing Mapbox cost — public MAU indication and reply logged in [client-decisions](../chats/client-decisions.md) and section 7a below.

---

## 1. Purpose and decision ask

James asked CodesOrbit to compare Google Maps vs Mapbox for DTD before settling on Google / Firebase access: rep UX, rural accuracy/completeness, offline (auto-download territories / work without cellular), development effort, and ongoing commercial shape (without fee amounts).

This note supports RAID **D-02** (map provider + credentials) and bounds risk **R-01** (offline/map expectations creeping into M2).

**Out of scope for this R&D:** Full visit/sale offline write queue design (later milestone); ZiP geocoding as system of record; advanced territory polygon editing.

---

## 2. What “offline-first” means for DTD maps

Keep three layers separate so demos and acceptance stay honest:

| Layer | M2 | Later | Network needed? |
|-------|----|-------|-----------------|
| **A. Assignment / address data** | Approved snapshot + local cache; last-sync UI | Incremental sync; visit/sale queue | Snapshot download when online; browse offline |
| **B. Map basemap (tiles / style)** | Online SDK cache incidental to browsing | Optional offline packs per territory; **CodesOrbit demo** (Faisal → Uzair): home card when pack missing → background Mapbox download + notify ([demo note](../sprints/m2/offline-map-download-demo.md)) — **not** M2 exit | Packs: download when online; render offline if vendor supports |
| **C. Turn-by-turn navigation** | **Design locked:** launch **Google Maps / Apple Maps** (or geo URI) — user leaves DTD. **Not** Mapbox Navigation SDK | Same; in-app Mapbox TBT remains **out of scope** (see section 4a) | External apps need their own connectivity / their own offline packs |

**Product rule (existing DoD):** Never imply full offline if only snapshot/cache reads are implemented. M2 exit = assignment snapshot usable offline, **not** full offline visit/sale, and **not** a promise of offline map tiles unless explicitly chosen and built.

---

## 3. M2 requirements (maps)

From US-M2-03 and M2 test plan:

| Need | Notes |
|------|--------|
| Markers consistent with list | Same assignment set; QA: map/list consistency |
| Map ↔ list switch keeps selection | Shared selection context |
| Navigate | Open **external** maps with coordinates/address |
| Missing API key | List works; map shows clear unavailable state |
| Not required in M2 | Full offline tile packs (thin vendor check only if decision needs it) |

**Implementation implication:** M2 can ship with an online map SDK + deep links, while assignment offline is a separate Flutter local store fed by the backend snapshot API.

---

## 4. Later milestones (maps + offline)

| Capability | Timing | Map vendor impact |
|------------|--------|-------------------|
| Visit / sale offline write queue + sync | After M2 (foundation + sync contracts) | Independent of Google vs Mapbox |
| Downloadable / cached **basemap** for assigned territories | R&D now; thin **demo** path in M2 window ([offline-map-download-demo](../sprints/m2/offline-map-download-demo.md)); product confirm still required for exit/production | **Mapbox** has supported Flutter offline APIs; **Google** restricts bulk tile store/cache |
| In-app Mapbox turn-by-turn | **Out of scope** (design) | Separate product + **Navigation SDK** + routing tiles if ever reconsidered — **not feasible** for current plan (section 4a) |

James’s ask about **auto-download territories / work without cellular** spans layers A and B. CodesOrbit should confirm whether “work without cellular” means **list + visit forms** only, or **basemap still visible** on the Map tab.

---

## 4a. Turn-by-turn navigation — design decision (locked)

**According to design / M2 delivery interpretation of clarifications M2-F03 (“launch-to-navigation”):**

| Topic | Decision |
|-------|----------|
| In-app Mapbox turn-by-turn | **Out of scope** |
| How navigation works | Deep-link / intent to **native map provider apps** — **Google Maps** or **Apple Maps** — which take the user **outside** the DTD app |
| Embedded Mapbox role | Markers, basemap, optional offline **basemap** packs only |
| Client HLR wording | “Navigation where practical” — does **not** require an in-app Navigation SDK |

**Could Mapbox offline turn-by-turn be built?** Yes, technically: Mapbox **Navigation SDK** can download **routing tiles** into the same TileStore family as map tiles, then generate routes / reroute offline. That is **not** the same as downloading a Maps SDK basemap pack.

**Why we are not doing it now (not feasible for current scope):**

1. **Extra product surface** — Navigation SDK integration, voice/maneuver UI, off-route handling, Flutter/native wiring.  
2. **Extra tiles / larger packs** — routing tiles on top of basemap packs; disk, download time, and Wi‑Fi/cellular UX grow quickly.  
3. **Separate commercial metering** — Navigation is a different Mapbox SKU from Maps SDKs for Mobile MAU; would change the cost indication given to James.  
4. **Reps already trust phone maps** — external hand-off matches M2 acceptance (US-M2-03) and keeps CodesOrbit focused on territory work, not competing with Google/Apple navigation.

**RAID:** Assumption **A-06** (external nav locked) · Risk **R-07** (don’t conflate offline basemap with offline TBT).

---

## 5. Flutter plugins and platform fit

### Google Maps

- Primary plugin: **`google_maps_flutter`** (Google-maintained).
- Needs Maps SDK enabled in a **Google Cloud** project; Android + iOS API keys with app restrictions (package name / SHA-1, bundle ID).
- Firebase is **not required** for Maps alone, but Zito was asked for Firebase + GCP Admin if Google is chosen (useful for other mobile services and console hygiene).
- Markers, camera, clustering patterns are well documented for Flutter field apps.
- Offline: SDK may retain a short-lived display cache while online browsing; **productized offline region download for custom territory packs is not the Google Maps mobile path**. Bulk pre-fetch / store of tiles is restricted by Maps Platform terms (see section 7).

### Mapbox

- Primary plugin: **`mapbox_maps_flutter`** (official Mapbox Maps SDK for Flutter).
- Older community `mapbox_gl` should be treated as legacy; prefer the official package for new work.
- Access token model (public token in app with URL/bundle restrictions; secret tokens stay server-side / CI only).
- Offline: **`OfflineManager`** (style packs) + **`TileStore`** / tile regions — documented Flutter examples for downloading regions for offline render (mobile; not web).
- Default account limit: **~750 unique tile packs** across regions (raise with Mapbox). Zoom comes in bands (**0–5 / 6–10 / 11–14 / 15–16**). No fixed MB-per-region cap — size follows geometry + zoom + style; set `TileStore` **diskQuota**. DTD target: **~25–80 MB** per territory (warn >100 MB; redesign >150–200 MB). See [offline-map-download-demo](../sprints/m2/offline-map-download-demo.md) section 7.

### Shared M2 pattern (either vendor)

1. Config flag / missing key → hide or stub map surface; keep list.
2. Markers from local assignment store (same source as list).
3. “Navigate” → `url_launcher` / platform intents to Google Maps, Apple Maps, or geo: URI — **does not require** the embedded SDK vendor to match the external app.

---

## 6. Offline behavior: what works vs needs network

| Scenario | Google Maps embedded | Mapbox embedded | Assignment snapshot (DTD) |
|----------|----------------------|-----------------|---------------------------|
| Online: pan/zoom basemap + markers | Works | Works | N/A (data layer) |
| Offline: markers from last sync on blank/unavailable basemap | Markers can still be plotted if app draws them; **basemap often unavailable** once tile cache cold | Markers + **downloaded tile region** can still show basemap | List/dashboard from cache with last-sync |
| Offline: first open of a never-visited area | Needs network for tiles | Needs prior pack download | Snapshot still lists addresses |
| “Navigate” button | Hands off to external app | Same | Same |
| Missing key / revoked token | Map unavailable UI; list OK | Same | Unaffected |

**Evidence lean:** For true offline basemap of a rep’s turf after a Wi‑Fi/cellular download, Mapbox matches the product story James described. Google remains viable if M2+ stay “online map when cell is up; offline = list/snapshot only.”

---

## 7. Licensing / ToS constraints

**Google Maps Platform**

- License requires displaying Google attribution and complying with Maps End User terms / privacy notices in the app.
- **No scraping / bulk download** of tiles and related Maps content for use outside the Services.
- **No caching** of Maps content except where Service Specific Terms expressly allow (narrow exceptions such as Place IDs; limited temporary coordinate caching for some APIs — not a green light for offline tile packs).
- Practical consequence for DTD: **do not design a custom “download territory tiles” feature on Google**. Rely on online SDK use, or choose another vendor for offline basemaps.

**Mapbox**

- Offline **basemap** packs are a **documented, supported** product path (style packs + tile regions), subject to Mapbox ToS, attribution, and account offline-pack limits.
- Maps SDKs for Mobile = **MAU**-based self-serve on the public price list; offline basemap region downloads on the current mobile Maps path are included in that MAU model (per Mapbox offline help). **Navigation SDK**, Search, Geocoding, and web tile APIs meter separately if ever added.
- Still must not misuse tiles outside Mapbox’s allowed offline mechanisms.

**Neither vendor replaces DTD’s right to store its own assignment coordinates and address strings** from ZiP/DTD Postgres — that is application data, not map tiles. Keep geocoding/vendor content rules separate from DTD-owned operational data.

### 7a. James ask — anticipated ongoing Mapbox cost (2026-11-30)

**Ask (verbatim sense):** indication of anticipated ongoing cost of using Mapbox, including licensing and usage fees.

**Indication (public list prices — confirm on [mapbox.com/pricing](https://www.mapbox.com/pricing); rates change):**

| Topic | Indication |
|-------|------------|
| Up-front Maps SDK “license” | None on standard self-serve pay-as-you-go |
| Primary meter | **Maps SDKs for Mobile MAUs** (device that uses the map ≈ 1 MAU / billing month) |
| Free tier | Up to **25,000 MAUs / month** |
| Beyond free tier | Published bands roughly **$4 / $3.20 / $2.40 per 1,000 MAUs** (see live price list) |
| Offline basemap packs | Included in Maps MAU billing on the current mobile Maps path (not a separate offline license) |
| Year-1 DTD (~50 reps, Jim capacity) | Well inside free MAU tier → anticipated Maps SDK ongoing cost **essentially $0 / month** at pilot scale |
| Adds cost if chosen later | **Navigation SDK** (in-app TBT — **out of scope**), Search, Geocoding, web tiles, or enterprise contract |
| Account | Prefer **Zito-owned** Mapbox account + billing alerts; CodesOrbit restricted tokens |

Full reply text: [client-decisions](../chats/client-decisions.md) · RAID **D-02**.

---

## 8. Credentials, Firebase/GCP vs Mapbox, CI secrets

| Concern | Google path | Mapbox path |
|---------|-------------|-------------|
| Account ownership | Zito GCP (and Firebase if used) project; grant CodesOrbit Editors as asked | Zito Mapbox account; grant CodesOrbit access |
| Keys in app | Android + iOS Maps API keys, restricted by app identity | Public access token, restricted by bundle / URL |
| Secrets in CI | Store keys in CI secret store / secure files; never commit; rotate on leak | Same for secret tokens; public token still treat as sensitive config |
| Staging vs prod | Separate keys / restrictions per env | Separate tokens / scopes per env |
| Missing key behavior | Required by US-M2-03 — feature-detect at runtime | Same |
| Backend role | Backend does not need to proxy map tiles for M2; may later issue short-lived tokens if design requires | Optional token minting via backend for tighter control |

**Compliance checklist (either choice)**

- Keys only in CI secrets / secure env injection; not in git history or Mattermost.
- Restrict keys to package/bundle; disable unused Maps APIs on GCP.
- Document who owns billing alerts and rotation (Zito vs CodesOrbit).
- Staging can use interim keys so Flutter map work is not blocked while procurement finishes (sprint input: “or interim Google for staging”).

---

## 9. Rep UX, rural completeness, effort

### Rep UX

- Both support marker-heavy territory views and outdoor-readable contrast if we style carefully (client already asked for outdoor button readability).
- List ↔ map parity is an app design problem, not a vendor differentiator.
- Navigation UX is dominated by the **external** maps app the rep already trusts.

### Rural accuracy / completeness

- For US fiber/cable DTD turf, both basemaps are generally adequate at street level; **pilot-area spot checks** beat vendor marketing.
- Address **placement** quality depends more on ZiP/DTD coordinate quality and geocoding process than on which SDK draws the basemap.
- Satellite / hybrid views: both can expose; useful for missing-home / driveway context (M3 missing-address exception uses GPS + note — map is supporting, not authoritative).

### Development effort / complexity

| Work | Google | Mapbox |
|------|--------|--------|
| M2 markers + switch + navigate + missing-key | Low–moderate | Low–moderate |
| Team familiarity | Often higher (common default) | Slightly higher if team is Google-only today |
| Later offline basemap packs | High risk / likely non-starter under ToS | Moderate (supported APIs; pack lifecycle, disk, zoom strategy) |
| Account setup | GCP + possible Firebase | Mapbox dashboard + token hygiene |

---

## 10. Options, tradeoffs, open questions for Leeanne / James

### Option A — Google Maps for embedded map (M2+)

**Pros:** Familiar stack; strong US basemap; Firebase/GCP may already fit other mobile needs; sufficient for online M2 map UI.  
**Cons:** Weak path to downloadable territory basemaps; ToS blocks the offline-tile story James highlighted; offline Map tab may degrade to markers-without-basemap or unavailable map.

**Best if:** Zito confirms offline success = assignment list/snapshot (+ later visit queue), and basemap may require network.

### Option B — Mapbox for embedded map (M2+, offline packs later)

**Pros:** Strongest match to offline basemap R&D; official Flutter offline APIs; same M2 feature set achievable.  
**Cons:** New vendor account/process; offline pack UX (download Wi‑Fi preferred, storage, expiry) must be designed; team learns Mapbox styling/tokens.

**Best if:** Reps must **see the map** in low/no-cell areas after a prior download of their territory.

### Option C — Hybrid (interim)

Ship M2 list + external navigate first; embed online map with **interim** keys (either vendor) while Zito decides; avoid investing in offline packs until Option A/B is locked.

**Pros:** Unblocks sprint Week 2 map story; reduces wrong-vendor rework on packs.  
**Cons:** Possible one-time plugin swap if final vendor differs from interim.

### Open questions (need Leeanne / James)

1. For “work without cellular,” must the **Map tab basemap** render offline, or is **list + visit forms** enough once snapshot exists?
2. Who owns the cloud account and billing alerts — Zito GCP/Firebase, Zito Mapbox, or both during evaluation?
3. Pilot geography for a rural completeness spot-check (counties / contractor turf)?
4. Accept **interim staging keys** so Flutter map can proceed before final vendor lock?
5. Any enterprise preference or existing Google/Mapbox relationship that should bias Option A or B?
6. Confirm M2 will **not** include offline tile packs in **exit criteria** (aligns with current sprint/test plan) even if Mapbox is chosen — a parallel **demo** may still exercise packs ([offline-map-download-demo](../sprints/m2/offline-map-download-demo.md)).
7. Confirm acceptance of **external** Google/Apple turn-by-turn (Mapbox Navigation **out of scope**) — CodesOrbit design locked; client ack welcome (**A-06**).

---

## 11. Suggested decision path

1. **CodesOrbit recommendation:** **Option B (Mapbox)** for DTD (offline **basemap** packs / mobile-first). RND complete.  
2. Leeanne/James **confirm** Mapbox (or override with rationale); answer open questions on account ownership and whether Map-tab basemap must render offline later.  
3. Provision **Mapbox** staging tokens immediately (or interim keys) so US-M2-03 is not blocked; M2 still ships online map + assignment snapshot + **external** navigate — offline basemap packs after M2 if confirmed (thin demo may run in parallel; see [demo note](../sprints/m2/offline-map-download-demo.md)).  
4. Keep **Navigation SDK / in-app TBT out of scope**; cost indication already provided (section 7a).  
5. Record client confirm in [client-decisions](../chats/client-decisions.md) and close RAID **D-02**.

---

## 12. Version

| Version | Date | Change |
|---------|------|--------|
| 0.1 | 2026-11-26 | Initial R&D from James ask, M2 scope, architecture open item, and Flutter/offline plugin review |
| 0.2 | 2026-11-27 | CodesOrbit recommendation locked: **Mapbox** for DTD (offline packs / mobile-first). Status: RND done; awaiting client confirm |
| 0.3 | 2026-12-01 | Cross-link Faisal → Uzair offline map download **demo** (home card + Mapbox pack + homes local DB); still not M2 exit |
| 0.4 | 2026-12-01 | James cost ask/reply (section 7a); **Mapbox in-app TBT out of scope** — native Google/Apple hand-off; offline TBT possible but not feasible (section 4a); RAID A-06 / R-07 |
