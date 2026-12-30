# Notification service

**Date:** 17 December 2026  
**Status:** Our recommendation. It is not locked until you reply. On 20 December Jim said Zito is considering self-hosted Novu Community Edition and asked Dustin about the hosting effort. That note is not a lock.

More than one app can use the same two services. One notification service holds the in-app list and sends the mobile push through Firebase. One mail sender sends the email. A new app is another caller. It does not need its own platform.

The handoff list still asks when you can deliver the sign-off. This page is the feature.

## Time and cost

This is our judgment for these five notices. It is not a quote. The small service we would build is the baseline.

| | Small service we build | Novu Cloud | Novu we run ourselves |
|---|---|---|---|
| Time | Baseline | About the same. About 10% less if the phone reads its list from Novu and we skip our own inbox store | About 15–25% more the first time, from standing the stack up |
| Cost of the build | Baseline | About the same, because it follows the time | About 15–25% more |
| Cost of keeping it running, at about 2,000 to 5,000 notices a month | No server that stays on. Lambda, a queue, DynamoDB, and Firebase sit inside their free allowances. A small service on the DTD server is still possible | Less at this volume, because the platform is already up. Firebase and the mail sender are still in both, and this volume sits inside Novu's free allowance. The platform bill can increase as we grow | About two to three times the work |

Novu Cloud is less to keep running at this volume, because Novu already runs the platform. The build stays about the same. The triggers, the device token on the phone, and the in-app list are still ours. Novu replaces the sender and the inbox store, and that time goes into Novu workflows, subscribers, Firebase, and the mail sender. For these five notices those two sides meet in the middle.

The platform bill can increase as we grow. Today's count sits inside the free allowance. More notices, or more apps, can move Novu Cloud onto a paid plan, on top of Firebase and the mail sender. The same higher count stays cheap on Lambda, a queue, and DynamoDB, because those pieces are priced per request and this volume is still small for them.

If more Zito apps join later, each new app on Novu is another workflow, and that can become the smaller path. For DTD alone, the small service is the smaller one.

## Known notices and why they exist

| Notice | Type | When | Who is told, and why |
|---|---|---|---|
| New assignment | Mobile | A manager assigns a territory to a rep | That rep, so they know the territory is theirs to work |
| Assignment change | Mobile | A manager adds or removes a rep on a territory | The reps who were added or removed, so their list matches the assignment |
| Other managers | Mobile and email | A manager changes an assignment another manager of that contractor already made | The other managers of that contractor, so they know who changed it. The change already stands. Nobody approves it |
| Follow up | Mobile | A Follow Up or Go Back time arrives | The rep who set it, so they go back at the time they chose |
| Territory changed offline | Mobile | A rep's territory changed while the phone had no signal | That rep, when the phone connects, so they learn about the change. Visit work already on the phone stays |

Marketing mail stays with Beck. A finished map download is a notice from the map on the phone. Neither one is this service. Text messages stay out. Building these notices waits until you sign off, and it sits after Milestone 4 and Milestone 5.

## Why Novu is not the fit right now

Novu is an open-source notification platform. It can send in-app, email, and mobile push. The mobile push goes through Firebase. The phone still gets a Firebase device token, and Novu sends through Firebase with that token. Novu does not send the email itself. A mail sender is still connected to it.

Novu Cloud is about the same to build. The comparison is above. It is less to keep running at this volume, because the platform is already up, and that bill can increase as we grow. We would rather spend the time on the notices.

A self-hosted Novu install is an API, a worker, a websocket service, a dashboard, MongoDB, and Redis, and we would still connect Firebase and a mail sender. Novu's own single-machine guide sizes that at 4 processors and 8 GB of memory for the Novu services, plus MongoDB at 2 GB of memory and 20 GB of disk, Redis at 2 GB, and object storage. Their larger guide splits those pieces across many machines. Our notices do not need that.

## How many notices, from Jim's year-1 figures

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

## What we would run

We may not need a separate server that stays on. For about 2,000 to 5,000 notices a month, AWS serverless is enough, and more than one app can call it.

- Lambda runs the send when a notice happens, then stops.
- A queue (SQS) holds the notice so the app does not wait.
- DynamoDB holds the in-app list and the device tokens.
- Firebase sends the mobile push.
- The mail sender Zito already uses sends the other-manager email.
- SNS is optional. Firebase already delivers the phone alert, so SNS is only a fan-out.

At this volume those AWS pieces sit inside their free allowances, and Firebase does not charge per push. Novu Cloud is also inside its free allowance here. The difference shows up as the count grows. Novu charges for each extra run. These AWS pieces stay cheap at a higher count.

A small service on the DTD server is still possible. It uses the DTD database for the same list and the same device tokens. Serverless is the path that does not need a machine running all the time.

The five triggers, the device token, and the in-app list are still ours either way. Even if the follow-ups bunch at the start of a field day, that is a small stream.

## Novu's published price

Checked on Novu's pricing page in December 2026. A workflow run is one workflow for one person. Channels inside that run are not billed again. The price does not include the mail sender or Firebase.

| Plan | Price | Included runs a month |
|---|---|---|
| Free | $0 | 10,000. New runs stop at that line until the month resets |
| Pro | $30, then $1.20 per 1,000 more runs | 30,000 |
| Self-hosted community edition | No Novu fee | We run the Novu pieces ourselves |

Our base case, 2,045 runs, and our high case, 4,640 runs, both sit inside the free 10,000. The ceiling of one notice per visit does not. At 44,000 runs, Pro would be $30 plus 14,000 runs above 30,000. That is 14 × $1.20 = $16.80, so $46.80 for the month. We are not planning that volume.

At this volume the Novu bill is not the reason to skip it. That bill can increase as we grow. The reason to skip it now is the extra system, the extra hop, and the infrastructure, for five notices that one service can send.

## Question

Will you need AI workflows in this notification path in the near future? If you will not, Novu is more than these notices need. Each notice would take an extra network hop through Novu, and Novu Cloud adds its own bill on top of Firebase and the mail sender.
