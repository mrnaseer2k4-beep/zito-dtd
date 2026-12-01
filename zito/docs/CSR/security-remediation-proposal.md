# Commercial Business App — Security Review & Remediation Proposal

**Prepared by:** CodesOrbit  
**For:** Commercial Business / Zito  
**Subject:** Path forward on disclosed client-side security findings (Commercial-Customer-Apps / Flutter web)  
**Status:** Proposal based on client-disclosed findings; full repository assessment not yet performed  
**Engagement focus:** Flutter web application and shared Dart codepaths (client originally referenced mobile & website; this plan centers on the web surface)

---

## 1. Executive summary

CodesOrbit understands that your team recently identified critical security flaws in the Commercial Business Flutter/Dart application—most visibly in `lib/utils/app_keys.dart`—after mid-August customer deployment of work reviewed in July. The disclosed issues (hardcoded credentials, shared non-revocable tokens, non-production URLs in client builds, and incorrect session-expiration handling) create material risk of credential extraction, API abuse, and unreliable logout/invalidation for end users. On Flutter web, those secrets ship in JS/wasm/assets served to the browser and are trivially inspectable via DevTools, source maps, or asset download.

We recommend immediate containment (credential rotation and release hygiene) alongside a full-repository security assessment, then phased remediations for authentication, secrets, session handling, and web network/build configuration. CodesOrbit owns both the Flutter client and the backend API, so remediations are a coordinated front-and-back delivery; the client still approves cutover windows, rotation timing, and production deploy. This is not a completed full-code audit—only a path based on disclosed findings and standard Flutter web practice. CodesOrbit already has codebase access; Phase 1 starts once engagement is approved.

---

## 2. Understanding of disclosed findings

The following are **client-disclosed findings** from internal review of `app_keys.dart`. They drive our recommended approach; they are not the product of a completed CodesOrbit full-repository audit.

| Finding | What it means for the business |
|--------|--------------------------------|
| **Hardcoded client-side secrets** (API username/password, API key, static app token compiled as constants) | On Flutter web these values are part of the delivered bundle (JS/wasm/assets). Anyone with browser DevTools, source maps, or access to the hosted assets can treat them as public and forge or replay API traffic. |
| **Shared, non-revocable credentials** (one app-wide token / service account for all users/sessions) | You cannot revoke a compromised session or leaked client secret without impacting every legitimate customer. Rotation becomes a breaking event rather than a controlled security action. |
| **Non-production infrastructure exposed** (dev/QA hosts hardcoded alongside production) | Production bundles can leak internal hostnames and increase the chance of traffic accidentally or maliciously targeting non-prod systems. |
| **Broken session-expiration handling** (`sessionExpired` misaligned with HTTP 401) | Users may remain effectively “signed in” after sessions should end, or refresh/invalidation may fail silently—undermining trust in logout and account protection. |

Together, these issues weaken authentication integrity, incident response (revocation), and production configuration hygiene.

---

## 3. Recommended approach

### Phase 0 — Immediate containment

- **Rotate** disclosed credentials and invalidate prior shared tokens at the API (CodesOrbit front + back, same engagement).
- Enforce **release hygiene**: stop shipping secrets and non-production base URLs in production web bundles.
- Confirm current production web artifacts; plan a controlled rebuild/redeploy once containment config is clean.
- Align with the client on **cutover windows, rotation timing, and customer communication**.

*Phase 0 can start immediately once engagement is approved and production cutover timing is agreed—before the full assessment completes.*

### Phase 1 — Full repository security assessment

Starts once engagement is approved (CodesOrbit already has codebase access). Scope checklist aligned to your ask, framed for Flutter web (+ shared Dart):

- [x] Insecure data storage (localStorage/sessionStorage, cookies, IndexedDB, Flutter web persistence)
- [x] Hardcoded secrets and config leakage across build/serve environments
- [ ] Weak or misused cryptography
- [x] Insecure network / browser security configuration (TLS, CSP, CORS, cookie flags)
- [ ] Overly verbose logging (tokens, PII, headers in console/logs)
- [ ] Vulnerable third-party dependencies (Dart/Flutter packages used by the web app)

Output: severity-ranked findings with remediation priority—not a claim that only `app_keys.dart` is in scope.

### Phase 2 — Critical remediations

CodesOrbit delivers these as a **coordinated client + API change set** (same team owns both surfaces):

- Replace static app-wide secrets with a **backend-issued, short-lived token** model (OAuth or equivalent: access + refresh, server-side revocation).
- Introduce **per-user** credentials (and per-session / device binding where the product model allows).
- Fix **HTTP 401 / session-expired** handling end-to-end (Flutter web client + API contract).
- Prefer **HttpOnly, Secure, SameSite cookies** for session tokens where appropriate; avoid long-lived tokens in `localStorage` / plaintext browser storage.
- Harden web transport and browser policy: TLS-only production, intentional CORS, Content-Security-Policy, and correct cookie flags.

### Phase 3 — Broader hardening & dependency hygiene

