# DTD — Client requirements & decisions (from chat)

Door-to-Door inspections & dispositions. Formal docs: [client-requirements](/cursor/stores/self/docs/DTD/client-requirements/).

---

## 2026-12-24 — Chris: ZiP is the source of the pricing, and he agrees

**Thread:** residential-customer-app-review. The paste on **24 Dec 2026** shows **1:02 AM**. To Faisal. The message was sent. [Mattermost](https://chat.zitomedia.net/residential-customer-app-review/pl/a9q76tyqy7nxufebb7s3og1iqa). The paste is only this reply. The message he is answering, and the other sections he mentions, are not in this paste.

**Chris (chris.ruding):**

@faisal_naseer I am not sure I understand why there is a feeling that Jim and Leeanne's notes are different. I think your notes are correct in that the app doesnt generate or hold the pricing. It just presents what was built and passed along from Zip. That should confirm the point as to source of the pricing info. I am in agreement on the other sections as well.

**Decision / impact:** Chris does not see a difference between [Jim's 15 December note](#2026-12-15-jim-zip-owns-offers-and-prices) and [Leeanne's 15 December note](#2026-12-15-leeanne-the-app-stores-the-zip-package-id). He agrees that the app does not generate or hold the pricing. The app presents what was built and passed along from ZiP. He says that confirms the source of the pricing. He is in agreement on the other sections as well. Those other sections are not in this paste.

Jim said ZiP is the authoritative source for offers and pricing, and that pricing is not created or maintained independently in the DTD application. Leeanne said the app holds the Zito_Franch_Pkg_Rate id, that id maps to the ZiP record, and the admin updates those records in the app as they change. Chris is treating those two notes as the same rule. He wrote Zip. The earlier notes use ZiP.

This records Chris’s agreement. It does not add a new price rule. Leeanne has not written a separate reply to Jim’s question on whether everyone agrees.

**Status:** Logged 2026-12-24, about 10:40 AM PKT.

---

## 2026-12-23 — Dustin: admins use the same SSO, and Keycloak Admin REST API is enough

**Thread:** residential-customer-app-review. The paste on **23 Dec 2026** shows 5 hours ago, so about 6:50 PM PKT. To Faisal. The message was sent. The paste has no Mattermost link. He said he attached an updated version of the document. That attachment was not in the paste. The file was provided later on 23 December 2026 as `DTD Authentication Overview - Updated 12.22.26.pdf`. The PDF is signed Dustin Kemp, 22 December 2026. The markdown copy is [DTD Authentication Overview, updated 22 December](../dtd-authentication-overview-updated-2026-12-22.md). That copy is not a lock.

**Dustin (Dustin Kemp):**

@faisal_naseer I have attached an updated version of the document. My apologies for the oversight; I was under the impression that administrative access was already incorporated into the Manager role.

Admins would also utilize the SSO/MFA sign in process as Managers and Sales Reps would.
Our Keycloak 26.1.4 stack does not have SCIM configured, and for a pure local-user DTD realm where the DTD Admin Panel drives provisioning, the Keycloak Admin REST API is sufficient.
If a User Is Disabled, or Name/Email Changes in Keycloak → What DTD Should Update:

Primary rule: Keep Keycloak’s immutable sub UUID as the permanent join key in DTD PostgreSQL.
Disabled / session revoked in Keycloak: Treat enabled=false (or revoked sessions) as an immediate authorization failure in the NestJS API (401/403 on API/refresh/sync), mark the DTD account inactive/suspended in app state, and trigger the app’s session-expired/wipe path on reconnect.
Name or email changed out-of-band in Keycloak: Refresh cached email, given_name, and family_name in DTD PostgreSQL from the OIDC token claims on next sign-in (and/or a lightweight Admin API read/reconciliation job) so audit logs and UI display stay accurate.
If an Admin Disables or Updates a User in DTD → What DTD Should Update in Keycloak:

Disable / offboard: Call the Keycloak Admin REST API to set enabled: false and revoke active sessions/logout the user so existing tokens cannot keep syncing.
Name or email update: Call the Keycloak Admin REST API to update firstName, lastName, and email (and emailVerified if re-verified).
Role, contractor, or territory changes: Update DTD PostgreSQL only—we would not put contractor/territory boundaries into Keycloak unless a specific downstream requirement calls for it.

**Decision / impact:** Dustin said admins use the same SSO and MFA sign-in as managers and sales reps. He had thought administrative access was already part of the manager role. The open question on [Authentication flow using SSO](../sso-authentication.md) is answered by this note: admins sign in with Keycloak SSO. This note does not lock the rest of his outline.

His Keycloak stack is 26.1.4, and SCIM is not configured. For a local-user DTD realm where the admin panel drives provisioning, he said the Keycloak Admin REST API is sufficient.

The join key stays the Keycloak `sub` UUID. If Keycloak disables the user or revokes sessions, the API fails the call, the DTD account is marked inactive or suspended, and the app uses the session-expired path on reconnect. He wrote NestJS API. The client-facing name for that service is the backend. If a name or email changes in Keycloak, DTD refreshes the cached email, given name, and family name from the token on the next sign-in, or from an Admin API read. If an admin disables a user in DTD, DTD sets `enabled: false` in Keycloak and revokes sessions. A name or email update in DTD is written back to Keycloak. Role, contractor, and territory stay in DTD PostgreSQL.

The updated document was provided later. The markdown copy is [DTD Authentication Overview, updated 22 December](../dtd-authentication-overview-updated-2026-12-22.md). That copy is not a lock. The PDF says a manager can add territories or assign them to reps. The [locked manager use cases](../locked-requirements.md) say creating and editing a territory stays on the admin panel. This log does not change that lock.

**Status:** Logged 2026-12-23, about 11:55 PM PKT. The updated PDF was stored later the same night.

---

## 2026-12-23 — Not for knocking is already removed, and the manager only removes a rep from a territory

**Source:** this chat, **23 Dec 2026**, about 11:45 PM PKT and 11:49 PM PKT. These are CodesOrbit notes for the reply to Chris. They are not a client message. The reply to Chris was drafted and not sent.

**CodesOrbit:**

Not for knocking we have already removed this from the build we have provided and its no more part .. the screenshots are from the initial UI prototype which may have outdated sections

the manager only de associate reps from territories and reps are enabled and disabled from admin panel by admins

**Decision / impact:** “Not for knocking” has already been removed from the build provided to the client. It is no longer part of the app. The screenshots Chris reviewed are from the initial UI prototype, and some sections on that prototype may be out of date. The client v6 HTML still contains that section. That file is the earlier prototype.

The manager only removes a rep from a territory. Admins enable and disable reps on the admin panel. The [manager use cases](../locked-requirements.md) still say the manager connects reps to territories and homes, and selects and unselects reps. This note does not rewrite that page. Creating and editing a territory stays on the admin panel.

The stats screen is still not locked. Chris’s review is still open.

**Status:** Logged 2026-12-23, about 11:50 PM PKT. Reply to Chris not sent.

---

## 2026-12-23 — Leeanne and Chris on the contractor manager requirements

**Thread:** residential-customer-app-review. The paste on **23 Dec 2026** shows Leeanne 3 hours ago and Chris 2 hours ago. Both messages were sent.

Leeanne: [Mattermost](https://chat.zitomedia.net/residential-customer-app-review/pl/6tg4dc13zbd7idmwxebdk6y5gh).

Chris: [Mattermost](https://chat.zitomedia.net/residential-customer-app-review/pl/wsk3f443ttf7789r5dh14u44iw).

The same paste includes the start of the message those replies answer. That message asks to lock the contractor manager stats screen. The paste stops at “and both dates”. The rest of that sent message is not in this paste.

**Leeanne (leeanne.bertrand):**

@faisal_naseer , I don't see any necessary changes. @chris.ruding , would you review the Contractor Manager requirements and update any required changes?

**Chris (chris.ruding):**

@faisal_naseer @leeanne.bertrand Maybe I am missing something but this still looks like the user interface. Why are we including a section for "not for knocking"? Those should just be hidden from the agent/user. 2- We only sell either Mega or Gig speed service. I am not sure what those tiers are but we really only need those 2 at this point. We may add 2G next year to their offering, but that should be something we can add through the admin portal. Was the link for the contractor manager? I guess I was expecting to see more function for adding, deactivating and assigning territories to agents. Maybe I am misunderstanding but that isnt what I saw

**The ask, as far as this paste goes:**

Hi @leeanne.bertrand , @chris.ruding ,

We want to lock the contractor manager stats screen in the app. Please confirm the flow below, or tell us what to change.

The manager sees only this contractor’s reps, territories, and homes. A manager cannot open another contractor’s dashboard.

The dashboard has four cards. The default period is this week, meaning Monday through today in the manager’s local time. The manager can also choose today, yesterday, this year, or a custom start and end date. This year is 1 January through today. On a custom range, both dates are required, the end cannot be before the start, and both dates

**Decision / impact:** Leeanne sees no necessary changes on what she reviewed. She asked Chris to review the Contractor Manager requirements and update any required changes. She did not say the stats screen is locked.

Chris did not confirm that lock. He said what he opened still looks like the user interface. He asked why a “not for knocking” section is included, and said those homes should be hidden from the agent. He said they sell only Mega or Gig, and he does not recognize the tiers he saw. He said 2G may be added next year, and that should be something the admin portal can add. He asked whether the link was for the contractor manager. He expected functions for adding, deactivating, and assigning territories to agents, and he said that is not what he saw.

The sale already uses Gig Sale and Mega Sale. His note matches that pair. Adding 2G later through the admin portal is what he described. It is not a lock of a third plan now.

The [manager use cases](../locked-requirements.md) say the manager connects reps to territories and homes that already exist. Creating and editing a territory, including adding or removing homes, is on the admin panel. A manager does not change the territory or the homes. Chris’s expectation of adding territories is not the same as that text. An earlier 4 December note said the manager adds and deletes reps and territories. A later note the same night says the manager only removes a rep from a territory, and admins enable and disable reps on the admin panel. See [that note](#2026-12-23-not-for-knocking-is-already-removed-and-the-manager-only-removes-a-rep-from-a-territory).

“Not for knocking” is a section on the client v6 homes list. Chris asked why it was included. A later note the same night says that section has already been removed from the build provided to the client, and the screenshots are from the initial UI prototype. See [that note](#2026-12-23-not-for-knocking-is-already-removed-and-the-manager-only-removes-a-rep-from-a-territory).

The stats screen is not locked. The rest of the lock ask is not in this paste.

**Status:** Logged 2026-12-23, about 11:40 PM PKT. Stats screen not locked. Chris’s review is open. The later note the same night records the build and the manager rule.

---

## 2026-12-21 — Home status available, and a manager correction returns the home to open

**Thread:** residential-customer-app-review. The paste on **21 Dec 2026** shows these times. The messages were sent.

**Faisal (faisal_naseer),** about 1 hour ago. [Mattermost](https://chat.zitomedia.net/residential-customer-app-review/pl/oe9rdzxenprddddgjzjhirc1rr).

also the default status of the home is "available" in DTD database.

**Chris (chris.ruding),** about 20 minutes ago. To Leeanne and Faisal. [Mattermost](https://chat.zitomedia.net/residential-customer-app-review/pl/7k6aahiz1b8omgt9ruu6omfbme).

@leeanne.bertrand @faisal_naseer having it default back to open after the manager corrects a not interested is fine.

**Chris (chris.ruding),** about 19 minutes ago. To Faisal and Leeanne. [Mattermost](https://chat.zitomedia.net/residential-customer-app-review/pl/9s5dkww1jpn6xd1493xp88t7pr).

@faisal_naseer @leeanne.bertrand if the home is "available" in DTD, does that mean the current subs have been parsed out already?

**Faisal (faisal_naseer),** about 18 minutes ago. [Mattermost](https://chat.zitomedia.net/residential-customer-app-review/pl/rcn3kfpu3bnw5quxdmkdehj19r).

@noman

**Noman (noman),** about 15 minutes ago. To Chris. [Mattermost](https://chat.zitomedia.net/residential-customer-app-review/pl/85xgnspq7bnw9bh57m1g8csd9y).

@chris.ruding No. In DTD, “available” only means the home has been added and has not been worked yet. It is the starting status. Consider it open to be assigned.

**Decision / impact:** Faisal said the default status of a home in the DTD database is `available`. Noman answered Chris: `available` does not mean the current subscribers have already been parsed out. It means the home has been added and has not been worked yet. It is the starting status, and it is open to be assigned.

Chris said it is fine for the home to default back to open after the manager corrects a Not Interested. That matches the reopen in RAID **A-07**. He used the word open. Faisal and Noman used the word available for the starting status. These notes do not say whether the stored value after that correction is `available` or open. Chris did not restate that the home is then open to a sale, or that the rep can set any disposition. Whether the original save stays in the history is still open. Leeanne's 20 December note is [below](#2026-12-20-leeanne-a-manager-can-correct-a-wrong-not-interested).

**Status:** Logged 2026-12-21, about 5:55 PM PKT.

---

## 2026-12-20 — Jim: self-hosted Novu Community Edition

**Thread:** residential-customer-app-review, **20 Dec 2026**. The paste shows 10:42 PM. Read 21 Dec 2026. To Dustin Kemp. Leeanne Bertrand and Fahad copied. The message was sent. [Mattermost](https://chat.zitomedia.net/residential-customer-app-review/pl/imjfm688wbn7fjommag7jgqwby).

**Jim (james.rigas):**

We are considering having CodesOrbit deploy the open-source Community Edition of Novu as a centralized notification service, initially for the DTD app but with the ability to support our other applications over time.

Our preference is to self-host it on Zito's infrastructure rather than use Novu's cloud service. It runs in Docker containers and utilizes MongoDB and Redis.

Given our existing infrastructure, how much incremental effort do you think would be involved in hosting, securing and maintaining Novu? Do you see any significant concerns with this approach?

Thanks, Jim

**Decision / impact:** Jim is considering self-hosted Novu Community Edition as the centralized notification service. DTD would use it first, and other Zito apps could use it later. He prefers Zito infrastructure over Novu Cloud. He asked Dustin how much extra effort hosting, securing, and maintaining it would take, and whether Dustin sees a significant concern. This is not a lock. Dustin's answer is not in this paste. Our 17 December recommendation, a small service of our own, is still not locked. The comparison is on the [notification service page](../../../web-docs/index.html#/notifications).

**Status:** Logged 2026-12-21, about 2:40 PM PKT. No reply from Dustin is logged.

---

## 2026-12-19 — Leeanne: interim sales rep and manager accounts on staging

**Thread:** residential-customer-app-review. The paste on **21 Dec 2026** shows 2 days ago. To Faisal. The message was sent. [Mattermost](https://chat.zitomedia.net/residential-customer-app-review/pl/4hyj5416dibipqro5s86fxu37y).

**Leeanne (leeanne.bertrand):**

For interim testing she has created Sales Rep and Manager accounts on the staging server. The sales reps are `dtd.user1`, `dtd.user2`, through `dtd.user9`, with passwords `user1`, `user2`, through `user9`. The managers use the same format: `dtd.manager1`, `dtd.manager 2`, through `dtd.manager9`, with passwords `manager1`, `manager 2`, through `manager9`.

She wrote a space in `dtd.manager 2` and in `manager 2`. The other names in the same note have no space.

**Decision / impact:** These are the interim staging accounts for sales reps and managers, until Keycloak is in place. They follow her 18 December note that sales reps and managers can be created in the ERP for the interim. The accounts are listed on [Environments](../environments.md). This does not lock Keycloak, and it does not replace the earlier demo accounts already on that page.

**Status:** Logged 2026-12-21, about 12:15 PM PKT.

---

## 2026-12-18 — Leeanne: authentication architecture, and interim ERP users

**Thread:** residential-customer-app-review. The paste on **21 Dec 2026** shows 3 days ago. To Faisal. James Rigas, Chris Ruding, and Dustin Kemp copied. The message was sent. [Mattermost](https://chat.zitomedia.net/residential-customer-app-review/pl/4awgkd6dx3dfuphijmsc6gcsmr).

**Leeanne (leeanne.bertrand):**

Here is the authentication architecture that Dustin and I have outlined. For the interim, until Keycloak is in place, we can create the Sales Reps and Managers in the ERP system. Please confirm this is consistent with your understanding of the project.

The attached file is `DTD Authentication Overview.pdf`. The markdown copy is [DTD Authentication Overview](../dtd-authentication-overview.md).

**Decision / impact:** This is the outline she sent with Dustin. It is not locked. She asked Faisal to confirm that it matches the project. No reply is logged as sent.

The overview says a DTD user never signs in to ZiP. Keycloak holds identity and MFA. DTD PostgreSQL holds the role, the contractor, and the permissions. The DTD backend calls ZiP with one service account.

Until Keycloak is in place, she says sales reps and managers can be created in the ERP. Jim's 9 December note said the interim arrangement is coordinated with Chad, and not to build a sign-in that would later be replaced. That interim step is not confirmed here.

The overview says an admin or a manager creates the user in the DTD admin panel, and the backend then creates the Keycloak user. The working enrollment flow searches iDempiere and enrolls that person. Those two steps are not the same. This log does not pick one.

**Status:** Logged 2026-12-21, about 12:10 PM PKT. Confirmation not sent.

---

## 2026-12-20 — Dustin: Keycloak outline, and the information needed

**Thread:** residential-customer-app-review, **20 Dec 2026**. The paste shows 8:20 PM. To Faisal. The message was sent. [Mattermost](https://chat.zitomedia.net/residential-customer-app-review/pl/mxje3n3icj869d1ue5q6gc4krr).

**Dustin (Dustin Kemp):**

After reviewing the DTD web docs, he put together an outline of the proposed Keycloak integration. He also identified items and information needed from our team as the implementation moves forward.

He asked us to review the proposed approach and say if it aligns with our expectations. He also asked for the requested information so setup and integration can be coordinated.

The outline is `Zito DTD - Dedicated Server and Keycloak SSO Outline.pdf`. The markdown copy is [Authentication flow using SSO](../sso-authentication.md). Docs is the first tab. Flow is the second tab.

**Reply (draft, not sent):**

> Hi Dustin,
>
> Thanks for the outline. It fits the sign-in locked on 9 December.
>
> The dedicated server, public HTTPS with no VPN, and ZiP staying on the private network fit. The DTD backend is the only caller of ZiP. The Keycloak admin API staying off the public internet also fits. The DTD backend will call it from the private network, or from an egress address you allowlist.
>
> The dedicated realms, Authorization Code with PKCE, mandatory MFA, and local Keycloak users fit. A ZiP account is not required for this sign-in. The DTD app keeps the role, the contractor, and the permissions. Mapping the person by sub, email, given_name, and family_name is enough. The role does not need to come from Keycloak.
>
> The three clients fit. The mobile app is a public client with PKCE. The backend service client fits user creation, disabling, MFA reset, and session revocation. For the admin panel we will confirm a public SPA or a confidential client with a BFF when we send the callback URLs.
>
> Local admin accounts for Chris and Nick in Zito-DTD-Dev fit. That is how they sign in to the admin panel.
>
> On the information you asked for:
>
> 1. Server specs and routing. The host runs the DTD API, the admin panel, and PostgreSQL. Current staging uses a systemd service and a reverse proxy. We will send the OS, CPU, RAM, disk, listen ports, and runtime dependencies for the dedicated host. Current staging uses one host, with the API and the admin panel on separate paths. We can use that layout, or separate HTTPS names. Please say which you prefer.
>
> 2. Redirect URIs. We will send the exact iOS and Android callback URIs, the post-logout URI if we use one, and the admin callback URLs.
>
> 3. Tokens. sub, email, given_name, and family_name are sufficient. The current access token lasts 15 minutes. We will keep the access token short-lived. The refresh token needs to cover a field day with no signal. Refresh and offline tokens stay in the iOS Keychain and the Android Keystore. Disabling the user blocks the next online refresh.
>
> 4. Test accounts. We will send the email addresses for the test manager and the test sales rep.
>
> Thanks,
> Faisal

**Decision / impact:** The draft says Dustin's outline fits the 9 December sign-in. It is not sent, and the outline is not locked. The claims are sufficient. The access token stays short-lived. The refresh token needs to cover a field day with no signal. The host specs, the redirect URIs, the admin client type, and the test account emails are still to send. Current staging uses one host with separate paths. The draft asks Dustin which layout he prefers.

**Status:** Logged 2026-12-21, about 10:18 AM PKT. Draft reply. Not sent.

---

## 2026-12-20 — Leeanne: a manager can correct a wrong Not Interested

**Thread:** residential-customer-app-review, **20 Dec 2026 (Asia/Karachi)**. About 6:53 PM PKT. To Faisal. The message was sent. [Mattermost](https://chat.zitomedia.net/residential-customer-app-review/pl/ws1x83nc43y67razqfmen1ddra).

**Leeanne (leeanne.bertrand):**

If the rep saves Not Interested on the wrong home, having the manager fix it is acceptable.

**Decision / impact:** This answers the correction question in the 19 Dec draft. If a rep saves Not Interested on the wrong home, the manager can correct it. She did not say whether the original save stays in the history. She did not say whether the rep or the admin can also correct it.

**Assumption, 21 Dec 2026:** On the basis of her note and this chat, if Not Interested is set, a manager can change that status back to open. After that, the home is open to a sale again, and the rep can set any disposition. Her note names the wrong home and the manager. The reopen, the sale, and any disposition are the reading from this chat. This is RAID **A-07**. It is an assumption. It is not a new lock.

**Status:** Logged 2026-12-21, about 9:53 AM PKT. Assumption added about 10:00 AM PKT. The 19 Dec draft is still logged as not sent. On 21 Dec Chris said it is fine for the home to default back to open after the manager corrects a Not Interested. That later note is [2026-12-21](#2026-12-21-home-status-available-and-a-manager-correction-returns-the-home-to-open).

---

## 2026-12-19 — Leeanne: iOS testing notes on Milestone 2 and 3

**Thread:** residential-customer-app-review, **19 Dec 2026 (Asia/Karachi)**. About 1:00 AM PKT. To Faisal, Fahad copied. The message was sent. [Mattermost](https://chat.zitomedia.net/residential-customer-app-review/pl/hzrr5r9xptngfmocuypcnouemy).

**Leeanne (leeanne.bertrand):**

A couple of pointers on the iOS testing for Milestone 2 and 3.

1. On the Admin Dashboard, can Territories be added on the left panel so the user can click and review.
2. Change the name on the app from Zitto DTD to Zito DTD.
3. In the Manager role, she was unable to add a new Home.
4. In the User role, reporting a missing home, the home did not appear in her assigned territory.
5. Not Interested locks the record. What if the user inadvertently updates an incorrect record. How does this get corrected?
6. In the User role, where does she see the reported missing homes and the saved forms?
7. When a sales rep updates the status of a location, it does not appear to update the status on the same record for the Manager role, and it does not appear to sync new locations from the sales rep to the manager.

**Reply (draft, not sent):**

> Hi Leeanne,
>
> Thanks for the iOS notes on Milestone 2 and 3. Here is where each point stands, and the follow-up we can take.
>
> 1. Territories on the left panel
>
> The contractor is the organizational boundary. Every rep, every manager, and every territory lives within that contractor. The admin opens the contractor, and the territories for that contractor are there.
>
> 2. App name
>
> The name should read Zito DTD. We will correct Zitto DTD.
>
> 3. Manager, add a new home
>
> The manager screen still shows Assign New Home. That control was outside the Milestone 2 and 3 deliverable. In the locked flow, Chris and Nick add territories and homes on the admin panel, and the manager connects reps to homes that already exist. We can discuss whether that button stays. If it stays, we will make it add the home.
>
> 4. Missing home in the assigned territory
>
> Reporting a missing home sends a note for Zito to validate. The assigned territory shows the homes already on that territory. We can discuss where the rep sees the report while it is waiting.
>
> 5. Not Interested
>
> The record locks because the earlier journey treated Not Interested as a closed home. The later notes settled the name and the save. What happens after the save, and how a wrong save is corrected, stayed open.
>
> The sequence:
>
> On 3 December you sent the outcome codes. We asked which outcomes need a follow-up, and when that follow-up is due.
>
> On 9 December you kept Not Interested on the list of 15, and you dropped Do Not Contact. That note settled the names. Whether Not Interested still closes the home, and what now blocks a later visit, stayed open.
>
> On 10 December the list was locked for the build. A visit name is saved as the visit outcome. Follow Up / Go Back also takes a date and time. Gig Sale and Mega Sale start the sale. The lock covers that save. What the home does afterwards stayed open.
>
> The same night you gave the field meaning of eight names, and you said Pending is a visit outcome. The action after each name stayed for a later confirm.
>
> Follow-up to fix a wrong record. Please confirm two points.
>
> After Not Interested, does the home stay closed for a later visit and a later sale?
>
> If the rep saved Not Interested on the wrong home, who can correct it: the rep, the manager, or the admin? Should the original save stay in the history?
>
> Once those two are confirmed, we will add the correction so a mistaken update can be reopened.
>
> 6. Reported missing homes and saved forms
>
> The Milestone 2 and 3 app shows the assigned territories and the sale status. A screen for the reported missing homes, and a screen for the saved forms, sit with the later visit and sale work. We can discuss where the rep should see both.
>
> 7. Status and new locations for the manager
>
> In this milestone the manager assigns a territory to a sales rep. A manager view of the status the rep set was outside that deliverable. A new home is added by the admin. A missing-home report is a note for Zito to validate. We can discuss a manager view of the status, and of those reports.
>
> If the sales rep's own record also failed to keep the status, please tell us and we will correct that.
>
> Thanks,
> Faisal

**Decision / impact:** This is a reply to the iOS notes. It is not sent. The name Zitto DTD is a defect to correct. Assign New Home is on the manager screen and was outside the Milestone 2 and 3 deliverable. A missing-home report waits for Zito to validate it, and the assigned territory shows the homes already on that territory. Not Interested locks the home from the earlier journey. The 3 December, 9 December, and 10 December notes settled the names and the save. The action after each disposition, and the correction of a wrong Not Interested, stayed open. The reply asks Leeanne to confirm whether the home stays closed, and who can correct a wrong save. The reply says the contractor is the organizational boundary, and every rep, manager, and territory lives within it. Where missing homes and saved forms are seen, and a manager view of the rep's status, can be discussed.

**Status:** Logged 2026-12-19, about 12:31 PM PKT. Draft revised. Not sent.

---

## 2026-12-17 — Revised comparison: Novu Cloud is about the same to build

**Date:** 17 Dec 2026 (Asia/Karachi). About 6:20 PM PKT.  
**Status:** Logged. The draft note to Jim is still not sent.

The earlier panel said Novu Cloud was about 10–15% more to build. That treated the Novu wiring as extra on top of the same triggers. With Novu Cloud already up, that extra is gone, and the build lands about level.

**Revised judgment, now on the notification page.** The small service we would build is the baseline.

- **Time.** Novu Cloud is about the same. About 10% less if the phone reads its list from Novu and we skip our own inbox store. Running Novu ourselves is about 15–25% more the first time, from standing the stack up.
- **Cost of the build.** About the same for Novu Cloud, because it follows the time. About 15–25% more if we run Novu ourselves.
- **Cost of keeping it running,** at about 2,000 to 5,000 notices a month. Novu Cloud is less, because the platform is already up. Firebase and the mail sender are still in both, and this volume sits inside Novu's free allowance. The platform bill can increase as we grow. Running Novu ourselves is about two to three times the work.

**Decision / impact:** The [notification service page](../../../web-docs/index.html#/notifications) now uses this comparison. The recommendation is still the small service. It is not locked. Building waits until the sign-off, and it sits after Milestone 4 and Milestone 5. The draft to Jim stays unsent.

---

## 2026-12-17 — Recommendation on the notification service

**To:** Jim, and Fahad  
**From:** Faisal / CodesOrbit  
**Date:** 17 Dec 2026 (Asia/Karachi). Composed about 3:22 PM PKT.  
**Status:** Draft. Not sent.

**Message:**

> Hi Jim,
>
> On the shared notification service, our recommendation is to build a small service ourselves. More than one app can call it. One service holds the in-app list and sends the mobile push through Firebase. One mail sender sends the email.
>
> The five known notices, why each one exists, the count from your 30 November figures, and the Novu comparison are here:
>
> https://mrnaseer2k4-beep.github.io/zito-dtd/#/notifications
>
> Novu can send in-app, email, and mobile push. The push still goes through Firebase, and a mail sender is still required. For these notices the development effort is about the same, and Novu can take a little more. That extra is given back by the time we would not spend running Novu's infrastructure.
>
> One question: will you need AI workflows in this notification path in the near future? If you will not, Novu is more than these notices need. Each notice would take an extra network hop through Novu, and Novu Cloud adds its own bill on top of Firebase and the mail sender.
>
> Thanks,
> Faisal

**Decision / impact:** This is our recommendation. It is not locked. The detail, the volume arithmetic, and Novu's published prices are on the [notification service page](../../../web-docs/index.html#/notifications). Building waits until the sign-off, and it sits after Milestone 4 and Milestone 5.

**Status:** Logged 2026-12-17, about 3:22 PM PKT. Draft. Not sent.

---

## 2026-12-17 — Jim: shared notification service, own build or Novu

**Thread:** residential-customer-app-review, **17 Dec 2026 (Asia/Karachi)**. About 2:25 PM PKT. To Faisal and Fahad. The message was sent. [Mattermost](https://chat.zitomedia.net/residential-customer-app-review/pl/j8dz6ctqyirk5e9gbhzebs6sne).

**Jim (james.rigas):**

With respect to notifications, he believes it was left that CodesOrbit would come back with a recommended approach for a shared notification service across their applications.

Given the availability of AI coding tools, would we recommend developing our own lightweight service leveraging open-source libraries, or adopting an existing open-source platform such as Novu?

How would the two approaches compare on the build, what each can do, and what it takes to keep running?

Thanks, Jim.

**Decision / impact:** This follows the [8 Dec note](#2026-12-08-jim-shared-notification-service-across-apps). The shared service is still not locked. Jim now asks for a recommendation: a lightweight service of our own using open-source libraries, or an existing open-source platform such as Novu. He asked how the two compare on the build, what each can do, and what it takes to keep running. No recommendation is recorded yet. Notifications stay on the [handoffs page](../../../web-docs/index.html#/handoffs).

**Reply (draft, not sent):**

> Hi Jim,
>
> Thanks for keeping us on this.
>
> Notifications are on the handoffs list:
>
> https://mrnaseer2k4-beep.github.io/zito-dtd/#/handoffs
>
> We will come back with a recommendation: a lightweight service of our own using open-source libraries, or an existing open-source platform such as Novu, and how the two compare on the build, what each can do, and what it takes to keep running.
>
> Thanks,
> Faisal

**Status:** Logged 2026-12-17, about 2:49 PM PKT. Jim's message was sent. The reply is a draft and has not been sent.

---

## 2026-12-17 — Handoffs for the upcoming milestones

**To:** Jim, Leeanne, Chris, and Chad  
**From:** Faisal / CodesOrbit  
**Date:** 17 Dec 2026 (Asia/Karachi). Composed about 1:18 PM PKT.  
**Status:** Draft. Not sent.

**Message:**

> Hi Jim, Leeanne, Chris, and Chad,
>
> The next milestones are the sales draft, then the consent, the order, and the appointment. A few items sit with you before we can place that work. The list is here:
>
> https://mrnaseer2k4-beep.github.io/zito-dtd/#/handoffs
>
> - Separate server for DTD
> - SSO
> - Notifications
> - Schema for edit and delete
> - Managers through ZiP
> - Mapbox key
> - Beck contract
>
> Please tell us, on each one, when is the best time for you to deliver it. We have not set those dates. Your timing is what we will use to adjust the upcoming milestones.
>
> Thanks,
> Faisal

**Decision / impact:** This asks the client when they can deliver each handoff, so Milestones 4 and 5 can be adjusted. The names are the message. The detail stays on the [handoffs page](../../../web-docs/index.html#/handoffs). It is not a new client decision.

**Status:** Logged 2026-12-17, about 1:18 PM PKT. Draft. Not sent.

---

## 2026-12-16 — Milestone 2 and 3 client report

**From:** Faisal, **16 Dec 2026 (Asia/Karachi)**. About 6:13 PM PKT. This is not a client message.

**Decision / impact:** [Milestone 2 and 3 overview](../../../web-docs/index.html#/milestones) is the milestone 2 and 3 report Faisal will share with the client. It describes the admin panel and the mobile app as prepared on 16 Dec 2026. It is not a new client decision. The logged decisions stay as they are.

**Status:** Logged 2026-12-16, about 6:13 PM PKT. The report is the file above.

---

## 2026-12-15 — Leeanne: the app stores the ZiP package id

**Thread:** residential-customer-app-review, **15 Dec 2026 (Asia/Karachi)**. To Faisal. About 44 minutes before a paste read at 6:28 PM PKT the same day. The message was sent. [Mattermost](https://chat.zitomedia.net/residential-customer-app-review/pl/yfy35rf9s3ygufaigshp9jqu3y).

**Leeanne (leeanne.bertrand):**

The app should hold the Zito_Franch_Pkg_Rate id. That id translates to the M_Product and maps to the corresponding record in ZiP. The same holds for Eero and equipment. The admin updates these records in the app as they change.

Example:

| Zito_Franch_Pkg_Rate_ID | ZiP record | Sale label |
|---|---|---|
| 1005307 | Zito Gig Speed Internet - Discount- 1st Month Free | Gig Sale |

**Decision / impact:** This sits beside [Jim's note](#2026-12-15-jim-zip-owns-offers-and-prices) the same day. ZiP owns the offers and the prices. The app stores the id that maps to ZiP. It does not create the price. The admin keeps those ids current in the app.

This does not answer Jim's question on whether everyone agrees. That agreement stays unrecorded.

Chris agreed on 24 December 2026. He said Jim’s note and this note are not different, and that the app presents what ZiP passed along. See [Chris’s note](#2026-12-24-chris-zip-is-the-source-of-the-pricing-and-he-agrees).

**Status:** Logged 2026-12-15. The message was sent. Older drafts that were not sent stay unsent. Chris agreed on 24 December 2026.

---

## 2026-12-15 — Jim: ZiP owns offers and prices

**Thread:** residential-customer-app-review, **15 Dec 2026 (Asia/Karachi)**. To Faisal, Leeanne, and Chris. About 5 minutes before a paste read at 3:59 PM PKT the same day. The message was sent. [Mattermost](https://chat.zitomedia.net/residential-customer-app-review/pl/7b5j4o1ctjdmxfw6bwyx4t5rch).

**Jim:**

ZiP should be the authoritative source for all offers and pricing. The DTD administrative dashboard may be used to determine which of the ZiP-approved offers are available for a particular DTD campaign, but pricing should not be created or maintained independently in the DTD application. He asked whether everyone agrees.

Thanks, Jim.

**Decision / impact:** This is Jim's answer on where offers and prices come from. ZiP owns them. The admin panel selects which ZiP-approved offers a campaign can use. Prices are not created or maintained in the DTD app. A manager does not create them.

He asked whether everyone agrees. Leeanne, Chris, and Faisal are not recorded as having agreed. Leeanne's 10 Dec confirm, that the admin panel handles offer packages and a manager does not, stays as she wrote it.

Chris agreed on 24 December 2026. He said the app does not generate or hold the pricing, and that it presents what ZiP passed along. See [Chris’s note](#2026-12-24-chris-zip-is-the-source-of-the-pricing-and-he-agrees).

**Status:** Logged 2026-12-15. The message was sent. Older drafts that were not sent stay unsent. Chris agreed on 24 December 2026. Leeanne has not written a separate reply to that question.

---

## 2026-12-14 — Leeanne: Gig Sale and Mega Sale show their own promos and prices

**Thread:** residential-customer-app-review. Posted the night of 14 Dec 2026 (Asia/Karachi). The paste was read at 2:59 PM PKT on 15 Dec 2026. These messages were sent.

**Leeanne (leeanne.bertrand)**, to Faisal, about 16 hours before that paste. [Mattermost](https://chat.zitomedia.net/residential-customer-app-review/pl/ddbpixub37gz5kjus599c5xeiy).

Confirmed. Gig Sales shows Gig Speed promos and prices. Mega Sale shows Mega promos and prices. She asked Chris whether he can describe the process to flag and offer when the price quoted does not match the price on the screen.

**Chris**, to Leeanne and Faisal, about 15 hours before that paste. [Mattermost](https://chat.zitomedia.net/residential-customer-app-review/pl/db689cabupnp7rj4n8xkqjrm3y).

He is not sure he follows that scenario. The app pulls its info from ZiP, so he asks how there could be a mismatch in the offer.

**Leeanne**, to Faisal, about 15 hours before that paste. [Mattermost](https://chat.zitomedia.net/residential-customer-app-review/pl/qc1rry9qn7bu5ryyr6e6rthwmy).

The quoted price must always match what is displayed on screen. Reps should select either the Gig or Mega plan, both of which have fixed promotional pricing, and then add the required quantities of equipment (modem/ONU and/or eero).

**Decision / impact:** The confirm is locked. The sale label stays Gig Sale. She wrote Gig Sales in the first note.

- Gig Sale shows Gig Speed promos and prices.
- Mega Sale shows Mega promos and prices.
- The quoted price matches the price on the screen.
- The rep selects the Gig plan or the Mega plan. Each plan has fixed promotional pricing. The rep then adds the required quantities of equipment: modem/ONU and/or eero.

A process to flag and offer when the quoted price does not match the screen is not locked. Chris did not describe that process. Leeanne's follow-up is that the quoted price must match the screen. No flag flow is part of this confirm.

The sheet is [Dispositions](../dispositions-client.md). The sale steps are on the [client prototype sale flow](../../../web-docs/prototype-sale-flow.html#start-sale).

**Status:** Logged 2026-12-15. These three messages were sent. Older drafts that were not sent stay unsent.

---

## 2026-12-14 — Two UI sources for the review build

Fahad presented the FieldConnect mobile flow to the client. The client changed some flows and returned another UI as HTML. CodesOrbit took some flows from that HTML, merged them with the FieldConnect flow, and put that into the app as the changes sent for review.

| What | Open |
|------|------|
| Flow Fahad presented | [FieldConnect flow](../../../web-docs/fieldconnect-flow.html) · [live](https://zito-dtd-mobile-flow-e7nuo6olta-uc.a.run.app/) · library copy [fieldconnect-mobile-ui-flow.html](../client-requirements/html_walkthrough/fieldconnect-mobile-ui-flow.html) |
| HTML the client returned | [Client v6 prototype](../../../web-docs/client-v6-prototype.html) · library copy [Zito_DTD_v6_Clickable_Prototype.html](../client-requirements/html_walkthrough/Zito_DTD_v6_Clickable_Prototype.html) |

The share with James is the ~2026-11-12 entry below. The Desktop file `Zito_DTD_v6_Clickable_Prototype (1).html` could not be copied in; the stored client UI is the library file of that name.

**Status:** Logged 2026-12-14 from Faisal. Not a new client decision.

---

## 2026-12-10 — Leeanne: packages confirmed, and what the eight names mean

**Thread:** residential-customer-app-review, **10 Dec 2026 (Asia/Karachi)**. To Faisal. On the five open points. The paste is about 11:38 PM. [Mattermost](https://chat.zitomedia.net/residential-customer-app-review/pl/bcxucqyqq7g3pb9ghnjibkkoew).

**Leeanne (leeanne.bertrand):**

1. End date on the assignment: Beck responded.
2. Rep home list: Beck responded.
3. Confirmed on both.
4. Visit outcomes: Is an Active Customer, Is a Business, Has Competitor Service, Is a Home Passed/Workable Home, Is in a Contract with another provider, Is Pending Sale/Service. Sale outcomes are for Gig Speed Internet (Gig Sale) and Mega Speed Internet (Mega Sale). Pending is a visit outcome.
5. Pending is a visit outcome.

**Decision / impact:** This closes the five points in the open-questions note.

- Points 1 and 2 stand as Beck answered them the same night. The assignment end stays empty until a manager removes the rep. The daily list is the one he publishes, and the phones read it from the DTD server. She did not add a separate rule that homes with a follow-up due today must be on that list.
- Point 3 confirms both later-milestone rules. The admin panel creates offer packages. A manager does not create them. An admin can add or retire disposition names. Until then, the app uses the 15 names already composed.
- Point 4 gives the field meaning of the eight names. The action stays as already composed.
- Point 5, with the line in point 4, makes Pending a visit outcome the rep records. It means the home is pending sale or service. It is not the status a home has before a visit.

| Name | What the rep has found |
|---|---|
| Active Customer | Is an Active Customer |
| Business | Is a Business |
| Competitor | Has Competitor Service |
| Homes Passed / Workable Home | Is a Home Passed/Workable Home |
| In Contract | Is in a Contract with another provider |
| Pending | Is Pending Sale/Service. A visit outcome. |
| Gig Sale | Gig Speed Internet |
| Mega Sale | Mega Speed Internet |

The sheet is [Dispositions](../dispositions-client.md).

**Status:** Logged 2026-12-10. The five points are answered. The draft note stays unsent.

---

## 2026-12-10 — Beck: empty assignment end, and a daily list with a manifest

**Thread:** residential-customer-app-review, **10 Dec 2026 (Asia/Karachi)**. To Faisal. The paste is about 10:03 PM. Read about 11:03 PM the same night. [Mattermost](https://chat.zitomedia.net/residential-customer-app-review/pl/usu65u7893rwmnox966rfy4o5c).

**Beck:**

He can answer the two points that are on his side.

The end date of an assignment can stay empty. The app sends the assignment and he only reads it, so `effective_to` is filled when a manager removes the rep.

Pull works for the home list. He will publish one list per day for all reps, before the reps start, together with a small manifest: list date, row count, and `valid_until`. The manifest is written last, so when it is there the list is complete. The DTD server reads the list from there. The phones get it from the DTD server, so the rep's time zone stays on the app side.

**Decision / impact:** This answers the two Beck points in the open-questions note the same day.

- The assignment screen keeps a start date and no end date. `effective_to` stays empty while the rep is connected. It is filled when a manager removes the rep. The app sends that assignment. Beck reads it.
- The home list is one list per day for all reps, published before the reps start. A manifest carries the list date, the row count, and `valid_until`. The manifest is written last. Its presence means the list is complete.
- The DTD server reads that published list. Each phone reads the list from the DTD server. The rep's time zone stays in the app. He did not ask for a webhook.

Leeanne answered the remaining points the same night. See the entry above. The note itself is still unsent.

**Status:** Logged 2026-12-10. The empty end date and the pull of the daily list are in.

---

## 2026-12-10 — Open questions on the assignment date, the home list, packages, and dispositions

**Thread:** residential-customer-app-review, **10 Dec 2026 (Asia/Karachi)**. Composed about 3:38 PM. Rewritten about 4:47 PM. Not sent.

**To:** Leeanne  
**From:** Faisal / CodesOrbit  
**Date:** 10 Dec 2026 (Asia/Karachi)  
**Status:** Draft. Not sent.

**Message:**

> Hi @leeanne.bertrand,
>
> Five points are still open beside the disposition list. Please confirm each one.
>
> 1. Assignment date
>
> A manager connects a rep to a territory in the app. The date on the screen is the day that connection starts. A date of today means the rep holds the territory now. A future date means the rep holds it from that day.
>
> The screen has a start date and no end date. We believe that is the right rule. The connection stays until a manager removes it.
>
> Beck does not assign territories. His 2 Dec draft reads each assignment back with a start and an end, effective_from and effective_to. While the rep is still connected, our end date is empty. Will Beck fill in an end date on his side, or can the end stay empty until a manager removes the rep?
>
> The daily home list has its own expiry, valid_until. Beck sets that when he publishes the list. That expiry is separate from the assignment.
>
> 2. Rep home list
>
> Every assigned rep sees every home in the territory, including a home another rep has already dispositioned.
>
> Beck's 2 Dec draft is not signed. He publishes one full home list per day, before the reps start. A home that is missing from that day's list is not visited. The list leaves out current customers, homes with an open order, and homes that refused recently. Please confirm this rule.
>
> Our suggestion: that same list also includes homes whose follow-up is due today, along with the other homes to visit today. The rep works the published list. Open sale drafts sit in their own section at the top.
>
> How does the phone learn that today's list is ready? Beck can send a notice, such as a webhook, or the app can pull. We suggest a pull. This is a mobile app, and a rep's time zone can differ from the server and from other reps. The app pulls the list when it is available, through an API endpoint that takes the rep's time zone.
>
> 3. Offer packages and the disposition list
>
> In a later milestone, the admin panel creates offer packages. A manager does not create them. In that same later work, an admin can add or retire disposition names. Until then, the app uses the 15 names already composed. Please confirm both.
>
> 4. What these names mean at the door
>
> Visit outcomes: Active Customer, Business, Competitor, Homes Passed / Workable Home, In Contract, and Pending.
>
> Sale outcome: Gig Sale and Mega Sale.
>
> Please say what the rep has found at the door for each name, and whether Gig Sale and Mega Sale create any difference. This answer is optional. We need it to understand the business context and to be sure we are building the right thing.
>
> 5. Pending
>
> Pending is a visit outcome the rep chooses on purpose, or it is the status a home already has before the rep records a visit. Please say which.
>
> Thanks,
> Faisal

**Decision / impact:** Not decided. This asks Leeanne to confirm the assignment start date with no end, whether an empty end stays empty until a manager removes the rep, that Beck's daily list includes today's follow-up homes with the other homes to visit, how that list reaches the phone, who creates offer packages, the optional field meaning of eight disposition names, and whether Pending is a choice the rep makes or the status a home already has. The 10 Dec disposition lock and Chris's every-home rule stay as logged until she replies.

**Status:** Composed 2026-12-10, about 3:38 PM (Asia/Karachi). Rewritten about 4:47 PM the same day. Not sent. Leeanne answered all five points about 11:38 PM the same night. See the entry above. The draft text is unchanged.

---

## 2026-12-10 — Ask Leeanne to confirm the final dispositions and the sale flow

**Thread:** residential-customer-app-review, **10 Dec 2026 (Asia/Karachi)**. Composed about 2:13 PM. Not sent.

**To:** Leeanne  
**From:** Faisal / CodesOrbit  
**Date:** 10 Dec 2026 (Asia/Karachi)  
**Status:** Draft. Not sent.

**Message:**

> Hi @leeanne.bertrand,
>
> I have composed the final dispositions for you to lock in. Please go through these two links and confirm the disposition list and the sale flow.
>
> Disposition list:
>
> [https://mrnaseer2k4-beep.github.io/zito-dtd/#/dispositions](https://mrnaseer2k4-beep.github.io/zito-dtd/#/dispositions)
>
> Sale flow:
>
> [https://mrnaseer2k4-beep.github.io/zito-dtd/prototype-sale-flow.html](https://mrnaseer2k4-beep.github.io/zito-dtd/prototype-sale-flow.html)
>
> The list is the 15 names from your 9 Dec note. Twelve are visit dispositions. Follow Up / Go Back asks the rep for a date and time. Gig Sale and Mega Sale are the only sale labels, and those start the sale on the sale flow page.
>
> If these match what you locked, we will build to them.
>
> Thanks,
> Faisal

**Decision / impact:** Not decided. This asks Leeanne to confirm the composed list and the sale flow. The 10 Dec lock for the build stays as logged until she replies.

**Status:** Composed 2026-12-10, about 2:13 PM (Asia/Karachi). Not sent.

---

## 2026-12-10 — Disposition list and the three actions

**Thread:** residential-customer-app-review. Leeanne’s 9 Dec note, logged above, named the 15. This entry locks the action for the build. 10 Dec 2026 (Asia/Karachi).

**Decision / impact:** The client sheet is the disposition list. The action is the category. Every name in a category does that same thing.

- Visit disposition: Active Customer, Business, Competitor, Gated Community, Homes Passed / Workable Home, In Contract, Not Home, Pending, Price Concern, Talk to Spouse, Vacant, Not Interested. The app saves the name as the visit outcome. No date. No sale.
- Follow-up: Follow Up / Go Back. The app saves that name as the visit outcome. The rep picks the date and time.
- Sale label: Gig Sale and Mega Sale. The app starts the sale and saves that label on the sale. Resume sale continues a sale already saved.
- No longer used: No answer, Gated home, Interested - no time agreed, Follow up, Do not contact.

The sheet is [Dispositions](../dispositions-client.md).

**Status:** Locked 2026-12-10. The note asking Leeanne to confirm these pages is the [10 Dec confirm note](client-decisions.md#2026-12-10-ask-leeanne-to-confirm-the-final-dispositions-and-the-sale-flow). That note is not sent.

---

## 2026-12-09 — Jim: Keycloak for manager and rep sign-in

**Thread:** residential-customer-app-review, **9 Dec 2026 (Asia/Karachi)**. The paste shows 11:41 PM. Read 10 Dec. To Faisal, Fahad, and Leeanne. [Mattermost](https://chat.zitomedia.net/residential-customer-app-review/pl/8fbdjmh8n3fzfe8bx36bmhdxir).

**Jim (james.rigas):**

With respect to access security, the direction is a centralized identity and authentication architecture using Keycloak for SSO and MFA, with OIDC for applications such as the DTD app.

Managers and reps authenticate through the same process. Their roles, contractor affiliations, and application permissions are managed within the DTD app. They should not need a ZiP account solely to sign in.

DTD contractors are not expected to use a VPN or to have direct access to the internal network. The application communicates over HTTPS. The backend and ZiP remain private.

Implementation details, a Keycloak test environment, and any interim arrangement are coordinated with Chad. The aim is to avoid building a sign-in that would later be replaced.

He asked whether this is sufficient direction to move forward.

**Decision / impact:** This is the sign-in for managers and reps.

- Same sign-in for both roles: Keycloak, with SSO and MFA, and OIDC for the DTD app.
- The DTD app holds the role, the contractor affiliation, and the permissions.
- A ZiP account is not required for that sign-in.
- No VPN and no direct internal network for these users. The app uses HTTPS. The backend and ZiP stay private.
- The test environment and any interim arrangement are with Chad. Do not build a separate sign-in that would be replaced.
- Creating territories and homes stays on the admin panel, with Chris and Nick. A manager connects reps to territories and homes that already exist.

The locked page is [Locked user requirements](../locked-requirements.md).

**Status:** Logged 2026-12-10. This is the direction for manager and rep sign-in. The composed question on how Chris and Nick sign in to the dashboard stays unsent. His note says not to build a sign-in that would be replaced, and to coordinate that dashboard with Chad.

---

## 2026-12-09 — Leeanne: the 15 names, the two sale labels, and follow-up

**Thread:** residential-customer-app-review, **9 Dec 2026 (Asia/Karachi)**. On the disposition sheet, sections 1 to 3. The paste shows 10:22 PM. Read the morning of 10 Dec. To Faisal, with Noman and Uzair on copy.

**Leeanne (leeanne.bertrand):**

The 14 names in section 1, plus Not Interested, should be kept on the list. Of those 15, Gig Sale and Mega Sale are the only sales labels. Not Hime should be Not Home.

On the names already in the journey, all should be dropped except Not Interested, which stays as in the first point.

On follow-up, the outcome Follow-up requires the rep to set a follow-up. The follow-up is a date and time the representative picks.

She said most of this was addressed by Chris in a thread 6 days earlier, and asked to be told if something else is still pending. Six days before this paste is the outcome-codes thread of 3 Dec, including Chris’s notes on 3 and 4 Dec.

**Decision / impact:** This answers sections 1, 2, and 3 of the client sheet.

- The list is 15 names: the 14 received on 3 Dec, plus Not Interested.
- Gig Sale and Mega Sale are the only sales labels. She wrote Gig Sale. The name received on 3 Dec was Gig Sales.
- Not Hime is stored as Not Home. Beck’s marketing outcome is also called Not home. The app stores the knock name. It does not store his marketing outcome as the visit outcome.
- Dropped from the journey: No answer, Gated home, Interested - no time agreed, Follow up, and Do not contact.
- Not Interested stays.
- The outcome she calls Follow-up requires the rep to pick a date and time. She did not set a next-day default.
- She pointed at Chris’s earlier thread and did not restate his marketing map. That map stays as logged on 3 and 4 Dec. This paste does not lock it.

**Still open:**

1. The other 13 names are on the list and are not sales labels. She did not say they are knock statuses recorded at the door, and she did not name a list label.
2. Gig Sale or Gig Sales.
3. Which stored name is the outcome Follow-up. Follow Up / Go Back stays on the 15. The journey name Follow up is dropped.
4. She required a follow-up on that one outcome only. Chris’s 4 Dec note said the Some interest category should get the follow-up schedule. She did not say which of the 15 that covers.
5. She did not name what the rep records in place of No answer, Gated home, or Interested - no time agreed. Gated Community stays, and she did not say it keeps the access note from Gated home.
6. Do not contact is dropped. She did not say what blocks later visits. Not Interested stays, and she did not say it still blocks a later sale.
7. She said drop the journey names. She did not say whether a visit already stored under a dropped name keeps that name.
8. Resume sale, section 5, is not in this note.

**Status:** Logged 2026-12-10. Sections 1, 2, and the follow-up date-and-time rule are in. The client sheet was locked for the build the same day. See the 10 Dec entry.

---

## 2026-12-09 — Ask Leeanne to lock the open dispositions

**Thread:** residential-customer-app-review, **9 Dec 2026 (Asia/Karachi)**. On the outcome-codes thread below (2026-12-03) and Beck’s knock-status note the same day. Composed about 3:10 PM. Revised about 3:19 PM the same day to add the use cases, including the follow-up rule. Not sent.

**To:** Leeanne  
**From:** Faisal / CodesOrbit  
**Date:** 9 Dec 2026 (Asia/Karachi)  
**Status:** Draft. Not sent.

**Message:**

> Hi Leeanne,
>
> The dispositions that are still open are on one page. The Client facing tab is the one to mark:
>
> [https://mrnaseer2k4-beep.github.io/zito-dtd/#/dispositions](https://mrnaseer2k4-beep.github.io/zito-dtd/#/dispositions)
>
> Beck’s rows on that page are already settled. The app stores the knock status the rep records at the door. Hard no, Not home, Some interest, and Converted stay on his side. A sale stays its own event. Those rows do not need a new decision.
>
> Please mark the open rows so we can lock them. Each open item below includes the use case, so the mark is against what the app does today.
>
> A name can be used in one of three ways.
>
> Knock status: the rep records it for that visit. DTD stores it as the visit outcome.
>
> Sale label: a name on the sale. It is not the visit outcome.
>
> List label: a name on the home in the list. It is not a visit outcome and not a sale.
>
> For each of the 14 names, say which of those three it is. Please also confirm the spelling of "Not Hime" before we store it. That name is not Beck’s marketing "Not home".
>
> The journey still uses six names. What each one does now:
>
> No answer leaves the home open. The home stays Ready, or moves to Follow-up if a callback already exists.
>
> Gated home leaves the home open and keeps an access note. This is not the same name as Gated Community.
>
> Interested - no time agreed marks the home Interested, or Follow-up if a callback already exists.
>
> Follow up marks the home Follow-up. This is not the same name as Follow Up / Go Back.
>
> Not interested blocks a later sale. It is not on the 14.
>
> Do not contact blocks later visits and later sales. It is not on the 14.
>
> Please say keep or drop for each. A name stays until you say to drop it.
>
> Follow-up is the rep’s task in the app. It is separate from Beck’s mail timing. Today, a callback on an open visit is what moves No answer, or Interested - no time agreed, onto Follow-up. Follow up itself is the name that marks the home Follow-up. We have not locked which names must create that task, or when it is due.
>
> Please say which names require the rep to set a follow-up. When one is required, is the default the next day, or a date and time the rep picks?
>
> If one of the 14 replaces a journey name, the older name is either kept as an archive or removed. Please say which.
>
> Resume sale lets the rep continue a sale that was already saved. Please confirm that this stays the same sale, continued, and is not a knock status.
>
> A reply on this thread is enough.
>
> Thanks,
> Faisal

**Decision / impact:** Not decided. Beck’s knock-status split stays as logged. This asks Leeanne to lock the open rows on the client page: the 14 names, the six journey names, follow-up, older-name archive, and resume sale. The revision states the use case for each of those, including how a callback moves an open visit onto Follow-up, and that the rep’s follow-up is separate from Beck’s mail timing.

**Status:** Composed 2026-12-09. Revised the same day. Not sent. Leeanne replied on the sheet the same night. See the entry above.

---

## 2026-12-09 — How Chris and Nick sign in to the admin dashboard

**Thread:** residential-customer-app-review, **9 Dec 2026 (Asia/Karachi)**. Follow-up on Jim’s item 3 below, that Chris and Nick use the administrative dashboard. Composed the same afternoon. Not sent.

**Question (CodesOrbit → Jim, Leeanne, Chris, and Nick):**

> Jim’s note puts creating and editing territories, including homes, with Chris and Nick on the administrative dashboard.
>
> Please confirm how those two sign in.
>
> If Chris and Nick each have a ZiP account with an admin role, they would sign in with that account. We would expect that role to be able to list reps and managers.
>
> If they do not have a ZiP account for this, the dashboard would use its own sign-in, with no ZiP authentication for them. The rep and manager lists would then be read the way CSR already does: the server holds the credentials of a super-admin account and uses those to load the lists.
>
> Which of the two should we use?

Leeanne’s 4 Dec note said the admins are Nick and Chris, that a ZiP user is created first and then linked, and that this app does not use ZiP ERP. That note does not say whether Chris and Nick themselves sign in to the dashboard as ZiP users.

**Decision / impact:** Not decided. Jim’s rule on who edits a territory stays as logged. This only asks how Chris and Nick sign in, and how the dashboard loads the rep and manager lists.

**Status:** Composed 2026-12-09. Not sent. Jim’s 9 Dec 11:41 PM note sets Keycloak for managers and reps, and says not to build a sign-in that would be replaced. See that entry. The dashboard details stay with Chad.

---

## 2026-12-09 — Jim: who creates a territory (item 3)

**Thread:** residential-customer-app-review, **9 Dec 2026 (Asia/Karachi)**. On the four built items below (2026-12-08), item 3. [Mattermost](https://chat.zitomedia.net/residential-customer-app-review/pl/iextsxd537fb38ohaqhj6grnpy). The paste is about 2:22 PM.

**Jim (james.rigas)** to Faisal, Leeanne, Chris, and Nick:

With respect to item 3, creating and editing territories, including adding or removing homes in those territories, should be restricted to Chris and Nick through the administrative dashboard. Zito wants to keep control of the areas where contractors are authorized to operate.

A contractor manager should be able to assign and reassign that contractor’s reps to territories allocated to the contractor. The manager should not be able to modify the territories themselves.

He asked whether this adequately resolves item 3.

**Decision / impact:** This answers item 3 of the 8 Dec draft. Create and edit of a territory, and adding or removing homes in it, sit with Chris and Nick on the admin dashboard. A contractor manager assigns and reassigns that contractor’s reps onto territories already allocated to the contractor, and does not change the territory. Items 1, 2, and 4 of that draft stay open. No reply from Leeanne, Chris, or Nick is in this paste. See the [admin page](draft-ask-admin-provisioning-assignment-flow.md).

**Status:** Logged 2026-12-09. Jim’s rule on item 3 is in. He asked if it resolves the item. The other three built-item confirms stay open. How Chris and Nick sign in to that dashboard is the question above. Not sent.

---

## 2026-12-09 — Beck: store the knock status on the DTD side

**Thread:** residential-customer-app-review, **9 Dec 2026**. On the outcome-codes thread below (2026-12-03). [Mattermost](https://chat.zitomedia.net/residential-customer-app-review/pl/r9wsnxktwi8xtboswgt1ycqwqr). The paste shows 12:16 AM.

**Beck** to Faisal: Store the rep knock status outcomes on the DTD side, not the marketing outcome. The four marketing outcomes (Hard no, Not home, Some interest, Converted) are used only on his side.

**Disposition matrix**

The locked list is the [Dispositions](../dispositions-client.md) page. The R&D tab on that page is the earlier working record.

| Group | Point |
|---|---|
| Confirmed | DTD stores the rep knock status. Beck does not want those four marketing outcomes stored as the visit outcome. |
| Confirmed | Marketing outcomes used only on Beck's side: Hard no, Not home, Some interest, Converted. |
| Confirmed | A sale stays a separate event in his draft. It is not a marketing outcome and not a knock status. |
| Confirmed | 2026-11-27 color treatment stays as already logged: home list card tint and colored text; sale sheet names only. |
| Dropped from what the app records | Hard no, Not home, Some interest, and Converted, as marketing outcomes. Beck's marketing "Not home" is not the same item as Leeanne's knock name "Not Hime", which is still open. |
| Still open (waiting on Leeanne) | Her 14 names are received, not locked: Active Customer, Business, Competitor, Follow Up / Go Back, Gated Community, Gig Sales, Homes Passed / Workable Home, In Contract, Mega Sale, Not Hime, Pending, Price Concern, Talk to Spouse, Vacant. |
| Still open (waiting on Leeanne) | Mapping from older codes, follow-up timing, and which codes require a follow-up. |
| Still open (waiting on Leeanne) | Spelling of "Not Hime" before it is stored. |
| Still open (waiting on Leeanne) | The app journey still names No answer, Gated home, Interested - no time agreed, Follow up, Not interested, and Do not contact. Not interested and Do not contact are not on her 14. Do not drop them until she says so. |
| Still open (waiting on Leeanne) | Which of her 14 are knock statuses versus sale or list labels. |

**Decision / impact:** Ownership is split. The visit outcome stored in DTD is the rep knock status. Beck maps Hard no, Not home, Some interest, and Converted on his side, and those four are not stored as the visit outcome. A sale stays its own event. Leeanne's 14 names stay received, not locked. The 2026-11-27 color treatment is unchanged.

**Status:** Logged 2026-12-09. Knock status versus marketing outcome is split. Leeanne answered the list the same night. The client sheet was locked for the build on 10 Dec. See that entry.

---

## 2026-12-09 — Chris: every assigned agent sees every home

**Thread:** residential-customer-app-review, **9 Dec 2026 (Asia/Karachi)**. On the shared-territory homes thread below. Chris wrote the evening of 8 Dec 2026 (Asia/Karachi). Read on the morning of 9 Dec, the chat placed that message the evening before.

**Chris Ruding** to Faisal, Noman, Uzair, Jim, and Leeanne:

All agents assigned to a territory should see all homes available in that territory, including homes that have already been statused (touched by a different agent and dispositioned). Managers and Admins will direct the activity outside of the app.

**Faisal (sent, 9 Dec 2026)** to Leeanne and Chris: Asked them, when they have a moment, to look at the remaining questions above. Those questions are a key dependency for the current milestone, and clearing them soon helps stay on track for the deadline. This reply does not decide anything.

**Decision / impact:** This confirms the open home rule on the 2026-12-08 shared-territory screen. Every assigned rep sees every home in the territory, including homes another rep already dispositioned. Door-by-door splitting stays outside the app. Managers and admins direct that activity outside the app. The unsent homes draft to Leeanne stays unsent. The removal rule in that draft is still open. Items 1, 2, and 4 of the built-item draft stay open. Item 3 was answered later the same day by Jim. See the entry above.

**Status:** Sent reply logged. Home visibility locked. Removal rule not locked.

---

## 2026-12-08 — Jim: shared notification service across apps

**Thread:** residential-customer-app-review, **8 Dec 2026 (Asia/Karachi)**.

**Jim (james.rigas)** to Fahad and Leeanne: After further thought, he wants a **common notification service** used across all applications, rather than notification functionality only for the DTD app. That may be close to the original proposal. He wants something relatively simple that supports **in-app, push, and email**, consistent with the overall application architecture, and that reuses existing code or open-source components where it can. He asked how we would architect it, and whether the incremental development effort would be much compared with what was already proposed.

**Faisal (sent):** One approach is to see whether Zito already has a notifications solution used across its apps. That is not known yet and needs a look. Otherwise we can plan it. Because it would serve all apps, it may need a separate server with a fan-out architecture so delivery stays asynchronous and does not put load on the current servers.

**Draft follow-up to Jim (not sent):**

**To:** Jim  
**From:** Faisal / CodesOrbit  
**Date:** 8 Dec 2026 (Asia/Karachi)  
**Status:** Draft. Not sent.

**Text:**

> Hi Jim,
>
> One approach is to see whether Zito already has a notification solution used across its apps. I do not know that yet, so that is the first look.
>
> If nothing already covers this, we can plan a shared notification service for all of the apps, rather than something built only for DTD. That would be its own server, with a fan-out design, so delivery stays asynchronous and does not add load on the current app servers. It would support in-app, push, and email, and we would reuse existing code or open-source pieces where they fit.
>
> If the right path is to build that shared service from scratch for all apps, we will do that.
>
> We will come back with the approach once we have looked at what is already in place.
>
> Thanks,
> Faisal

Not sent. The reply above is what was already sent. This follow-up stays a draft.

**Decision / impact:** This follows the 7 Dec thread, where DTD notifications were not approved. Jim now wants a shared notification service across all applications (in-app, push, and email), rather than notification functionality only for DTD. The approach is **not locked**. See RAID **D-09**.

**Status:** Sent reply logged. Draft follow-up not sent. Approach not locked.

---

## 2026-12-08 — Draft ask to Leeanne and Jim: four built items may need to change (not sent)

**To:** Leeanne and Jim  
**From:** Faisal / CodesOrbit  
**Date:** 8 Dec 2026 (Asia/Karachi)  
**Status:** Draft. Not sent.

**Text:**

> Hi Leeanne and Jim,
>
> Four things we already built may need to change. Please confirm so we are on the same page.
>
> 1. Territory sharing. We built and seeded one rep holding many territories, and only one rep on a territory. Chris has since said several reps can work the same territory. The assignment screen transfers the territory from one rep to another. If shared turf is the rule, From will list every rep already on the territory, and Update will let the manager select or unselect reps. Please confirm.
>
> 2. Manager login. On 27 Nov and 30 Nov the roster was to be managed inside DTD, with ZiP used only for login. ZiP had reps only, so we created DTD manager logins, APIs, and flows. Chris has since said managers sign in the same way as reps, through ZiP. Please confirm that a manager must have a ZiP account, and that DTD only links it.
>
> 3. Who creates a territory. The manager screens let a manager create territories and homes and assign reps. The 7 Dec note says the admin panel creates and updates territories, and defines managers and users. A manager would only assign reps to a territory that already exists. Please confirm that a manager does not create or edit a territory or a home.
>
> 4. Rep home screen. The screen is one list of homes. A rep can now hold several territories. Our suggestion is to keep that list and add a territory filter at the top. It defaults to All. Choosing one territory shows only that territory’s homes. Please confirm the filter.
>
> Thanks,
> Faisal

Not sent. Jim replied on item 3 on 9 Dec 2026. See the entry above. Items 1, 2, and 4 stay open. The 8 Dec entries below still record what Chris said, and the 7 Dec entry records Fahad’s note. A separate draft the same day, also not sent, asks Leeanne to register manager accounts in ZiP.

---

## 2026-12-08 — Draft ask to Leeanne: manager accounts in ZiP (not sent)

**To:** Leeanne  
**From:** Faisal / CodesOrbit  
**Date:** 8 Dec 2026 (Asia/Karachi)  
**Status:** Draft. Not sent.

**Text:**

> Hi Leeanne, ZiP currently has sales reps only, and no manager accounts. Chris confirmed that managers sign in the same way as reps, through ZiP, and DTD only links that account. Could you register managers in ZiP under a manager role, and create several so we can test across contractors? About 6 to 7 managers, preferably on different contractors, and about 9 to 10 reps. We need that spread to test a rep on more than one territory, more than one rep on the same area, and two managers assigning inside one contractor.

The spread in that draft is the test set for the shared-territory screen below: a rep on more than one territory, more than one rep on the same area, and two managers assigning inside one contractor. See the [admin page](draft-ask-admin-provisioning-assignment-flow.md).

---

## 2026-12-08 — Draft ask to Leeanne: homes on a shared territory (not sent)

**To:** Leeanne  
**From:** Faisal / CodesOrbit  
**Date:** 8 Dec 2026 (Asia/Karachi)  
**Status:** Draft. Not sent.

On the shared-territory assignment thread below. Chris confirmed one territory can be held by more than one rep. This draft asks how the homes work in that case. It has not been sent.

**Text:**

> Hi Leeanne,
>
> Chris confirmed that one territory can be held by more than one rep. We need to confirm how the homes work in that case.
>
> When several reps share a territory, does each of them see every home, and they agree among themselves who knocks which door? There is no screen that assigns individual homes to a rep.
>
> Our suggestion: yes. Every rep on the territory sees every home. Splitting the doors stays outside the app. If a rep is removed, those homes leave their list immediately. Visits they already recorded, including ones not synced yet, stay under that rep.
>
> The manager screen today treats assignment as a transfer. It shows one rep in From, and the manager picks one other rep to move the whole territory to. That matched the old rule of one rep per territory.
>
> We will change that screen. From will list every rep already on the territory. Update opens the full rep list, and the manager selects or unselects who holds it, then saves. The territory stays shared. Homes are not reassigned one by one.
>
> Please confirm if that is right, or if you want homes assigned to a specific rep even when the territory is shared.
>
> Thanks,
> Faisal

See the [admin page](draft-ask-admin-provisioning-assignment-flow.md).

---

## 2026-12-08 — Shared territory assignment screen

**Decided in our chat** on 8 Dec 2026 (Asia/Karachi). Chris said one territory can be held by multiple reps. The old screen transferred a territory from one assigned rep to another. That no longer fits.

**New screen:**

- The From section lists every rep already assigned to that territory, with an Update button beside it.
- Update opens the full sales-rep list.
- The manager selects and unselects reps, then saves.

There is no home-by-home assignment flow. Splitting doors is outside the app.

**Home rule, confirmed 2026-12-09 (Chris):** every agent assigned to the territory sees every home in it, including homes another agent has already statused. Managers and admins direct that activity outside the app. See the 2026-12-09 entry above.

**Also open:** when a rep is removed, they lose those homes immediately, and unsynced visits stay under the rep who made them.

**Confirm ask:** the draft to Leeanne above (8 Dec 2026, not sent) still asks the removal rule. Chris closed the home rule on 2026-12-09. That draft text is unchanged and was not sent.

**Decision / impact:** The assignment screen is a shared list, not a transfer from one rep to another. See the [admin page](draft-ask-admin-provisioning-assignment-flow.md) and the user journey. Home visibility is locked (2026-12-09). The removal rule is not locked.

---

## 2026-12-08 — Chris: admin provisioning and territory assignment

**Client (Chris Ruding)** — Mattermost, about **00:30 PKT** on 8 Dec 2026 (about 11 hours before 11:30 PKT that morning). Reply on the admin provisioning / territory assignment thread:

- Contractor is the **company**, not a person. **No contractor login.**
- Managers use the **same login as reps.**
- One rep can hold **multiple territories.**
- A contractor can have **two managers**, and **both can assign.**
- Territory ownership is **not exclusive.** Areas have had **3 to 5 reps** working the same area at once. That is **rare**, but it happens.
- **First assignment** of a new territory can be done by **admin or manager** (both).
- Peer notify: “can we do a push and email?”
- **No approval** before a reassignment sticks.
- Agents must **stay assigned to the proper contractor** for invoicing and area assignment.

Chris did **not** restate Leeanne’s three points from the PDF reply (who the admins are, create the ZiP user first, no ZiP ERP use). He also did **not** choose who creates the rep.

**Decision / impact:** These points replace the 30 Nov working defaults where they differ. The old default of **one exclusive primary** rep per territory is **retired.** Peer-manager notify is **push and email** (both). A reassignment **sticks without an approval step.** Two managers under one contractor can both assign. First assignment of a new territory is admin or manager. Reps and managers share one login. The contractor record is the company and has no login. Agents stay on the proper contractor for invoicing and area assignment. The screen for a shared territory is the 2026-12-08 assignment-screen entry above. See the [admin page](draft-ask-admin-provisioning-assignment-flow.md) · RAID **D-10** / **D-13**.

**Still open — who creates the rep.** Leeanne said the manager adds and deletes reps. Faisal recommended the admin creates and updates the rep and sets the contractor, because a ZiP people list does not show the contractor, and people already in DTD under another contractor must be left off a manager’s list. Chris did not choose. This log does not pick a side.

---

## 2026-12-07 — Jim: proceed with the admin dashboard

**Thread:** [Mattermost](https://chat.zitomedia.net/residential-customer-app-review/pl/c38abz4e8pryufmn6dmjx6e8qa) — residential-customer-app-review, **7 Dec 2026 (Asia/Karachi)**. About 23 hours before 1:07 PM PKT on 8 Dec 2026.

**Fahad (faahd5388)** sent two independent change requests: an **admin panel**, and **in-app plus email notifications**. New notification types would be covered once the email and push system exists. He asked Jim and Leeanne which items to proceed with.

**Jim:**

- Basic territory reassignment was already kept when the original proposal was scaled back. He asked whether the admin panel overlaps that.
- He asked whether the notification approach can be reused by other Zito apps.
- He is comfortable reordering **M2** and **M3** if that is more efficient.

**Fahad:**

- The reassignment overlap is real. The admin panel is still needed to **create and update territories** and to **define managers and app users**.
- Notification code can be reused, but each app needs its own notification setup, because the service is tied to the app package name.
- He accepted the sequencing point.

**Jim:** Proceed with the **administrative dashboard**. He asked Leeanne how technician notifications work in the residential tech app, and whether they are push, before DTD notifications are finalized.

**Fahad:** He will start the next morning on **M3 plus the admin panel**, and he told Faisal.

**Leeanne:** The residential tech app uses **in-app notification**, not text messages. Summary attached: In App Notification.docx. Logged approach:

- ERP stores a notification per user and related work order, created automatically on an important action.
- The app shows a bell. The list is latest first, with read and unread.
- The app polls on an interval for new messages and read state.
- Opening a notification marks it read. The app shows the unread count.
- ERP keeps recent notifications, for example the last 30 days, configurable.
- Two ERP APIs: GET the list with `is_read`, POST mark as read.
- App-developer parts: screen, polling, mark-read, and unread count. ERP parts: storage, retention, and the two APIs.

**Jim:** Given the M2/M3 sequencing change, invoice M2 when appropriate.

**Fahad:** Invoice M2 now, because it is done except fetching territories from the admin panel. Keep M2 open. He asked Faisal to correct him if that is wrong. No correction from Faisal is in this thread.

**Jim:** Would matching the residential tech app simplify DTD notifications and drop any meaningful DTD function?

**Fahad:** He will analyse that with Faisal. **Notifications are not approved.**

**Decision / impact:** The administrative dashboard is **approved to proceed**. DTD notifications are **not approved**. M2 is invoiced and kept open aside from territories coming from the admin panel. The next build is **M3 plus the admin panel**. See RAID **D-10**.

**Status:** Admin dashboard approved to proceed. DTD notifications not approved. M2 invoiced and kept open aside from territories coming from the admin panel. M3 plus admin panel is the next build.

---

## 2026-12-04 — Leeanne on the admin PDF, and who creates the rep

About four days before Chris’s 8 Dec reply.

**Leeanne** (on the PDF reply):

- Admins are **Nick Wilson** and **Chris Ruding.**
- **Create the ZiP user first**, then the admin **links** that account.
- **No ZiP ERP use** in this app.
- The admin creates the **contractor** and the **manager.** The manager adds and deletes **reps and territories.**

**CodesOrbit (Faisal):** Recommended the admin creates and updates the rep and sets the contractor, because a ZiP people list does not show the contractor, and people already in DTD under another contractor must be left off a manager’s list.

**Status:** Logged. Chris answered the other questions on 2026-12-08 and did not restate Leeanne’s three admin/ZiP points. **Who creates the rep stays open.**

---

## 2026-12-03 — Final outcome codes (Leeanne)

**Client (Leeanne):** Final list of outcome codes, as requested earlier this week.

- Active Customer
- Business
- Competitor
- Follow Up / Go Back
- Gated Community
- Gig Sales
- Homes Passed / Workable Home
- In Contract
- Mega Sale
- Not Hime
- Pending
- Price Concern
- Talk to Spouse
- Vacant

**Our reply (CodesOrbit → Leeanne):** Thanks for the list. Before we lock them in, three confirms:

1. Mapping: map current codes directly onto these, and archive old codes that are no longer used?
2. Follow-up timing: for codes that need a follow-up, is the default tomorrow, or a date and time the rep chooses?
3. Follow-up triggers: confirm which of these outcomes should require a follow-up task.

A color-coding and follow-up setup was offered for her review. The color table and the proposed follow-up subset were not pasted into this log.

**Thread after that reply (2026-12-03, residential-customer-app-review).** The three app questions were not answered. The thread moved to Mautic.

- **James:** Asks Leeanne whether Not Interested and Do Not Contact should be outcome codes, because of Beck's marketing automation. Later: DTD codes must be reconciled with Mautic. The codes do not have to be identical. Three ways: map the detailed DTD codes onto the current Mautic setup, simplify the DTD codes to match Mautic, or change Mautic to hold the detailed DTD codes. He is comfortable with any of the three. Leeanne to get Chris the current Mautic outcomes from Beck.
- **Leeanne:** Does not disagree with adding those codes. Chris did not want a generic outcome. Asks Chris how to proceed. Then asks Beck for the Mautic outcomes.
- **Chris:** Will not block it. Put Not Interested back. His point: if a generic option exists, agents default to it and the specific reason is lost. Asks to see the Mautic outcomes. After Beck's list, below.
- **Beck:** Marketing uses four outcomes. Every DTD code maps to one of them, or to no outcome.
- Hard no: mail stops for 60 days, then one final offer by email if the home has an email address. The final-offer postcard has no design, so it is not sent. The 6 months without mail after that postcard has not started for any home.
- Not home: mail stops for 30 days.
- Some interest: mail stops for 30 days, and a follow-up email if the home has an email address.
- Converted: counted as a sale, mail stops for 30 days.
- No outcome: nothing changes for the home.
- No Do Not Contact outcome exists in the marketing system today.
- FieldOS "Not interested" is Hard no. No code on Leeanne's list is Hard no.

**Beck's mapping of Leeanne's list:**

| DTD code | Marketing outcome |
|---|---|
| Gig Sales, Mega Sale | Converted |
| Not Home | Not home |
| Follow Up / Go Back, Price Concern, Talk to Spouse | Some interest |
| Active Customer, Business, Competitor, Homes Passed / Workable Home, In Contract, Pending, Vacant | No outcome |
| Gated Community | New. No mapping yet |

Beck wrote **Not Home**. Leeanne's list said **Not Hime**. Updated 2026-12-09: those are not the same item. Beck's marketing "Not home" is used only on his side. The knock name on the locked list is Not Home. See the 10 Dec entry.

**Chris, after that list (latest, not confirmed by the others):**

- Gated Community, Competitor, and In Contract move to Hard no. They are specific reasons for not accepting service. Price Concern belongs in that group as well.
- Vacant maps to Not home.
- The others in Beck's mapping are correct.

**Mapping if Chris's note is the one to store (not locked):**

| Marketing outcome | DTD codes |
|---|---|
| Hard no | Gated Community, Competitor, In Contract, Price Concern |
| Not home | Not Home, Vacant |
| Some interest | Follow Up / Go Back, Talk to Spouse |
| Converted | Gig Sales, Mega Sale |
| No outcome | Active Customer, Business, Homes Passed / Workable Home, Pending |

Not Interested and Do Not Contact are still off Leeanne's list. Chris had said to put Not Interested back before he saw Beck's list. He has not repeated that after the mapping note. Do Not Contact has no Mautic outcome. Neither point is closed.

**Still open for the app (our three questions):** map current codes onto the list and archive the ones that drop; follow-up timing for the rep (tomorrow, or a date and time the rep picks); which codes create that rep follow-up. Mail timing above is the marketing system, separate from the rep's follow-up task. The color sheet was not reviewed.

**Already on record (do not treat as this list):** 2026-11-26 asked to expand dispositions to the client reference and named only Vacant and Business. 2026-11-27 locked the color treatment: home list card uses a tinted background and colored text; the sale sheet shows names only. The names in the M1 list were not written down.

**Reply on this thread (2026-12-04, residential-customer-app-review), kept from the main copy of the log:**

- **Beck:** The mapping is correct. The mapping logic stays on his side in BigQuery. The app only stores the outcome codes and sends the code with each visit. If Not Interested is on the list, he will map it to Hard no.
- **Chris:** Focus on the new app. Not Interested should be considered a hard no. Follow-ups should be scheduled rather than defaulted. The category Some interest should get the follow-up schedule.
- **Beck, to be clear:** Store the rep knock-status outcomes on the DTD side, not the marketing outcome. The four marketing outcomes (Hard no, Not home, Some interest, Converted) are used only on his side.

Those replies are logged. They do not lock Leeanne's 14 names, the spelling of "Not Hime", or the follow-up rule. The open questions are on the [Dispositions](../dispositions.md) page, Client facing tab. The R&D and decisions tab is the working record. The ask to Leeanne, with the public link, is the [2026-12-09 entry](client-decisions.md#2026-12-09-ask-leeanne-to-lock-the-open-dispositions). Not sent.

The tables above are the marketing-side mapping discussed on 2026-12-03. The app does not store those marketing outcomes as the visit outcome.

**Status:** Logged 2026-12-03. Updated 2026-12-09: Beck split ownership. Updated 2026-12-10: Leeanne kept 15 names, named Gig Sale and Mega Sale as the only sales labels, changed Not Hime to Not Home, dropped five journey names, and set the Follow-up outcome to a date and time the rep picks. See that entry. The gaps listed there stay open. Chris's marketing map is not restated in her paste.

---

## 2026-12-02 — Leeanne: please review

About six days before Chris’s 8 Dec reply.

**Leeanne:** Please review the admin provisioning and territory assignment note.

**Status:** Review note only. Jim’s 30 Nov principles were already logged. The answers came later (Leeanne about 2026-12-04, Chris on 2026-12-08).

---

## 2026-12-02 — Beck data exchange draft v0.1 (BigQuery)

**Beck (to @faisal_naseer):**

> hi @faisal_naseer , attached is the data exchange between the DTD app and BigQuery (version 0.1): the list of homes I will publish for the app, and the events I will read from it.
>
> Leeanne confirmed that I will read the events from the DTD server, so you don't need to build sending on your side.
>
> Please review it and share your comments here.

**File:** `beck/2026-12-02-dtd-data-exchange-draft-v0.1.md` (draft for discussion, not the final contract).

**What the draft says:** Beck publishes one full home list per day. A home that is not on today's list is not visited. The list leaves out customers, homes with an open order, and homes that refused recently. DTD stores visit, correction, sale, missing-home, location-matched, and assignment events. Beck reads those events from the DTD server in `sequence` order, plus a daily count. DTD does not build a sender. Updated 2026-12-09: DTD stores the rep knock status, and Beck maps the marketing outcomes on his side. Leeanne answered the names on 9 Dec at 10:22 PM. See that entry. Still open: how the list is delivered, the form of the read, and `territory_code` values. See the 2026-12-09 knock-status entry.

**Thread after that message (2026-12-03, residential-customer-app-review):**

- **James:** Besides reconciling the DTD database with BigQuery, is Beck planning a regular reconciliation between BigQuery and ZiP so orders, cancellations, and completed installations agree?
- **Beck:** Yes, that is on his side. Each sale from the app will come with its ZiP order number. The system will compare those sales with ZiP in BigQuery every day: the order, the cancellation, and the completed install. His plan for his side of the work is ready, based on the October discussion. It includes this check and a task list. He can send that plan separately.

This check is Beck's work. DTD still does not build the BigQuery-to-ZiP reconciliation. The app does need to carry the ZiP order number on each sale so his daily compare can run.

**Status:** Draft received. Comments on v0.1 not sent yet. RAID **D-01** stays open until the contract is agreed. The ZiP reconciliation is logged as Beck's daily check, not as a DTD build. Updated 2026-12-09: visit outcome ownership is split (DTD knock status, Beck marketing outcomes). The disposition list was locked for the build on 10 Dec. See that entry.

---

## 2026-12-01 — Mapbox downloadable map demo (James)

**We showed (CodesOrbit → James):** Mapbox downloadable territory map, with assigned-address **markers listed on that map**.

**Client question already on record:** ongoing Mapbox licensing and usage cost (see the 2026-11-30 entry below). No new cost question was logged from the demo itself.

**Assumption stated with the demo:** turn-by-turn navigation is handled by the phone’s **native map apps** (Google Maps or Apple Maps). The user leaves DTD. Mapbox in the app is the basemap and the markers.

**Decision / impact:** Demo delivered. Vendor confirm still open (**D-02**). Navigation assumption unchanged (**A-06**). Client summary is the first tab on the Mapbox vs Google Maps page.

---

## 2026-11-30 — James: Mapbox ongoing cost indication

**Client asked (James / Jim):**  
> can you give us an indication of the anticipated ongoing cost of using Mapbox, including any licensing and usage fees?

**CodesOrbit reply (draft / logged 2026-12-01):**

James — short indication on Mapbox ongoing cost for DTD (public list prices; re-check [mapbox.com/pricing](https://www.mapbox.com/pricing) when you open the account — rates change):

- **Model:** No separate up-front “Maps SDK license” on standard self-serve. Flutter field maps use **Maps SDKs for Mobile**, billed by **monthly active users (MAU)** — a device that opens/uses the map counts once per billing month. Current Mapbox docs: offline **basemap** region downloads on the mobile Maps SDK path are **included in that MAU billing**. Attribution / ToS still apply.
- **Published Maps SDK MAU tiers (public price list):** up to **25,000 MAUs / month — free**; then roughly **$4 / $3.20 / $2.40 per 1,000 MAUs** in the next volume bands; very large volume → contact Mapbox sales.
- **DTD year-1 scale** (your capacity baseline ~50 reps): well inside the free MAU tier, so **anticipated ongoing Maps SDK cost is essentially $0 / month** at pilot scale, as long as we stay on Maps SDK (online map + offline territory **basemap** packs) and don’t add other Mapbox products.
- **What would add cost later:** crossing the free MAU tier; extra SKUs if product adds them (**Navigation SDK**, Search, Geocoding, or web tile APIs); optional enterprise agreement.
- **Ops:** Recommend a **Zito-owned Mapbox account** with billing alerts; CodesOrbit uses restricted tokens.
- **Navigation note:** Per design, **in-app Mapbox turn-by-turn is out of scope** — DTD hands off to **Google Maps / Apple Maps** (takes the user outside the app). True offline Mapbox turn-by-turn is technically possible via Navigation SDK + routing tiles, but that is **extra effort, larger downloads, and separate metering** and is **not planned** (not feasible for current scope). See [maps R&D](../rnd/maps-google-vs-mapbox.md) · RAID **D-02** / **A-06** / **R-07**.

**Decision / impact:** Cost indication recorded for James. Vendor confirm still open (**D-02**). In-app Mapbox Navigation locked **out of scope** (external native maps apps).

---

## 2026-12-01 — Jim: admin / org principles (on provisioning ask)

**Client replied (James / Jim)** — [Mattermost](https://chat.zitomedia.net/residential-customer-app-review/pl/w5p8k1yg9jrjxr835ke89wbzco) — on the admin provisioning / territory assignment ask:

- Direction is **headed the right way**.
- **Leeanne** + **Nick** (new to the channel) to work the **detailed questions** with Faisal.
- **Guiding principles** (Nick/Leeanne should challenge if they disagree):
  1. Keep org/admin **as simple as possible**.
  2. **Contractor managers** manage their **own reps + territory assignments** without routine Zito intervention.
  3. **Zito** retains **full visibility + admin control** across all contractors / reps / territories / sales.
  4. **Maintain history** of territory assignments **and sales** on reassignment.
  5. **Minimize duplicate data entry** / unnecessary admin work.
  6. **Admin functionality needed to operate DTD must be available before production.**
- Wants these answered **quickly** so architecture / development are not blocked.

**Status:** **Principles accepted** (Jim). Detailed answers are logged on 2026-12-04 and 2026-12-08. **Who creates the rep** is still open. Admin-before-production **tightens D-10** timing (not “any later milestone”).

**Decision / impact:** Treat Jim’s six principles as the working org/admin bar. M2 can still **seed** for app flows (**D-07**), but **production** requires the light DTD admin surface that ops need (**D-10**). Faisal drives detailed Qs with Leeanne/Nick. See [draft ask](draft-ask-admin-provisioning-assignment-flow.md) · RAID **D-10**.

---

## 2026-11-30 — Draft ask: admin provisioning + territory assignment rules

**We prepared (CodesOrbit → Leeanne / Jim):** Conversational use-case message — how Admin (later) provisions contractors / managers / reps; how managers assign territories (multi-territory, multi-manager, contractor boundary); clarify **seed for current milestone**, **functional admin panel = later milestone**.

**Updated:** App users = **reps** + **contractor managers**; **contractor** = org only. **ZiP = auth/login only for DTD** (no ZiP ERP functions for DTD reps in-app). Cross-contractor isolation treated as understood (not re-asked). Concurrent managers: soft warning + **notify other manager(s)** that XYZ reassigned; asks for email vs in-app/push and optional **approval**. See [draft-ask-admin-provisioning-assignment-flow](draft-ask-admin-provisioning-assignment-flow.md).

**Status:** Ask sent / Jim replied 2026-12-01 — principles OK. Detailed answers are in the 2026-12-08 entry. **Who creates the rep** is still open.

**Decision / impact:** M2 seed (**D-07**) continues; ZiP-auth-only for DTD; peer-manager notify (**D-13**). Admin timing now **before production** per Jim principles (**D-10** tightened). Related: RAID **D-09** / **D-10** / **D-12** / **D-13** · org-control-hierarchy · manager-reps R&D.

---

## 2026-11-30 — Jim: DTD roster ownership + basic push (D-09)

**Client (James / Jim):** Agrees with **Leeanne** that contractor manager ↔ reps ↔ territories/addresses are **owned and managed in DTD** (ZiP stays login / ERP access only). Wants **basic push notifications** for: **new assignments**, **reassignments**, and **follow-up reminders**. Asks whether push should land in **M2 vs a later milestone**.

**CodesOrbit plan:** ~**2-day** Flutter + backend **spike** (device registration, send path, triggers for the three event types) + **1 day** testing. **Milestone (M2 vs later) decided after the spike**, once effort and risks are clearer.

**Status:** Client replied on scope preference; milestone open pending spike. Roster ownership confirmed by Jim (aligns with Leeanne 2026-11-27).

**Decision / impact:** Basic push is in product interest for the three event types above. Do **not** commit push into M2 exit until spike completes. See RAID **D-09**. Related roster: [manager-reps-territory-access](/cursor/stores/self/docs/DTD/rnd/manager-reps-territory-access.md).

---

## 2026-11-30 — Concurrent manager reassignment + offline conflicts (D-13)

**We asked (Leeanne):** How should DTD handle **concurrent manager reassignment** when a rep may be **offline** with a prior assignment snapshot (e.g. two managers acting close together, rapid reassigns, or offline lag before the next sync)?

**CodesOrbit suggestion:** Treat **manager critical ops** (territory / address **reassignment**) as **online-only**. Reps keep their **offline assignment snapshot** until the next successful sync pulls the updated assignment — no offline reassignment writes.

**Client replied (James / Jim):** Agrees — **manager reassignment is online-only**. Prefers a **warning** when another manager already changed the assignment, **if easy** to implement. On reconnect, **notify reps** if their territory changed while they were offline. **Preserve offline visit / sales** (do not drop local visit/sale work when the assignment snapshot updates).

**Status:** Decided.

**Decision / impact:** Manager critical reassignment stays **online-only**. Soft preference: concurrent-manager **stale-write warning** when cheap. **After a reassignment completes**, notify the **other manager(s)** under the same contractor that Manager **XYZ** reassigned an already-assigned rep/territory. **Updated 2026-12-08 (Chris):** that notice is **push and email**, and there is **no approval** before the reassignment sticks. Territory ownership is **not** exclusive (see the 2026-12-08 entry). See [draft ask](draft-ask-admin-provisioning-assignment-flow.md). Reps keep offline assignment snapshot until sync; on reconnect, notify if territory changed; **preserve offline visit/sales** across that sync. See RAID **D-13**. Related: [manager-reps-territory-access](/cursor/stores/self/docs/DTD/rnd/manager-reps-territory-access.md).

---

## 2026-11-30 — OpenTelemetry on DTD backend (production planning)

**We (CodesOrbit → client R&D):** FYI for **production** planning — CodesOrbit intends **OpenTelemetry** instrumentation on the DTD backend (traces/metrics for ops visibility in production). **Production-intent / decision-table only — not staging now.** **PII excluded** from OTel telemetry (no personal data in spans/metrics/attributes). Logged here for production planning. Not a product feature ask. Client may R&D and reply on sink / retention / egress, or skip; no blocker for staging work.

**Status:** Logged in decision table for production planning only; OTel **not** on staging now. **PII excluded** from telemetry. Awaiting optional client reply on sink / retention / egress (or skip).

**Decision / impact:** OTel = **production-intent / decision-table only** — **not** a staging build or prerequisite. **PII excluded** from OTel telemetry. See RAID **D-11**.

---

## 2026-11-30 — Capacity planning volumes (year-1)

**We asked (capacity sizing):** Approximate volumes so we can size sync / load assumptions:
- Active sales **reps** (year-1)
- Active **managers**
- Typical **sync patterns** (how often / how much data per session or day)
- **Contractor** count (active)
- Geography / time zones (map + sync planning)

**Client replied (James / Jim, 2026-11-30)** — [Mattermost](https://chat.zitomedia.net/residential-customer-app-review/pl/c57ckiwheirq7e4e1brbeuoose) — initial planning assumptions; asked Leeanne to supplement/modify:

| Assumption | Jim figure |
|------------|------------|
| Employment model | All DTD reps work through **contractors** (not Zito employees) |
| Active reps (year-1) | ~**50** |
| Peak concurrent reps | **10–15** (certainly ≤**20**) |
| Contractor managers | ~**3–5** |
| Home visits / rep / day | ~**30–40** |
| Sales / rep / day | ~**2–5** |
| Geography / time zones | Potential activity across **all four continental US** time zones |
| Peak field hours | **3 PM–8 PM local** |
| Offline / sync | Rural markets: reps may work **offline several hours**; **multiple reps may reconnect and sync around the same time** |
| Growth | Volumes modest now; design so the app can **accommodate significant growth** without substantial rework |

**Status:** Volumes / sync-shape reply received from Jim (**D-12** partially closed). Awaiting optional **Leeanne** supplement/modify. Still open for architecture: audit **retention** / history **access patterns** (event-bus hold).

**Decision / impact:** Use Jim’s table as year-1 planning baseline for sync timing, field-hour windows, Mapbox geography risk, and RAID load assumptions. Plan for **sync storms** after multi-hour offline. Keep **UTC** server/cron; treat multi-TZ as **field local peak**, not multi-region deploy yet — see [timezone-sync-cron-planning](/cursor/stores/self/docs/DTD/rnd/timezone-sync-cron-planning.md). Event-bus / `critical-history` delivery still not locked until retention/access guidance (or CodesOrbit picks on modest QPS + growth note) — see [critical-history-broker](/cursor/stores/self/docs/DTD/rnd/critical-history-broker.md) · RAID **D-12**.

---

## 2026-11-27 — Post go-live roster maintenance (admin vs seed)

**We confirmed (CodesOrbit → client):** Understanding of the prior decision — **DTD** owns contractor managers / reps / territories; **ZiP** = login / ERP access only; a manager sees only that contractor’s reps.

**We asked:** After go-live, how should joiners / leavers / contractor membership be maintained?
- **Option A** — light admin dashboard (capabilities TBD)
- **Option B** — manual seeding / ops

Prefer which? If **A**, which capabilities in first release?

**Client replied (James / Jim):** Favors **Option A**. Goal: manage contractors / managers / reps / assignments without CodesOrbit or internal tech for routine changes. Simple admin: add / modify / deactivate contractors & users; contractor membership; link ZiP accounts; territory assignments. On deactivate, preserve historical visit / sales. Leeanne + Faisal to define admin permissions and which milestone.

**Status:** Decided.

**Decision / impact:** Post go-live roster maintenance = **light DTD admin (Option A)**, not ongoing manual seed/ops. First-release admin surface covers contractor/user CRUD (incl. deactivate with history retained), membership, ZiP account link, and territory assignments. **Updated 2026-12-01 (Jim):** admin needed to operate DTD must land **before production**; Leeanne + Nick work detailed Qs with Faisal. M2 can still use seed (**D-07**) for field-app flows until that admin lands. See [org-control-hierarchy](/cursor/stores/self/docs/DTD/rnd/org-control-hierarchy.md) · [manager-reps-territory-access](/cursor/stores/self/docs/DTD/rnd/manager-reps-territory-access.md). RAID **D-10**.

---

## 2026-11-27 — Manager reps / territories roster

**We asked:** For M2 manager reassignment — can ZiP list **reps under a manager’s contractor** and related **territories**? CodesOrbit posture at ask time: DTD keeps a **roster copy refreshed from ZiP** (not a permanent parallel people master), and we needed confirmation of **change cadence** (refresh interval / joiner–mover–leaver lag) if a live list API was unavailable.

**Client replied (2026-11-27):** In reviewing project scope, they believe this needs to be managed **inside the DTD application**. ZiP only manages the “sales reps” access to the ERP systems data requirements.

**Client confirmed (James / Jim, 2026-11-30):** Agrees with Leeanne — roster ownership stays in **DTD**; ZiP stays login + ERP access only.

**Status:** Decided (Leeanne + Jim aligned).

**Decision / impact:** Contractor manager ↔ reps ↔ territories/addresses (and reassignment) are **owned and managed in DTD**, not provisioned or listed from ZiP as org structure. ZiP role remains **identity/login + ERP data access** for sales reps — not the DTD team/territory roster. Close the “ask Ahmad if ZiP can list reps under contractor” path for M2 org structure; DTD builds and maintains that roster in its own store. Login still ties users to ZiP `AD_User` for auth. See R&D [manager-reps-territory-access](/cursor/stores/self/docs/DTD/rnd/manager-reps-territory-access.md). RAID **D-03** / **D-07** / **R-03** / **A-01** updated to match.

---

## 2026-11-27 — Device / push notifications scope (ask to Leeanne) — **D-09**

**We asked (Leeanne):** Are **device / push notifications** in scope for DTD (e.g. assignment, reassignment, and related events)? If yes, which **milestone** should they land in?

**Client replied (Jim / James, 2026-11-30):** Basic push is useful for **new assignments**, **reassignments**, and **scheduled customer follow-up reminders**. Asks whether that should land in **M2** or a later milestone.

**CodesOrbit plan:** ~**2-day** spike (app FE + backend) + **1 day** testing to assess M2 fit; **milestone decision after the spike**.

**Status:** Client replied — CodesOrbit adding **2-day spike** (FE+BE) + **1 day testing** to assess M2 fit; milestone decision after spike.

**Decision / impact:** Useful event set is scoped (new assignments / reassignments / scheduled customer follow-up reminders). Full channel build not committed to M2 until the spike reports fit. See RAID **D-09** · [M2 sprint spike](/cursor/stores/self/docs/DTD/sprints/m2/sprint-2026-11-30-m2-territories.md#spike-push-notifications-d-09) · [parallel plan](/cursor/stores/self/docs/DTD/sprints/m2/parallel-two-week-plan.md#11-spike-push-notifications-d-09).

---

## 2026-11-27 — M2 Manager role on staging (ask to Leeanne)

**We asked (Leeanne):** Staging **M2 Manager** DTD role + test username/password so CodesOrbit can exercise manager reassignment (authz, history/audit, contractor boundary) on staging.

**Status:** Ask logged; awaiting staging user/role + credentials (send privately, same pattern as prior DTD test user).

**Decision / impact:** Manager reassignment QA/demo depends on this account. Do not store passwords in Project docs. See RAID **D-08**.

---

## 2026-11-27 — Disposition list + colors (Leeanne CR)

**Client (Leeanne CR):** Disposition list with colors on the home list card — tinted background + colored text. Sale sheet: names only; no color marks.

**Our delivery:** CodesOrbit implemented in M1 deliverables (walkthrough / Flutter journey).

**Decision / impact:** Home list cards show disposition with tint background + colored text. Sale sheet shows disposition/sale names only without color marks. Locked for M1 UX; contrast/outdoor readability and remaining role flows still follow earlier walkthrough notes.

---

## 2026-11-26 — Milestone 1 Foundation

**Client:** M1 (Weeks 1–2) — platform + integration proof: backend foundation, DTD schema, ZiP routes, Beck contracts, Flutter shell, auth, clickable journey (mock OK). Exit: login, contractor boundaries, ZiP routes known, Beck agreed, no critical foundation defects.

**Our reply:** Captured as delivery baseline; Flutter walkthrough already provided by team.

**Decision / impact:** M1 Flutter journey is walkthrough/mock, not full offline.

---

## 2026-11-26 — Walkthrough review feedback

**Client:** Liked agent flow and missing-home serviceability. Asks: expand dispositions (Vacant, Business + full reference); button contrast/size for outdoors; offline demo controls not found; serviceability follow-through flag + sale linked to original rep; looking forward to Zito/vendor manager views and reporting; “static data” = sample walkthrough data.

**Our reply:** Thank + accept dispositions/contrast/serviceability. Clarify M1 is clickable walkthrough; synced-items is a visual stub; real offline later after backend foundation + sync contracts. Role-flow docs per user role for approval before deeper build. Future demos label mocked vs live. (No offline walkthrough call — not built yet.)

**Decision / impact:** Do not present walkthrough as functional offline. Expand dispositions. Improve outdoor button readability. Manager views + reporting later. Role-flow approval before remaining roles / offline-sync depth. Client-facing copy says “backend” not Nest.

---

## 2026-11-26 — Map / Firebase access

**Client (ask to Leeanne):** Map in design — preferred map service? If Google Maps, create Firebase project (+ Google Cloud) and grant `codesorbitdevelopers@gmail.com` Admin/Editor.

**Decision / impact:** Map provider and GCP/Firebase ownership TBD until client responds.

---

## 2026-11-26 — Initial DTD requirement docs filed

**Client:** Provided initial DTD requirements packages:
- High Level Requirements v19
- Project Overview v6

**Filed:** [client-requirements](/cursor/stores/self/docs/DTD/client-requirements/) as `DTD_Sales_Application_High_Level_Requirements_v19.docx`, `DTD_Sales_Application_Project_Overview_v6.docx`.

---

## 2026-11-26 — Milestone / planning doc (boss → client)

**Source:** CodesOrbit planning/milestone document sent to client: `Zito_DTD_Minimal_Clarifications_Final_review.pdf`.

**Status:** Team reports Milestone 1 nearly done; chat + decisions on top of this doc to follow.

**Filed:** [Zito_DTD_Minimal_Clarifications_Final_review.pdf](/cursor/stores/self/docs/DTD/client-requirements/Zito_DTD_Minimal_Clarifications_Final_review.pdf)

---

## 2026-11-17 — M1 Flutter UI prototype update (CodesOrbit → client)

**Thread:** [Mattermost](https://chat.zitomedia.net/residential-customer-app-review/pl/1bu7b5ce5by7jny3qi9xrefr6c) — @faisal_naseer → @leeanne.bertrand

**We said:** M1 Flutter UI prototype for sales-rep journey done (role selection, login, shell: Homes/Map/Follow-ups/More, visit outcomes, new-sale stepper, missing-home / customer-request / sync sheets, offline/manager demo controls). Static/demo data only; no live APIs. QA verifying; demo after QA. Backend/API M1 still in progress.

**Impact:** Client expectations set: UI prototype ≠ live backend.

---

## ~2026-11-25 — M1 build shared + client review + our replies

**We shared:** Interactive build https://ioair.link/y3kmgv after QA; same static-data scope reminder. [post](https://chat.zitomedia.net/residential-customer-app-review/pl/imubujb3mpbntdw4ggdmwy44ky) (Leeanne feedback).

**Client (Leeanne):** Agent flow clear; liked missing-home serviceability. Notes: expand dispositions (Vacant, Business + full reference); button contrast/size outdoors; offline demo controls not found; serviceability follow-through flag + sale→original rep/invoicing; wants Zito/vendor manager views + reporting; static data = sample walkthrough data.

**We replied:** Offline/sync = M1 walkthrough stub, not functional offline; real offline later after backend foundation + sync contracts; role-flow docs for approval before deepening; demos will label mock vs live. [offline reply](https://chat.zitomedia.net/residential-customer-app-review/pl/7gpc46mod7fh8b8z6moasbygho). Accepted dispositions, contrast, serviceability follow-through, manager/reporting next. [product replies](https://chat.zitomedia.net/residential-customer-app-review/pl/grcsaycchpndppb7ihmuykhbkw).

**Internal:** @faisal_naseer → @uzairaziz: review Leeanne recommendations and meet to align. [post](https://chat.zitomedia.net/residential-customer-app-review/pl/5hq7siccyt8uirccaxoh9i7aso)

**Decisions locked:** Expand dispositions to client reference; outdoor readability pass; no claim of working offline in M1; role-flow docs before remaining roles/offline depth; manager views + reporting later; sale attribution to original rep for invoicing.

---

## ~2026-11-05 — Minimal clarifications on development plan (James)

**Thread:** [Mattermost](https://chat.zitomedia.net/residential-customer-app-review/pl/ijbm58jqjiffu89tsp4x3wdaky) — @james.rigas → @faahd5388 (Fahad)

**Client:** Development plan looks good overall. Attached copy with three small clarifications (highlighted blue), focused on sales-rep ease of use; meant to stay within reduced first-release scope without meaningful extra effort. Asked CodesOrbit to review for concerns and confirm scope including QA and the previously discussed installation rescheduling functionality.

**Doc:** [Zito_DTD_Minimal_Clarifications_Final_review.pdf](/cursor/stores/self/docs/DTD/client-requirements/Zito_DTD_Minimal_Clarifications_Final_review.pdf)

**Stakeholders:** See [stakeholders](/cursor/stores/self/docs/DTD/stakeholders.md).

---

## ~2026-11-05 — Fahad accepts James clarifications

**Reply to James** (@faahd5388): All three clarifications acceptable.
- M1: include actual DTD rep in clickable-journey review; validate routine visit/sale = minimal taps/typing/duplicate entry.
- M3: keep simple missing-address exception (address, GPS if available, brief note) → Zito validation exception only; not authoritative location / no new approval module.
- M5: consent/confirmation reuses existing approved forms & delivery; Zito provides forms + confirms delivery process at interface validation. No separate DMS.
- No meaningful extra effort; within agreed scope.
- **Confirmed in-scope:** Flutter, backend + ZiP/iDempiere, QA/regression, DevOps/deploy, minimal territory reassignment, installation booking + agreed minimal rescheduling, the three clarifications. Rescheduling included whether reuse ZiP or narrow Java/OSGi from validation.

---

## ~2026-11-12 — Updated UI flow + actor flows doc; James prototype note

**We shared:** UI flow https://zito-dtd-mobile-flow-e7nuo6olta-uc.a.run.app/ and `Zito_DTD_Development_Milestone_Task_Plan_and_Actor_Flows.pdf` (@faisal_naseer @james.rigas).

**James:** Clickable prototype useful. Client iterating designs with ChatGPT/Claude for rep simplicity + offline; reviewing with sales/tech; will consolidate feedback.

---

## 2026-11-24 (week of) — DTD login decision + maps follow-up

**We asked:** Does DTD mobile login use same ZiP/iDempiere users? Same AD_User as CSR/BP reps? How is DTD role/contractor/assignments determined? Pilot usernames?

**Leeanne:** Will review with Chad. Then confirmed for DTD app login:
1. Username / password
2. App needs user’s **DTD Role** — she will create new DTD Role on staging
3. New DTD test username/password — details sent privately to Uzair (and later to Faisal)

**We confirmed:** Username/password pattern same as Zito CSR (@james @leeanne).

**Maps:** We asked Leeanne preferred map service / Google Maps + Firebase Admin for `codesorbitdevelopers@gmail.com`.

**James:** Before settling on Google Maps, wants Google Maps vs Mapbox comparison for DTD: rep UX, rural accuracy/completeness, offline (auto-download territories / work without cellular), development effort/complexity, and ongoing commercial considerations (assess without logging fee amounts here). Believes Mapbox may be stronger offline; wants CodesOrbit assessment + recommendation.

**We replied:** Will document the comparison.

**Decision / impact so far:** Auth path = ZiP-style username/password + DTD Role on staging; test creds with client. Map provider **open** pending Mapbox vs Google evaluation.

---

## 2026-11-25 — Auth approach (internal) + Nest auth backend

**Decision:** OIDC not yet implemented by client. Flutter app authenticates via **Zito portal APIs** only (CSR-style), not OIDC for now.

**Noman Zahid (internal):** NestJS auth backend under `dtd-sales-app-flutter/backend` on branch `backend`, CSR login pattern: OSGi credentials → role/context selection → JWT. Endpoints: login, select context, refresh, me, logout, health. Postman collection attached with examples.
[Mattermost](https://mattermost.codesorbit.com/codesorbit/pl/5u1zx9f7f3bq3minozas6bs67e)

---

## 2026-11-26 — Staging deploy for Flutter auth integration

**Plan today:** Deploy Nest auth backend to staging. Ahmad Imran owns staging deploy/work so Flutter can integrate against it (Zito portal API login pattern).

---

## 2026-11-26 — Ahmad Imran staging deploy (DTD Sales API)

**Team:** Ahmad Imran — NestJS DTD Sales API from `dtd-sales-app-flutter` (`backend/` branch) on staging (systemd + Apache reverse proxy, CSR-style).

**Base URL:** `http://zipsand-csr-staging-base.zito.media/dtd-api`

**Health:** `http://zipsand-csr-staging-base.zito.media/dtd-api/health`

**Impact:** Flutter points at this base; auth integration next (Uzair). Client-facing docs say “backend” not Nest.

**Mattermost:** [post ~12:27 Asia/Karachi](https://mattermost.codesorbit.com/codesorbit/pl/c1ftxukxhty3mg8zs3ow71jyde)

**Ops:** See [environments](/cursor/stores/self/docs/DTD/environments.md).

---

## Clarifications index

Plan markers `ZITO CLARIFICATION` (Ease of Use / Missing Locations / Customer Documents) and Fahad acceptances: [zito-clarifications](/cursor/stores/self/docs/DTD/zito-clarifications.md).

**Ease of Use:** Closed — M1. Walkthrough reviewed; client no blocking UX issues; CodesOrbit confirms.

---

## 2026-11-26 — Beck contract ask sent

**We (@faisal_naseer):** Asked Leeanne for versioned Beck ↔ DTD schemas (inbound campaign/eligibility/suppression; outbound visit/sale; `dtd_request_id`; retry/delivery). Sample payloads welcome.
[Mattermost](https://chat.zitomedia.net/residential-customer-app-review/pl/wgbj6tw4dinqfpw3496yb7a96r)

**Status:** Draft v0.1 received 2026-12-02. See the entry above. Not the final contract.

---

## 2026-11-26 — DTD Postgres not in use yet

**Internal (developer):** No DTD DB yet. Auth uses Zito APIs only (Nest wraps portal credentials → JWT). M1-B02 schema/migrations still outstanding for later foundation work.
