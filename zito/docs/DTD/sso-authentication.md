# Authentication flow using SSO

**Date:** 21 December 2026  
**Status:** Docs tab: Dustin Kemp's outline, received 20 December 2026. A draft reply says the outline fits the 9 December sign-in. The draft is not sent, and the outline is not locked. Flow tab: the working enrollment and sign-in steps, written 21 December 2026. This working flow is not a new client lock.

The page has two tabs. **Docs** is first. **Flow** is second.

Jim locked the direction on 9 December. Managers and reps sign in the same way, through Keycloak, with SSO and MFA, over OIDC. The DTD app holds the role, the contractor, and the permissions. A ZiP account is not required for that sign-in. The log is [Client decisions](chats/client-decisions.md#2026-12-09-jim-keycloak-for-manager-and-rep-sign-in).

## Docs

Dustin's outline is the proposed setup for that sign-in, and for the dedicated DTD server. The source is `Zito DTD - Dedicated Server and Keycloak SSO Outline.pdf`. His message is [Client decisions](chats/client-decisions.md#2026-12-20-dustin-keycloak-outline-and-the-information-needed).

Leeanne later sent `DTD Authentication Overview.pdf`, the architecture she and Dustin outlined. The markdown copy is [DTD Authentication Overview](dtd-authentication-overview.md). Her message is [Client decisions](chats/client-decisions.md#2026-12-18-leeanne-authentication-architecture-and-interim-erp-users). That overview is not locked.

The updated file is `DTD Authentication Overview - Updated 12.22.26.pdf`. The PDF is signed Dustin Kemp, 22 December 2026. The markdown copy is [DTD Authentication Overview, updated 22 December](dtd-authentication-overview-updated-2026-12-22.md). That copy is not a lock.

### Dedicated DTD server

- **Host isolation.** Zito will provision a separate server or VM for DTD.
- **Public ingress, with no VPN.** The DTD API and the DTD admin panel will be exposed over HTTPS from the public internet. A VPN and the internal network are not required.
- **Private backend access only.**
  - **iDempiere (ZiP)** stays on the private internal network. Only the DTD backend talks to ZiP, using backend service credentials. Mobile devices and contractors do not have direct access to ZiP.
  - **Keycloak Admin REST API** (`/admin/**`) is blocked from the public internet at the edge HAProxy (`acl is_internal`). The DTD backend must call `/admin/realms/{realm}/...` from an RFC1918 internal IP, or from an egress IP that is allowlisted on the load balancers.

### Keycloak integration

The path is Zito-DTD-Dev, then Zito-DTD.

#### Dedicated realm

An isolated realm on the existing Keycloak 26 HA cluster, `https://auth.zitomedia.net`, separate from the corporate ZitoMedia realm.

| Realm | URL |
|---|---|
| Test | Zito-DTD-Dev, `https://auth.zitomedia.net/realms/Zito-DTD-Dev` |
| Production | Zito-DTD, `https://auth.zitomedia.net/realms/Zito-DTD` |

Discovery endpoint: `<Issuer URL>/.well-known/openid-configuration`.

#### Account model

Users are local users stored in Keycloak's PostgreSQL cluster. There is no Active Directory federation, and no ZiP account linking.

#### MFA and the authentication flow

Standard OIDC Authorization Code Flow with PKCE (S256). Direct access grants and the password grant are disabled. MFA is mandatory, using a dedicated `browser-dtd` flow. The Relying Party ID is set to `zitomedia.net`.

#### OIDC clients

1. **dtd-app.** Flutter mobile app. Public client. Standard flow and PKCE (S256).
2. **dtd-admin-web.** DTD admin panel. Public SPA client with PKCE (S256), or a confidential client if the panel uses a server-side BFF callback.
3. **dtd-admin-service.** Node/NestJS backend only. Confidential client (`client_credentials`), granted realm-management roles `manage-users`, `view-users`, and `query-users`. The backend proxies user creation, disabling, MFA resets, and session revocation (`POST /admin/realms/{realm}/users/{id}/logout`).

#### Contract and token guidance

- Replace the legacy `POST /auth/login` and `POST /auth/select-context` password flow with standard OIDC Authorization Code and PKCE against Keycloak.
- Map users in the PostgreSQL database by Keycloak's immutable `sub` UUID, plus `email`, `given_name`, and `family_name`, in place of `ad_user_id`.
- Keep access tokens short-lived. Store refresh and offline tokens in encrypted device storage, iOS Keychain and Android Keystore, for offline field work.
- Disabling a user, or revoking sessions in Keycloak, blocks the next online refresh or sync.

#### Initial accounts and launch

Once the clients are configured, Zito will seed one test manager, one test sales rep, and local admin accounts for Chris and Nick in Zito-DTD-Dev. Moving to production swaps the environment variables from Zito-DTD-Dev to Zito-DTD.

### Information Dustin asked CodesOrbit to provide

#### 1. Dedicated server specs and routing

- OS version, CPU, RAM, and disk sizing for the DTD host: API, admin panel, PostgreSQL, and the rest.
- Runtime dependencies, internal listen ports, and the preferred hostname and path layout: separate subdomains, or path-based routing under HTTPS.

#### 2. Keycloak redirect URIs and web origins

- **dtd-app.** Exact iOS and Android custom deep-link callback URI or URIs, for example `zitodtd://callback`, and the post-logout redirect URI if one is used.
- **dtd-admin-web.** Exact HTTPS callback URL or URLs, and confirmation of public SPA with PKCE, or confidential with a BFF.

#### 3. Token and claim confirmation

- Confirmation that `sub`, `email`, `given_name`, and `family_name` are sufficient claims for user mapping.
- Target access-token and refresh or offline-token lifetimes required for the offline sync workflows.

#### 4. Initial test account identifiers

- Email addresses or usernames to use when creating the initial test manager and test sales rep in Zito-DTD-Dev.

## Flow

This is the working flow. A sales rep is added the same way as a manager. Admin enrolls the person under a contractor. The person then signs in with Keycloak. The app uses the Keycloak token. DTD reads the role, the contractor, and the permissions from the enrolled record.

The locked sign-in is [Locked user requirements](locked-requirements.md). The earlier admin ask is [Admin provisioning and territory assignment](chats/draft-ask-admin-provisioning-assignment-flow.md).

The web page shows the two charts side by side: rep and manager provisioning, then rep and manager SSO login.

### Rep/manager provision (admin panel)

1. Admin signs in to the admin panel.
2. Admin opens the contractor. The contractor is the company record. It has no login.
3. Admin searches iDempiere for a sales rep or a manager.
4. Admin selects that person.
5. Admin enrolls that person under this contractor, with the role and the permissions.
6. DTD stores the enrolled person: the iDempiere person, the contractor, the role, and the permissions.
7. DTD makes sure that person has a Keycloak login, and stores the Keycloak `sub` on the enrolled record.
8. The person can now sign in. Enrollment happens before login.

```mermaid
flowchart TD
  open["Admin opens the contractor"] --> search["Search iDempiere for a rep or a manager"]
  search --> select["Select the person"]
  select --> enroll["Enroll under the contractor, with the role and the permissions"]
  enroll --> store["DTD stores the person and the Keycloak sub"]
  store --> ready["The person can sign in"]
```

### Rep/manager SSO login

1. Admin has already enrolled the person under a contractor, and DTD has stored that person's Keycloak `sub`.
2. The person opens the app.
3. The app starts Authorization Code with PKCE S256 against the DTD realm.
4. Keycloak asks for the login and MFA.
5. Keycloak returns an authorization code to the app.
6. The app exchanges that code, with the PKCE verifier, for Keycloak tokens. The app keeps the Keycloak access token and the Keycloak refresh token.
7. The app stores the refresh token in the iOS Keychain or the Android Keystore.
8. The app calls the DTD backend with the Keycloak access token.
9. The DTD backend verifies that token locally: signature, issuer, audience, and expiry.
10. The backend looks up the enrolled person by `sub`.
11. If that person is enrolled, the backend reads the role, the contractor, and the permissions from DTD, and the matching shell opens.
12. If that person is not enrolled, the backend refuses the call. The Keycloak login alone does not open the app.
13. Later calls send the same Keycloak access token. On each call the backend repeats the local token check and the DTD enrollment check.
14. When the access token expires, the app uses the Keycloak refresh token to get a new access token. If the user was disabled in Keycloak, that refresh fails.
15. The access token stays short-lived. Disable in Keycloak takes effect when the current access token expires, or on that next refresh.

```mermaid
flowchart TD
  open["Rep or manager opens the app"] --> pkce["Keycloak login with PKCE and MFA"]
  pkce --> token["App keeps the Keycloak token"]
  token --> check["DTD verifies the token locally"]
  check --> role["DTD reads the enrolled role, contractor, and permissions"]
  role --> shell["The matching shell opens"]
```

### Admin sign-in

Dustin said on 23 December 2026 that admins use the same SSO and MFA sign-in as managers and sales reps. Chris and Nick use the admin panel. The log is [Client decisions](chats/client-decisions.md#2026-12-23-dustin-admins-use-the-same-sso-and-keycloak-admin-rest-api-is-enough). He also said SCIM is not configured on Keycloak 26.1.4, and the Keycloak Admin REST API is sufficient for this local-user realm. The updated document was provided later. The markdown copy is [DTD Authentication Overview, updated 22 December](dtd-authentication-overview-updated-2026-12-22.md). This note does not lock the rest of his outline.