- Logging/console redaction; debug-only verbose diagnostics (no secrets in production builds or source maps where avoidable).
- Dependency upgrades and known-CVE triage for Flutter/Dart packages.
- Build/serve env injection so production never embeds non-prod hosts or debug flags.
- Residual medium/low findings from Phase 1.

### Phase 4 — Verification, release readiness, optional monitoring

- Regression tests for auth, logout, token refresh, and forced revocation.
- Release checklist (secrets scan gate, production env verification, web deploy review).
- Optional: lightweight ongoing dependency and secret-scanning checks in CI.

---

## 4. Methodology

Upon engagement approval, CodesOrbit will:

1. **Static review** of the Flutter web / Dart codebase for secret literals, insecure browser storage patterns, network/auth flows, and web security headers/config touchpoints.
2. **Configuration review** of build/serve env injection, CI release pipelines, and production hosting config for non-prod leakage and secret embedding.
3. **Dependency scanning** of pubspec (and related lockfiles) with severity triage.
4. **Threat-focused walkthrough** of authentication, token lifecycle, API calls, cookies/storage, CSP/CORS posture—mapping abuse cases to concrete code paths.

We will not produce exploit proofs of concept. Findings will describe risk, affected areas, and recommended fixes at an actionable engineering level.

---

## 5. Architecture recommendations (directional)

Industry-standard directions for a Flutter web + API stack CodesOrbit owns end-to-end; exact design follows product constraints and agreed cutovers.

| Area | Direction |
|------|-----------|
| **Secrets in client bundles** | No long-lived shared secrets in web builds. Prefer backend-issued short-lived tokens with refresh and server-side revocation. Assume anything in the browser bundle is public. |
| **Credential scope** | Per-user (and where useful, per-session) credentials so compromise and revocation are scoped. |
| **Build / deploy config** | Inject base URLs and feature flags at build or serve time; production bundles must not embed non-prod hosts or debug endpoints. |
| **Session handling** | Treat HTTP 401 (or the agreed API signal) as session invalid; clear client session, force re-auth, and align refresh logic with the API CodesOrbit maintains. |
| **Token storage (web)** | Prefer HttpOnly + Secure + SameSite cookies for session material where the architecture allows; avoid long-lived tokens in `localStorage` / plaintext browser storage. |
| **TLS, CSP, CORS** | Enforce HTTPS; set a strict Content-Security-Policy; define intentional CORS allowlists. Certificate pinning is lower priority / often not applicable the same way as native mobile—prefer managed TLS, HSTS, and gateway controls over leading with pinning. |

---

## 6. Dependencies & client asks

CodesOrbit owns the Flutter web client and the backend API. What we need from Commercial Business / Zito is primarily **approval and operational coordination**, not an external backend vendor:

- **Approval** to proceed with Phase 0 containment and Phase 1 assessment
- Agreement on **credential rotation timing** and **production cutover / deploy windows**
- Confirmation of **who on the client side** signs off on production releases and customer communication
- Access to (or confirmation of) **staging** for end-to-end auth verification alongside CodesOrbit’s own environments
- Product decision input where UX is affected (e.g., forced re-login after rotation, session lifetime expectations)

---

## 7. Deliverables

| Deliverable | Description |
|-------------|-------------|
| **Findings report** | Severity-ranked issues (Critical → Low), with location, impact, and recommended fix |
| **Remediation change sets / PRs** | Prioritized front + back fixes for Phases 0–3 |
| **Verification notes** | What was tested (auth/session, web builds/deploy, dependency gates) and residual risk |
| **Hygiene runbook** | Short guide for secret handling, env injection, rotation, and pre-release web checks |

---

## 8. Suggested timeline

*Estimates in weeks; refine after engagement kickoff against current codebase size and release calendar.*

| Phase | Estimate | Notes |
|-------|----------|--------|
| **0 — Containment** | 0.5–1 week | Starts on approval; needs agreed production cutover timing |
| **1 — Assessment** | 1–2 weeks | CodesOrbit already has codebase access; starts on engagement approval |
| **2 — Critical remediations** | 2–4 weeks | Coordinated Flutter web + API work by CodesOrbit |
| **3 — Broader hardening** | 1–2 weeks | Can overlap late Phase 2 where safe |
| **4 — Verification & release** | 1 week | Plus optional CI monitoring thereafter |

Total guided range: roughly **5–10 weeks** from kickoff through release-ready verification, subject to agreed production windows for rotation and deploy.

---

## 9. Proposed next step

We ask Commercial Business / Zito to **approve Phase 0 + Phase 1 kickoff** and confirm:

1. Preferred **rotation and production deploy windows**
2. Client **release sign-off** contact
3. Any staging or customer-communication constraints we should plan around

Upon approval, CodesOrbit will start containment immediately and begin the full-repository assessment in parallel, then present a severity-ranked findings report and a refined Phase 2–4 schedule for the coordinated front-and-back remediations.

---

*CodesOrbit — Security review & remediation proposal for the Commercial Business Flutter web application (Commercial-Customer-Apps). Based on client-disclosed findings; full audit to follow engagement approval.*
