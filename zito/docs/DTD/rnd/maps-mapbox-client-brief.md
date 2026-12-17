# Mapbox vs Google Maps — client summary

**Audience:** James / Zito (product / ops)  
**Date:** 2026-12-02 (demo shown 2026-12-01)  
**Recommendation:** **Mapbox** for the in-app map

---

## Demo shown to James (2026-12-01)

CodesOrbit showed James the Mapbox downloadable map. A territory basemap can be downloaded for use without cellular, and the assigned-address **markers are listed on that map**.

## Question from James — licensing and cost

James asked for the anticipated ongoing cost of Mapbox, including licensing and usage fees.

- No separate up-front Maps SDK license on standard self-serve.
- Billing is by **monthly active users (MAU)**. A device that opens the map counts once per month.
- Free through **25,000 MAUs / month**. Year-1 DTD is about **50 reps**, inside that tier, so the anticipated Maps SDK cost is **about $0 / month**.
- Offline basemap downloads on this Maps SDK path are included in that MAU billing.
- The Navigation SDK, Search, and Geocoding are not in this cost. They are not in the current scope.

The full price table is in section 4. Rates can change; re-check [mapbox.com/pricing](https://www.mapbox.com/pricing) when the account is opened.

## Assumption — navigation

Turn-by-turn is **not** inside DTD. The phone’s **native map apps** handle it: **Google Maps** or **Apple Maps**. Tapping Navigate leaves the app. Mapbox in DTD is the basemap and the markers, including the downloadable territory map. In-app Mapbox turn-by-turn is out of scope.

---

## 1. Solution summary

DTD is a **mobile-first** field app for intermittent cellular. CodesOrbit recommends **Mapbox** for the **in-app map**.

| Capability | How DTD will handle it |
|------------|------------------------|
| Address markers on a map | Mapbox Maps SDK in Flutter (marker positions come from DTD assignment data) |
| Map ↔ list switch | Same assignment data; shared selection |
| Offline **assignment / home** data (list + markers) | While **online**, pull an approved **snapshot** into the local DTD store → then **browse offline** (M2; read-only) |
| Offline **basemap** (streets still draw without cell) | While **online**, download a Mapbox **territory pack** → then map draws offline |
| Turn-by-turn driving directions | **Not** inside DTD — native **Google Maps / Apple Maps** (section 3) |
| Record visits/sales while offline | **Milestone 3 (M3)** write queue — not M2 / not the Mapbox pack (section 6) |

**Why Mapbox (vs Google Maps for the embedded map):** Google Maps Platform does not offer a supported path for custom offline territory basemap packs (bulk tile caching is restricted). Mapbox provides first-class offline region APIs for Flutter, which matches the need for reps to download turf maps and work when cellular is weak.

Google Maps / Apple Maps remain the apps used for **navigation** (section 3). They are not required for drawing the in-app basemap once Mapbox is in place.

---

## 2. What Mapbox covers in the app

1. **Online map tab** — pan/zoom basemap with markers for assigned addresses.  
2. **Offline basemap packs** — when a territory is assigned, the rep can download that territory’s **Mapbox map** while online for use without internet. Typical territory pack size target is roughly **25–80 MB** (streets style, precise territory geometry).  
3. **Credentials** — Zito-owned Mapbox account; public access token in the app (restricted by bundle / package); secret tokens stay server-side / CI only.

**Alongside Mapbox (DTD backend / local store, not Mapbox tiles):** assignment and homes data are downloaded as a **snapshot** while online so list and markers work offline.

Mapbox offline packs are **basemap tiles and style assets** only. They do **not** replace turn-by-turn navigation, and they do **not** by themselves enable recording visits/sales offline.

---

## 3. Navigation — native apps only (Mapbox Navigation excluded)

**Design:** Turn-by-turn is handled by the phone’s **native maps apps** — **Google Maps** or **Apple Maps**. Tapping Navigate opens that app with the address or coordinates and **takes the user outside DTD**.

**Why Mapbox in-app turn-by-turn is out of scope**

| Reason | Detail |
|--------|--------|
| Product fit | Reps already trust Google Maps / Apple Maps for driving directions |
| Scope | Clarifications call for a **launch-to-navigation** action, not an in-app Navigation SDK |
| Effort | Mapbox **Navigation SDK** is a separate product surface (routing UI, voice, reroute, Flutter/native wiring) |
| Data size | Offline turn-by-turn needs **routing tiles** in addition to basemap packs — larger downloads and more disk |
| Commercial | Navigation meters separately from Maps SDK usage |

Mapbox **can** support offline turn-by-turn with the Navigation SDK and routing tiles, but that path is **not planned** and is **not feasible** for the current DTD delivery. Offline Mapbox in DTD means **see the map without cell**, not **navigate inside the app without cell**.

External Google/Apple Maps may still need their own connectivity (or their own offline downloads) for turn-by-turn — that is outside the DTD Mapbox pack.

---

## 4. Anticipated ongoing Mapbox cost

Based on Mapbox’s public **Maps SDKs for Mobile** price list ([mapbox.com/pricing](https://www.mapbox.com/pricing); rates can change):

| Topic | Indication |
|-------|------------|
| Up-front Maps SDK license | None on standard self-serve pay-as-you-go |
| How billing works | **Monthly active users (MAU)** — a device that opens/uses the map counts once per billing month |
| Free tier | Up to **25,000 MAUs / month** |
| Beyond free tier | Published bands roughly **$4 / $3.20 / $2.40 per 1,000 MAUs** (see live price list) |
| Offline basemap packs | Included in Maps MAU billing on the current mobile Maps path |
| Year-1 DTD scale (~50 field reps) | Well inside the free MAU tier → anticipated Maps SDK ongoing cost **essentially $0 / month** at pilot scale |
| Not included (and not in current scope) | **Navigation SDK**, Search, Geocoding, or web tile APIs if added later |

**Ops:** Prefer a **Zito-owned** Mapbox account with billing alerts; CodesOrbit uses restricted tokens. Confirm current rates on the live pricing page when the account is opened.

---

## 5. What Zito should provision

1. Confirm **Mapbox** as the embedded map vendor for DTD.  
2. Create a **Zito Mapbox account** and grant CodesOrbit access.  
3. Issue **staging** (and later production) access tokens with app restrictions.  
4. Keep billing alerts on the Zito account.

Staging interim tokens are enough for Flutter map work to proceed while account setup finishes.

---

## 6. Offline clarity — download online, use offline

### 6.1 Two separate downloads (both while online)

| Layer | What is downloaded while **online** | What works **offline** after that |
|-------|-------------------------------------|-----------------------------------|
| **A. Assignment / addresses (list + markers)** | Approved **snapshot** (and homes) into the local DTD store | **Browse** list and map **markers** from cache (read-only in **M2**) |
| **B. Mapbox basemap (streets / style)** | Territory **offline map pack** (Mapbox TileStore / style pack) | Map **still draws** the basemap without cell |

**Important:** Markers are **DTD assignment data**, not Mapbox tiles. Seeing markers offline does **not** mean the street map is available — that needs layer **B**. Completing a visit or sale offline needs layer **C** below (M3).

### 6.2 What each milestone covers

| Milestone | Offline capability |
|-----------|-------------------|
| **M2** — Territories, assignments, maps | Online map/list; offline **browse** of assignments after snapshot; optional Mapbox **basemap** pack so the map draws offline; Navigate → Google/Apple |
| **M3** — Visits, outcomes, follow-ups and **reliable offline** | Full **visit** (and related) **write queue**: create offline, survive restart, retry, sync on reconnect |
| Later (e.g. M4+) | Sale / pricing / order flows with their own online/offline rules (e.g. authoritative price before submit) |

**Full offline visit/sale write queue** = **Milestone 3 (M3)** in the clarifications plan (*Visits, Outcomes, Follow-ups and Reliable Offline* — encrypted local event queue, offline create + reconnect tests). It is **after M2** and is **not** decided by the Mapbox basemap choice.

### 6.3 Boundaries at a glance

| Included with Mapbox + M2 | Not implied until M3 (or later) |
|---------------------------|----------------------------------|
| Download snapshot online → browse list/markers offline | **Recording** visits/sales offline and syncing later |
| Download Mapbox pack online → basemap draws offline | In-app Mapbox turn-by-turn |
| Launch Google/Apple Maps for directions | That Google/Apple navigation works offline without their own setup |

---

*CodesOrbit — DTD maps recommendation for client review.*
