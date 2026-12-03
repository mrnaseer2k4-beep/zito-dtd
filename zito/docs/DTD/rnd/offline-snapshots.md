# DTD — Offline snapshots

**Status:** Planning. Not an M2 exit. **As of:** 2026-12-03 **Audience:** Product, Flutter, backend **Related:** US-M2-04 (read-only assignment browse), the planning page `offline-snapshots.html`, the field-app contract

This note records the working approach for a partial offline day, and how a rep learns that a newer snapshot exists after a manager changes coverage.

## What M2 already promises

A rep can browse assigned work from a cached snapshot when the signal is weak. The phone shows freshness and last-sync. Pull to refresh works when online. M2 does not claim a full offline visit or sale. A manager reassignment stays online, because the caution and the history need the server.

The live contract matches that thin snapshot: a version, the territories the rep holds, and the homes. The street picture is not in that payload.

## Three pieces

A partial offline day is three pieces. Mixing them into one file makes the phone look fully offline.

| Piece | What it is | When it is fetched |
| --- | --- | --- |
| Assignment snapshot | Territories, homes, last disposition, active offer packages | While there is a signal. The phone then reads it with no signal. |
| Map pack | The street picture. Mapbox, not this API. | A separate download while online. Pins and the polygon still draw from the snapshot if the pack is missing. |
| Phone outbox | Dispositions and sale drafts recorded after the download | Stays on the phone until sync. Booking the installation waits for that sync. |

### Rep download

- Polygon and home pins, so the boundary and the pins draw with no signal. Streets come from the map pack.
- Assigned locations: address, pin, territory, and the ZiP location id when the home came from the daily list.
- Last disposition the server has accepted. Not interested and Do not contact mark the home so a later sale is blocked. A new disposition recorded with no signal goes in the outbox.
- Active packages only: id and name. Sample names are Fiber 300, Fiber 500, and Fiber 1 Gig.
- Outcome labels, the snapshot version, and the last-sync time.
- Worth adding if confirmed: follow-up time, and visit order from the daily list.

Leave out other reps, inactive packages, street tiles inside the data file, and the install booking.

### Manager

Assign, draw, create or move a home, and deactivate stay online. The server checks the caution and the polygon, including “House is out of territory boundary”.

A later look-only download can hold the team split, territories including inactive, homes with the last disposition, and packages both active and inactive. M2 does not require that download.

## How a rep hears about a new snapshot

Keep one current version for that rep. The phone compares it with the version it already stored. That comparison is the signal. Full copies of older snapshots are not kept for the rep to reopen. The working set is always the latest. Who assigned a territory, and since when, already lives on the assignment. Visits already live on the home.

The screen we accept:

- On open, or on pull to refresh, call a light status check.
- The same version stays quiet.
- A newer version opens a dialog.
- The dialog shows one line on what changed, then the download steps, then **Sync all**.
- Each step shows a circular progress mark, then a green check when that step is stored.
- The list is the download steps, not a list of past snapshots, and not one row per home.
- The old copy stays until assignment data is stored, then the phone swaps. A failed street pack leaves that row unchecked. The list and the pins still work.
- The outbox is not cleared by the download.

```mermaid
flowchart TD
  mgr["Manager confirms an assign or a switch"] --> hist["Server stores who, when, and the reason"]
  hist --> head["Server sets the current version on each affected rep"]
  head --> gain["Rep who gained the territory"]
  head --> loss["Rep who lost the territory"]
  gain --> learn["Phone learns on open, or by one notice"]
  loss --> learn
  learn --> dialog["Dialog: what changed, and the download steps"]
  dialog --> all["Sync all"]
  all --> data["Assignment data: progress, then a green check"]
  all --> map["Street pack: progress, then a green check"]
  data --> swap["Replace the working copy only after assignment data is stored"]
  map --> swap
  swap --> outbox["Outbox of unsynced visits stays on the phone"]
```

### Steps

1. The manager confirms the assign. The server writes the history and sets a new `snapshot_version` on the rep who gained the territory and the rep who lost it. A new daily home list does the same for every rep whose homes changed.
2. The server queues one delivery row per affected rep, with the next try set to now.
3. The push worker sends one notice: a newer download is available. If the send fails, the next try moves out by backoff: about 30 seconds, then 2 minutes, then 10, then 30, then an hour, and it stops there. If the phone has already checked in on that version, the row is skipped.
4. When the rep opens the app, the phone calls the status check with the version it holds.
5. Sync all downloads assignment data, then the street pack.
6. The phone swaps the working copy only after assignment data is stored.

### Notice timing

Send the first device notice as soon as the version changes. Exponential backoff is the retry gap when that send fails. It is not a wait of some hours before the first notice. A delay of hours leaves the rep on yesterday’s list.

Each retry is silent if a notice for that version is already on the device. One version, one notice. Push itself is still the later spike. The open-app check works without it.

## Schema

The snapshot body is built from the territories, homes, dispositions, and packages already stored. It is not copied into a history table.

| Table | Fields | Role |
| --- | --- | --- |
| `rep_snapshot_head` | `rep_id`, `snapshot_version`, `generated_at`, `reason_code`, `summary`, `previous_version`, `source_manager_id`, `source_event_id` | One row per rep. The current version. `reason_code` is `daily_list`, `territory_assigned`, `territory_removed`, `homes_changed`, or `packages_changed`. |
| `snapshot_delivery` | `rep_id`, `snapshot_version`, `attempt_count`, `next_attempt_at`, `state`, `last_error` | The push retry. `state` is `pending`, `sent`, or `skipped`. Skipped means the phone already reached this version through the status check. |

On the phone, the stored version plus a row per download step (`waiting`, `running`, `done`, `failed`) draws the progress and the green check.

The status call is a light read:

```json
GET /v1/assignment-snapshot/status
If-None-Match: snp_12

{
  "snapshot_version": "snp_13",
  "generated_at": "2026-12-03T15:10:00Z",
  "reason_code": "territory_assigned",
  "summary": "North was assigned to you",
  "parts": [
    { "part": "assignment_data", "required": true },
    { "part": "map_pack", "required": false }
  ]
}
```

The same version the phone already has returns unchanged, and the dialog stays closed.

## Still open

- Street pack downloaded while online, then usable later. List and pins work when the pack is missing.
- Latest disposition in the snapshot. New ones wait in the outbox.
- An offer row is an id and a name, unless the phone needs more.
- Older visits load when online. Say if the download should carry the last few.
- Follow-up time on the home, yes or no.
- Blocked homes stay visible. Say if they should leave the working list.
- Customer status only if Zito has agreed the rep may see it.
- A manager offline view is later. M2 manager work stays online.
- The notice flow above is the working approach. Say if the first notice should wait.
