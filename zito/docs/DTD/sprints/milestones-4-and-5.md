# Milestones 4 and 5

**Date:** 17 December 2026  
**Status:** Planning. This is not a new client decision.

The original task plan has six milestones. This file covers Milestone 4 and Milestone 5. Hardening and production readiness stay in the later window.

The 16 December report is the record of what the admin panel and the mobile app already show: [Milestone 2 and 3](../../../web-docs/index.html#/milestones). Locked rules are in [locked user requirements](../locked-requirements.md).

## Already delivered, across milestones

The 16 December report shows these pieces. Milestones 4 and 5 do not rebuild them.

- Admin panel: contractors, managers, sales reps, territories, addresses, a disposition list, and dashboard totals. Only the contractor name can be edited.
- A person belongs to one contractor.
- The rep sees assigned territories, can filter them, and can download maps for offline use.
- The rep can update a sale status.
- The manager assigns a territory to a sales rep.

The locked sale rules are already set, and the prototype shows the steps. Gig Sale shows Gig Speed promos and prices. Mega Sale shows Mega promos and prices. The quoted price matches the screen. The rep adds modem/ONU and/or eero quantities. ZiP owns the offers and the prices. The app stores the package id that maps to ZiP. The admin selects which of those offers a campaign can use.

## Still left from earlier milestones

These are not new Milestone 4 features. The sale cannot be honest until the first three are in place.

| Left from earlier work | Why it sits in front of Milestone 4 |
|---|---|
| Saving a visit or a sale draft on the phone is not fully working | The lock says the draft stays on the phone, and booking waits until sync |
| The 13 visit outcomes, plus Follow Up / Go Back with a date and time | The report only records a sale-status update |
| A manager adding a territory in the app | Old work from before the lock. The admin adds territories. This comes out in the next milestone |
| Several reps on one territory, with a reason and a history of who assigned it | Locked on 8 December. The delivered app assigns one rep |
| Missing-address note, with GPS when the phone has it | Accepted for the visit milestone. Zito validates it. It does not create a location |
| Campaign and suppression data from Beck | The contract is still a draft. Suppressed homes must stay out of a normal sale |
| Keycloak sign-in for managers and reps | Locked. The demo still uses the local accounts in the report |
| Editing beyond the contractor name | The report says this waits until the required fields are confirmed |

Two decisions stay open, so this plan does not pick them. Who creates the rep is still open. Jim asked on 15 December whether everyone agrees that ZiP owns offers and prices, and that agreement is not recorded. Leeanne’s package-id note is what the sale uses until that is answered. Notifications are not approved.

The APIs and the admin panel are still limited to the internal network. People outside that network cannot try the app until the public configuration is finished.

## Milestone 4 — sales draft

Finish the carry-in above, then build the pre-sale flow on ZiP data.

1. The rep opens a home and records one of the 15 names. A visit name returns to the home list. Follow Up / Go Back asks for a date and time. Gig Sale or Mega Sale opens the draft.
2. The draft stays on the phone with no signal, including after the app restarts. Sync sends it once.
3. The admin creates territories and homes. The manager only connects reps to territories that already exist, including more than one rep on a territory. The manager-created territory screen comes out.
4. Customer and address match against ZiP, including a duplicate review.
5. Serviceability comes back as eligible, ineligible, uncertain, or retry.
6. Choose a package shows the ZiP offer for that sale label, with the price and the equipment quantities. The admin maintains the package ids. A manager does not create packages.
7. The draft keeps the rep, the contractor, the campaign, and the location, and it can be resumed.
8. Before the draft can move on, the app rechecks the ZiP price. The price on the screen is the price that continues. A cached price is not submitted as current.

A suppressed or ineligible home cannot continue into the sale. There is no flag-and-offer path. The admin does not add or retire disposition names in this milestone. The app keeps the 15 names already composed.

## Milestone 5 — consent, order, and appointment

1. Customer contact, then the existing Zito agreement and cancellation notice, consent, and signature. Zito provides the forms and confirms how they are delivered. There is no new document system.
2. The review shows the package, the equipment, the rechecked price, and the rep, contractor, and campaign.
3. Submit creates one ZiP order. A retry uses the same request id and does not create a second order.
4. The rep picks an installation slot only after the phone has synced. Booking does not run while the draft is still only on the phone.
5. Reschedule picks a new slot and a reason. The old slot and the new slot both stay in the history.
6. The rep can see booked, not accepted, failed, and unknown, and can recover from a failed or unknown booking.
7. Sale and appointment events stay on the DTD server for Beck to read. The payload waits on the Beck contract. This milestone does not invent that payload.

## After Milestone 5

Production readiness, UAT, public network access, and a full Beck reconciliation stay in the later window. Disposition-catalog editing and notifications stay out until they are approved.
