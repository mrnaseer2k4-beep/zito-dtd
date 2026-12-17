# Handoffs to lock

**Date:** 17 December 2026  
**Status:** A list to lock. This is not a new decision until you reply.

We have not set dates. For each item, please tell us when is the best time for you to deliver it.

## Separate server for DTD

On 9 December Jim locked the access rule. A contractor does not use a VPN and does not use the internal network. The app talks to the server over HTTPS. ZiP stays private.

Today the APIs and the admin panel run on the shared CSR staging host, and only inside the internal network. That was recorded on 16 December. People outside that network cannot try the app.

**What we need.** A separate server for DTD, with no network binding. The app and the admin panel open over HTTPS without the internal network and without a VPN. ZiP stays on the private network. The DTD server talks to ZiP from inside. A contractor never opens ZiP.

**When is the best time for you to deliver this?**

**From:** Chad, with Jim.

## SSO

Locked on 9 December. Managers and reps sign in the same way, through Keycloak, with SSO and MFA, over OIDC. The DTD app holds the role, the contractor, and the permissions. A ZiP account is not required for that sign-in. The test environment is coordinated with Chad. We will not build a different sign-in that would be replaced.

The demo still uses the local accounts on the [Milestone 2 and 3 report](../../../web-docs/index.html#/milestones).

**What we need.**

- A Keycloak test realm for DTD.
- The client settings the app and the admin panel will use.
- One test manager and one test rep.
- How Chris and Nick sign in to the admin panel.
- The SSO information for the full launch, and when that full launch is.

**When is the best time for you to deliver this?**

**From:** Chad.

## Notifications

On 7 December, DTD notifications were not approved. On 8 December Jim asked for a common notification service used across all applications, with in-app, push, and email. The approach is not locked. Leeanne described the residential tech app as an in-app bell, not text messages. Chris asked that the other managers hear about a reassignment by push and email, and that the change stands with no approval.

**Please sign off on one.**

1. A separate notification server for all Zito apps. It covers in-app, push, and email. DTD is the first app that sends into it. If Zito already has a service the other apps use, DTD uses that.
2. Notifications integrated only on the DTD server.

Text messages stay out. Building these notices waits until you sign off. That build sits after Milestone 4 and Milestone 5.

**When is the best time for you to deliver this?**

### Types, triggers, and actions

| Notice | When | Who is told, and why |
|---|---|---|
| New assignment | A manager assigns a territory to a rep | That rep, in the app and by push, so they know the territory is theirs to work |
| Assignment change | A manager adds or removes a rep on a territory | The reps who were added or removed, in the app and by push, so their list matches the assignment |
| Other managers | A manager changes an assignment another manager of that contractor already made | The other managers of that contractor, by push and email, so they know who changed it. The change already stands. Nobody approves it |
| Follow up | A Follow Up or Go Back time arrives | The rep who set it, in the app and by push, so they go back at the time they chose |
| Territory changed offline | A rep's territory changed while the phone had no signal | That rep, in the app when the phone connects, so they learn about the change. Visit work already on the phone stays |

Marketing mail stays with Beck. A finished map download is a notice from the map on the phone. Neither one is this service.

## Our recommendation

**Date:** 17 December 2026. This is our recommendation. It is not locked until you reply.

More than one app can use the same two services. One notification service holds the in-app list and sends the mobile push through Firebase. One mail sender sends the email. A new app is another caller. It does not need its own platform.

Novu is an open-source notification platform. It can send in-app, email, and mobile push. The mobile push goes through Firebase. The phone still gets a Firebase device token, and Novu sends through Firebase with that token. Novu does not send the email itself. A mail sender is still connected to it.

Novu is not the right fit for these notices at this time. Building the five notices ourselves takes about the same development effort as connecting them through Novu, and Novu can take a little more. That extra is given back by the time we would spend running Novu's infrastructure. We would rather spend that time on the notices.

A self-hosted Novu install is an API, a worker, a websocket service, a dashboard, MongoDB, and Redis, and we would still connect Firebase and a mail sender. Novu's own single-machine guide sizes that at 4 processors and 8 GB of memory for the Novu services, plus MongoDB at 2 GB of memory and 20 GB of disk, Redis at 2 GB, and object storage. Their larger guide splits those pieces across many machines. Our notices do not need that.

### How many notices, from Jim's year-1 figures

Jim's figures from 30 November 2026: about 50 reps, 3 to 5 contractor managers, about 30 to 40 home visits a rep a day, and about 2 to 5 sales a rep a day. A visit is not a notice. The notices above are assignments and follow-ups.

These planning assumptions sit on top of his figures. He did not give them.

- 22 field days in a month.
- The base case uses 35 visits a rep a day, the middle of his 30 to 40. The high case uses 40.
- Follow Up or Go Back is 5 percent of visits in the base case and 10 percent in the high case. We do not have this share from the field.
- Each rep has 2 assignment notices a month in the base case and 4 in the high case.
- The other-manager email is 20 a month in the base case and 40 in the high case. There are only 3 to 5 managers in total.
- One Novu workflow run is one notice to one person. In-app and push in the same run count once. That is how Novu's published pricing describes a run.

Base case:

- Visits in a month: 50 reps × 35 visits × 22 days = 38,500 visits. These are not notices.
- Follow-up notices: 5 percent of 38,500 = 1,925.
- Assignment notices: 50 × 2 = 100.
- Other-manager emails: 20.
- Notices in a month: 1,925 + 100 + 20 = 2,045.

High case:

- Visits: 50 × 40 × 22 = 44,000.
- Follow-up notices: 10 percent of 44,000 = 4,400.
- Assignment notices: 200.
- Other-manager emails: 40.
- Notices in a month: 4,640.

A ceiling we are not planning: one notice for every visit would be 38,500 to 44,000 notices a month. That is not this list.

### What we would run

For about 2,000 to 5,000 notices a month, one notification service on the DTD server is enough. It uses the DTD database for the in-app list and the device tokens. Firebase sends the push. The mail sender Zito already uses sends the other-manager email. Even if the follow-ups bunch at the start of a field day, that is a small stream for one service.

### Novu's published price

Checked on Novu's pricing page in December 2026. A workflow run is one workflow for one person. Channels inside that run are not billed again. The price does not include the mail sender or Firebase.

| Plan | Price | Included runs a month |
|---|---|---|
| Free | $0 | 10,000. New runs stop at that line until the month resets |
| Pro | $30, then $1.20 per 1,000 more runs | 30,000 |
| Self-hosted community edition | No Novu fee | We run the Novu pieces ourselves |

Our base case, 2,045 runs, and our high case, 4,640 runs, both sit inside the free 10,000. The ceiling of one notice per visit does not. At 44,000 runs, Pro would be $30 plus 14,000 runs above 30,000. That is 14 × $1.20 = $16.80, so $46.80 for the month. We are not planning that volume.

The Novu bill is not the reason to skip it. The reason is the extra system, the extra hop, and the infrastructure, for five notices that one service can send.

### Question

Will you need AI workflows in this notification path in the near future? If you will not, Novu is more than these notices need. Each notice would take an extra network hop through Novu, and Novu Cloud adds its own bill on top of Firebase and the mail sender.

## Other handoffs

For each row, please tell us when is the best time for you to deliver it.

| What we need | Why | From |
|---|---|---|
| Confirm and lock the schema so we can build edit and delete. A delete does not remove the record. It toggles the status, so the change can be undone. | Edit and delete on the admin records | Leeanne |
| Seed managers through ZiP. Reps already come from ZiP. Managers are created in the admin panel with no ZiP integration. | Manager sign-in and the admin panel | Chad and Leeanne |
| The Mapbox key for the in-app map. The territory map the rep downloads already uses Mapbox. No other map decision is open. | The map the rep already downloads | James |
| The Beck contract. Draft 0.1 on 2 December is a full home list each day, and Beck reads events from the DTD server. It is not final. | A suppressed home must stay out of a normal sale in Milestone 4. The event shape is Milestone 5. | Leeanne and Beck |

## Already set on our side

Proper offline caching for the mobile-first app comes after Milestone 4 and Milestone 5. With no signal, the visit or the sale draft stays on the phone, and booking waits until that draft has synced. Milestones 4 and 5 do the sale, the order, and the appointment while the phone can reach the server. There is no flag-and-offer path unless you lock one. The app keeps the 15 disposition names already composed.
