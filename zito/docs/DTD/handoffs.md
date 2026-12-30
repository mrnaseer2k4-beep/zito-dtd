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

The outline is on the Docs tab of [Authentication flow using SSO](sso-authentication.md). The working enrollment and login steps are on the Flow tab.

**What we need.**

- A Keycloak test realm for DTD.
- The client settings the app and the admin panel will use.
- One test manager and one test rep.
- How Chris and Nick sign in to the admin panel.
- The SSO information for the full launch, and when that full launch is.

**When is the best time for you to deliver this?**

**From:** Chad.

## Notifications

On 7 December, DTD notifications were not approved. On 8 December Jim asked for a common notification service used across all applications, with in-app, push, and email. The approach is not locked. On 20 December Jim said Zito is considering self-hosted Novu Community Edition, and he asked Dustin about hosting, securing, and maintaining it. That note is not a lock. Leeanne described the residential tech app as an in-app bell, not text messages. Chris asked that the other managers hear about a reassignment by push and email, and that the change stands with no approval.

**Please sign off on one.**

1. A separate notification server for all Zito apps. It covers in-app, push, and email. DTD is the first app that sends into it. If Zito already has a service the other apps use, DTD uses that.
2. Notifications integrated only on the DTD server.

Text messages stay out. Building these notices waits until you sign off. That build sits after Milestone 4 and Milestone 5.

**When is the best time for you to deliver this?**

The recommendation, the known notices, and the count are on the [notification service](../../../web-docs/index.html#/notifications) page. They are not part of this handoff list.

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
