# DTD Authentication Overview

**Date:** 22 December 2026  
**Status:** Markdown copy of `DTD Authentication Overview - Updated 12.22.26.pdf`. The file was provided on 23 December 2026. The PDF is signed Dustin Kemp, 22 December 2026. This copy is not a lock. The earlier overview is [DTD Authentication Overview](dtd-authentication-overview.md).

Dustin Kemp | Dec 22, 2026

With the decoupled Zito-DTD architecture, individual DTD users never authenticate directly to ZiP, and ZiP no longer manages per-user DTD roles or permissions. Instead, authentication, application authorization, and ERP communication are cleanly split into three distinct layers—covering Admin, Manager, and Sales Rep accounts uniformly.

## 1. How the DTD Server Communicates with ZiP

Instead of forwarding each user's credentials to ZiP, the Node/NestJS backend acts as a trusted broker using a single backend service account in ZiP:

```mermaid
flowchart TD
  app["Flutter App (Manager / Rep) and Admin Panel (Admin)"]
  app -->|"1. OIDC Login + MFA"| keycloak["Keycloak (Zito-DTD)"]
  keycloak -->|"Issues signed JWT (sub UUID)"| app
  app -->|"2. HTTPS + Bearer JWT"| api["Node/NestJS Middleware"]
  api --> jwks["Verifies JWT via Keycloak JWKS"]
  api --> role["Checks Role and Contractor in DTD PostgreSQL"]
  api -->|"3. Private Internal Call"| zip["iDempiere (ZiP)"]
  zip --- svc["Single ZiP Service Account / API Key"]
```

- **What happens on ZiP v7.4 (Today):** Because v7.4 does not support native SSO/OIDC, we create one dedicated service user inside ZiP (for example, `svc_dtd_api`) with only the exact API/REST/OSGi role permissions the DTD app needs (customer lookup, serviceability, order creation, appointment booking). Every approved request from the DTD backend executes over your private internal network under that service account, passing the rep's name, ID, and contractor attribution as data fields in the order/transaction payload rather than as the ZiP login user.
- **What changes on ZiP v13 (Later):** iDempiere v11+ through v13 includes built-in OIDC SSO support for web logins (and modern REST APIs with JWT/API key/OAuth support). Even after upgrading to v13, the DTD backend should typically continue using its private service account/API token pattern—so upgrading ZiP requires no changes to how DTD admins, managers, or contractors log in.

## 2. How Roles & Permissions Are Assigned (Replacing ZiP)

Today, ZiP handles both who you are (user login) and what you can do (ZiP Role). Moving to Zito-DTD separates those two jobs:

| Layer | System of Record | What It Controls |
|---|---|---|
| Identity & MFA ("Who are you?") | Keycloak (Zito-DTD) | Username/email, password, TOTP/WebAuthn MFA, and active/disabled session state for all DTD users (Admins, Managers, and Sales Reps). Stores no territory or contractor data. |
| DTD Roles & Boundaries ("What can you do?") | DTD PostgreSQL DB | Assigns each user's immutable Keycloak `sub` UUID to their role (Admin, Contractor Manager, or Sales Rep), their single `contractor_id`, and their assigned territories/permissions. |
| ERP Transaction Access ("Can the app talk to ZiP?") | iDempiere (ZiP) | Assigns permissions to one backend service role (`svc_dtd_api`)—not per admin, manager, contractor, or rep. |

### Contractor & User Hierarchy

- Contractors are company records created in the DTD Admin Panel (they do not have a login).
- Admins authenticate through the DTD Admin Panel using their Zito-DTD Keycloak account (replacing the local demo admin account) with Admin rights enforced by the DTD backend.
- Managers and Sales Reps are assigned to contractor records in the DTD database; once added to a contractor, that person is no longer shown as available to any other contractor.

### Step-by-Step: How a New User Gets Access

1. Admin creates the Contractor record (if new) in the DTD Admin Panel, then adds a Manager or Sales Rep under that contractor and selects their role.
2. NestJS writes both records:
   - Creates the local user in Keycloak (`zito-dtd` or `zito-dtd-dev`) via the `dtd-admin-service` REST API (with required password + TOTP MFA setup).
   - Saves the user's Keycloak `sub` UUID, role, and `contractor_id` in DTD PostgreSQL.
3. Every API call is enforced in NestJS: When the user logs in and sends their Keycloak bearer JWT to the DTD API, NestJS verifies the JWT signature, looks up their `sub` UUID in DTD PostgreSQL, and enforces whether they can manage contractors/users (Admin), add territories or assign them to reps (Manager), or work assigned territories and update sale statuses (Sales Rep)—before ever making a backend service call to ZiP.

## 3. Auditing & Attribution Without Individual ZiP Accounts

If you need to know which admin, manager, or rep triggered an order or change inside ZiP:

- **Inside DTD & Beck/BigQuery:** Every action is tied to the exact Keycloak `sub` UUID, user/rep ID, contractor ID, and timestamp in DTD PostgreSQL (and passed to Beck's reconciliation pipeline).
- **Inside ZiP:** The backend attaches the DTD request ID, rep identifier, and contractor identifier directly onto the ZiP order/transaction record when calling the API, while ZiP's audit log records the single `svc_dtd_api` service account as the integrating system.
