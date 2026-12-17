# DTD app and BigQuery — data exchange, draft 0.1

**Status:** Draft for discussion. Not the final contract. Field names are proposals.  
**Author:** Beck  
**Date:** 2026-12-02  
**Feed this file** when working on the daily home list or on events Beck reads. Do not treat it as signed.

## Directions

| Direction | Who writes | Who reads | What DTD builds |
|-----------|------------|-----------|-----------------|
| Home list | Beck publishes one full list per day, before reps start | DTD app | Consume that list. It is a full list every day, not a list of changes |
| Events | DTD server stores them | Beck reads them from the DTD server | Store the events and offer a read. Do not build a sender or a retry to Beck |

Leeanne confirmed on 2026-12-02 that Beck reads events from the DTD server.

## Rules that are in this draft

- A home that is not on today's list is not visited.
- The list does not include customers, homes with an open order, or homes that refused recently.
- `location_id` is the ZiP Location ID and the key for every exchange.
- `event_id` is created once, where the event is created, and never changes. Beck stores each `event_id` once. Reading the same event again is safe.
- Events do not change. Nothing is rejected for being old. There is no last-write-wins.
- Beck orders visits by `occurred_at`.
- A sale that changes status is a new `sale` event with the same `dtd_request_id`. The `sale` event with the highest `sequence` is the current status.
- `unknown` means ZiP did not answer. The order may or may not exist. ZiP ids are filled once the status is `accepted`.
- A correction is a new event. The original event stays.
- No real-time need. Beck reads every hour, and compares the daily counts once a day.
- Time format is ISO-8601. `occurred_at` carries the local offset. `received_at` is UTC.

## 1. Into the DTD app — daily home list

For the whole list:

| Field | Type | Meaning |
|-------|------|---------|
| `list_date` | date | The day the list was built. Visits and sales send it back |
| `valid_until` | timestamp, UTC | After this time the list is expired |
| `schema_version` | integer | Version of this format |

For each home:

| Field | Type | Meaning |
|-------|------|---------|
| `location_id` | integer | ZiP Location ID. The key for every exchange |
| `address_line`, `city`, `state`, `zip` | text | Address for the list and map |
| `territory_code` | text | Territory of the home. Today it is the ZiP tech region |
| `campaign_id` | text, can be empty | Beck's campaign for this home. Visits and sales send it back |
| `priority_rank` | integer | Visit order inside the territory. 1 is first |
| `customer_status` | `Never` or `Former` | Shown to reps only if Zito approves it |

Sample:

```json
{
  "schema_version": 1,
  "list_date": "2026-12-04",
  "valid_until": "2026-12-05T18:00:00Z",
  "homes": [
    {
      "location_id": 1234567,
      "address_line": "12 Example St",
      "city": "Saint Marys",
      "state": "PA",
      "zip": "15857",
      "territory_code": "PA4-N",
      "campaign_id": "example_campaign",
      "priority_rank": 14,
      "customer_status": "Former"
    }
  ]
}
```

## 2. Out of the DTD app — events Beck reads

On every event:

| Field | Type | Meaning |
|-------|------|---------|
| `schema_version` | integer | Version of this format |
| `event_id` | UUID | Made once, where the event is created. It never changes |
| `sequence` | integer | Number given by the DTD server, growing with each stored event |
| `event_type` | text | `visit`, `correction`, `sale`, `missing_home`, `location_matched`, `assignment` |
| `occurred_at` | ISO-8601 with local offset | When it happened. Phone time for a rep's action |
| `received_at` | ISO-8601, UTC | When the DTD server stored it |

Also on every `visit`, `correction`, `sale`, and `missing_home`:

| Field | Type | Meaning |
|-------|------|---------|
| `rep_id`, `contractor_id` | text | Stable ids, not names |
| `territory_code` | text | Same values as in the list |
| `location_id` | integer | ZiP Location ID. For a missing home: `provisional_location_id` |
| `list_date` | date | The list the phone had |
| `campaign_id` | text | Copied from the list row |

Extra fields by event type:

| Type | Extra fields |
|------|----------------|
| `visit` | `outcome_code`, `follow_up_at` |
| `correction` | `corrects_event_id` and the corrected fields. The original event stays |
| `sale` | `dtd_request_id`, `sale_status` (`pending`, `accepted`, `rejected`, `unknown`), `zip_customer_id`, `zip_order_id`, `zip_work_order_id`, `install_date` |
| `missing_home` | `provisional_location_id`, `address_text` |
| `location_matched` | `provisional_location_id`, `location_id` |
| `assignment` | `territory_code`, `contractor_id`, `rep_id`, `effective_from`, `effective_to` |

Beck also needs three small lists: reps (`rep_id`, name, `contractor_id`, active), contractors, and outcome codes (`outcome_code`, label, active).

Read access he asked for:

- Read-only events in `sequence` order: all events after number N.
- A count of events per day, for a daily check.
- If a read fails, he reads again from the last number he has.

Sample:

```json
{
  "schema_version": 1,
  "event_id": "0b8f6c1e-5d1a-4c57-9a41-2f6f0f4d9c11",
  "sequence": 48211,
  "event_type": "visit",
  "occurred_at": "2026-12-04T15:12:09-05:00",
  "received_at": "2026-12-04T21:40:31Z",
  "rep_id": "rep_0042",
  "contractor_id": "contractor_03",
  "territory_code": "PA4-N",
  "location_id": 1234567,
  "list_date": "2026-12-04",
  "campaign_id": "example_campaign",
  "outcome_code": "not_home",
  "follow_up_at": null
}
```

## 3. Answers to the 2026-11-26 questions

| Question | Answer |
|----------|--------|
| Stable id | `event_id` on every event. `dtd_request_id` on every sale event, the same from the draft to the ZiP order |
| Duplicates | Beck stores each `event_id` once. Reading the same event again is safe |
| Order and late events | Events do not change. Nothing is rejected for being old. There is no last-write-wins. Visits are ordered by `occurred_at`. The `sale` event with the highest `sequence` is the status of its `dtd_request_id`. A correction is a new event |
| Retry and delivery | Beck reads events from the DTD server (Leeanne, 2026-12-02). DTD does not build sending or retry. Read-only access in `sequence` order, plus a daily event count. A failed read is repeated from the last number he has |
| Time format | ISO-8601. `occurred_at` with the local offset. `received_at` in UTC |
| Speed | No real-time need. Read every hour. Compare daily counts once a day |

## 4. Not final yet

- Outcome codes. Updated 2026-12-09: ownership is split. DTD stores the rep knock status on the visit. Beck does not want the four marketing outcomes (Hard no, Not home, Some interest, Converted) stored as the visit outcome. He maps those on his side. A sale stays a separate event in this draft. Leeanne answered the names on 9 Dec at 10:22 PM: 15 names kept, Gig Sale and Mega Sale are the only sales labels, and Not Hime is Not Home. Gaps remain. See the 2026-12-09 night entry in `chats/client-decisions.md`.
- How the list is delivered to the app, and the form of the read access for events.
- The values of `territory_code`.
- Whether reps see `customer_status`. The draft shows it only if Zito approves.
