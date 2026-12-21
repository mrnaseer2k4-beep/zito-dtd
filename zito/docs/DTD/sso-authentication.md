# Authentication flow using SSO

**Date:** 21 December 2026  
**Status:** Dustin Kemp's outline, received 20 December 2026. A draft reply says the outline fits the 9 December sign-in. The draft is not sent, and the outline is not locked.

Jim locked the direction on 9 December. Managers and reps sign in the same way, through Keycloak, with SSO and MFA, over OIDC. The DTD app holds the role, the contractor, and the permissions. A ZiP account is not required for that sign-in. The log is [Client decisions](chats/client-decisions.md#2026-12-09-jim-keycloak-for-manager-and-rep-sign-in).

Dustin's outline is the proposed setup for that sign-in, and for the dedicated DTD server. The source is `Zito DTD - Dedicated Server and Keycloak SSO Outline.pdf`. His message is [Client decisions](chats/client-decisions.md#2026-12-20-dustin-keycloak-outline-and-the-information-needed).

## Dedicated DTD server

- **Host isolation.** Zito will provision a separate server or VM for DTD.
- **Public ingress, with no VPN.** The DTD API and the DTD admin panel will be exposed over HTTPS from the public internet. A VPN and the internal network are not required.
- **Private backend access only.**
  - **iDempiere (ZiP)** stays on the private internal network. Only the DTD backend talks to ZiP, using backend service credentials. Mobile devices and contractors do not have direct access to ZiP.
  - **Keycloak Admin REST API** (`/admin/**`) is blocked from the public internet at the edge HAProxy (`acl is_internal`). The DTD backend must call `/admin/realms/{realm}/...` from an RFC1918 internal IP, or from an egress IP that is allowlisted on the load balancers.

## Keycloak integration

The path is Zito-DTD-Dev, then Zito-DTD.

### Dedicated realm

An isolated realm on the existing Keycloak 26 HA cluster, `https://auth.zitomedia.net`, separate from the corporate ZitoMedia realm.

| Realm | URL |
|---|---|
| Test | Zito-DTD-Dev, `https://auth.zitomedia.net/realms/Zito-DTD-Dev` |
| Production | Zito-DTD, `https://auth.zitomedia.net/realms/Zito-DTD` |

Discovery endpoint: `<Issuer URL>/.well-known/openid-configuration`.

### Account model

Users are local users stored in Keycloak's PostgreSQL cluster. There is no Active Directory federation, and no ZiP account linking.

### MFA and the authentication flow

Standard OIDC Authorization Code Flow with PKCE (S256). Direct access grants and the password grant are disabled. MFA is mandatory, using a dedicated `browser-dtd` flow. The Relying Party ID is set to `zitomedia.net`.

### OIDC clients

1. **dtd-app.** Flutter mobile app. Public client. Standard flow and PKCE (S256).
2. **dtd-admin-web.** DTD admin panel. Public SPA client with PKCE (S256), or a confidential client if the panel uses a server-side BFF callback.
3. **dtd-admin-service.** Node/NestJS backend only. Confidential client (`client_credentials`), granted realm-management roles `manage-users`, `view-users`, and `query-users`. The backend proxies user creation, disabling, MFA resets, and session revocation (`POST /admin/realms/{realm}/users/{id}/logout`).

### Contract and token guidance

- Replace the legacy `POST /auth/login` and `POST /auth/select-context` password flow with standard OIDC Authorization Code and PKCE against Keycloak.
- Map users in the PostgreSQL database by Keycloak's immutable `sub` UUID, plus `email`, `given_name`, and `family_name`, in place of `ad_user_id`.
- Keep access tokens short-lived. Store refresh and offline tokens in encrypted device storage, iOS Keychain and Android Keystore, for offline field work.
- Disabling a user, or revoking sessions in Keycloak, blocks the next online refresh or sync.

### Initial accounts and launch

Once the clients are configured, Zito will seed one test manager, one test sales rep, and local admin accounts for Chris and Nick in Zito-DTD-Dev. Moving to production swaps the environment variables from Zito-DTD-Dev to Zito-DTD.

## Information Dustin asked CodesOrbit to provide

### 1. Dedicated server specs and routing

- OS version, CPU, RAM, and disk sizing for the DTD host: API, admin panel, PostgreSQL, and the rest.
- Runtime dependencies, internal listen ports, and the preferred hostname and path layout: separate subdomains, or path-based routing under HTTPS.

### 2. Keycloak redirect URIs and web origins

- **dtd-app.** Exact iOS and Android custom deep-link callback URI or URIs, for example `zitodtd://callback`, and the post-logout redirect URI if one is used.
- **dtd-admin-web.** Exact HTTPS callback URL or URLs, and confirmation of public SPA with PKCE, or confidential with a BFF.

### 3. Token and claim confirmation

- Confirmation that `sub`, `email`, `given_name`, and `family_name` are sufficient claims for user mapping.
- Target access-token and refresh or offline-token lifetimes required for the offline sync workflows.

### 4. Initial test account identifiers

- Email addresses or usernames to use when creating the initial test manager and test sales rep in Zito-DTD-Dev.
