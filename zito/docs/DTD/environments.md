# DTD — Environments

Staging URLs and deploy notes for the DTD Sales API (field app backend). Client-facing copy says “backend” not Nest.

**Related:** [architecture / data ownership](architecture-data-ownership.md) · [client-decisions](chats/client-decisions.md) · [RAID I-03](raid/raid-log.md)

---

## Network access

**Status:** Current. Recorded from Faisal, about 6:06 PM PKT on 16 Dec 2026. This is a project constraint. It is not a client message.

The DTD APIs and the admin panel are currently restricted to the internal DTD network. A tester outside this network, or without explicit network access, cannot use the app. This limitation will be resolved once public network configurations are finalized.

This does not change who may sign in. The sign-in direction stays [Jim's 9 Dec note](chats/client-decisions.md#2026-12-09-jim-keycloak-for-manager-and-rep-sign-in): contractors are not expected to use a VPN or the internal network, and the app uses HTTPS. The outline and the working sign-in steps are [Authentication flow using SSO](sso-authentication.md).

## Staging

| | |
|--|--|
| **Base URL** | `http://zipsand-csr-staging-base.zito.media/dtd-api` |
| **Health** | `http://zipsand-csr-staging-base.zito.media/dtd-api/health` |

**Setup:** Same pattern as the CSR API — systemd service + Apache reverse proxy.

**Repo:** [dtd-sales-app-flutter](https://github.com/zitomedia-corp/dtd-sales-app-flutter).

**Deployed branch:** `staging`. This is the branch that runs the APIs and the admin panel.

**Flutter:** The staging app uses the Base URL above.

**Observability:** OpenTelemetry is **production-intent / decision-table only** — **not** on staging now. **PII excluded** from OTel telemetry. See [client-decisions](chats/client-decisions.md) (2026-11-30 OTel) · RAID **D-11**.

**Mattermost:** [staging deploy note](https://mattermost.codesorbit.com/codesorbit/pl/c1ftxukxhty3mg8zs3ow71jyde)

## Code merge

Work does not deploy from the feature branches. Open a pull request into `staging`.

| Work | Branch | Pull request |
|------|--------|----------------|
| Backend | [`backend`](https://github.com/zitomedia-corp/dtd-sales-app-flutter/tree/backend) | Into [`staging`](https://github.com/zitomedia-corp/dtd-sales-app-flutter/tree/staging) |
| Flutter app | [`dev-flutter`](https://github.com/zitomedia-corp/dtd-sales-app-flutter/tree/dev-flutter) | Into [`staging`](https://github.com/zitomedia-corp/dtd-sales-app-flutter/tree/staging) |

Recorded 2026-12-14. Both pull requests into `staging` were open then.

## Admin panel (staging)

| | |
|--|--|
| **Panel** | https://zipsand-csr-staging-base.zito.media/dtd-admin |

What an admin can do there:

- Create a contractor
- Invite or add a manager under that contractor
- Search and assign sales reps to the contractor
- Create territories and homes
- Assign one or more sales reps to a territory
- View dashboard stats, overall or filtered by contractor
- Update their own admin email and password from Account

**DTD Admin (staging)**

- `chris@zito.local` / `Password123!`
- `nick@zito.local` / `Password123!`

**DTD app login (staging)**

- Username: `dtd.sales`
- Password: `WohTwPQ1bg`
- Role: Residential CSR DTD Sales Team

**Manager (staging)**

- Email: `manager.demo@example.com`
- Password: `Password123!`

**Sales rep app (staging):** any sales rep already assigned in admin signs in with their real username and the shared password `Password123!`.

**Interim sales rep and manager accounts (staging)**

Leeanne created these on about 19 December 2026 for interim testing, until Keycloak is in place. The log is [Client decisions](chats/client-decisions.md#2026-12-19-leeanne-interim-sales-rep-and-manager-accounts-on-staging).

| Role | Username | Password |
|---|---|---|
| Sales rep | `dtd.user1` through `dtd.user9` | `user1` through `user9` |
| Manager | `dtd.manager1` through `dtd.manager9` | `manager1` through `manager9` |

She wrote a space in `dtd.manager 2` and in `manager 2`. The other names in that note have no space.
