# DTD — User / org control hierarchy

**Status:** Locked (client 2026-11-27) + Jim org/admin principles 2026-12-01  
**As of:** 2026-12-01  
**Audience:** Product, PM, Flutter, backend  
**Related:** [architecture / data ownership](../architecture-data-ownership.md) · [manager-reps-territory-access](manager-reps-territory-access.md) · [client-decisions](../chats/client-decisions.md) · RAID **D-10**

---

## Intro

This note states the **requirements-correct** org and control model for Door-to-Door (DTD). **Contractor** is the boundary org unit. Managers and reps belong **under** a contractor; a manager does not sit above contractors as a parent.

If informal phrasing says “managers manage contractors and assign reps to them,” treat that as incorrect: **contractor is the parent boundary; managers sit under it** and manage that contractor’s reps and territory/address assignments.

**Sign-in, updated 10 Dec 2026 from Jim’s note of 9 Dec, 11:41 PM:** managers and reps use the same Keycloak sign-in (SSO and MFA, OIDC). A ZiP account is not required for that sign-in. The DTD app holds the role, the contractor, and the permissions. The app uses HTTPS. The backend and ZiP stay private. See [Client decisions](../chats/client-decisions.md#2026-12-09-jim-keycloak-for-manager-and-rep-sign-in). The outline and the working sign-in steps are [Authentication flow using SSO](../sso-authentication.md).

**DTD roster** owns org links (contractor ↔ manager ↔ reps ↔ territories/addresses). **Jim agrees with Leeanne** on that DTD data-ownership posture. DTD does not use ZiP ERP functions for these users.

**M2 staging:** seed the roster; no scoped web admin panel required for M2 field-app exit.

**Before production (Jim 2026-12-01):** light DTD admin must be available to operate DTD; contractor managers self-serve own reps/assignments; **Zito** keeps full visibility + admin across contractors; keep assignment/sales history; keep admin simple. Detailed Qs with Leeanne + Nick.

---

## 1. Org hierarchy

```mermaid
flowchart TB
  subgraph zip["ZiP (DTD auth / login only)"]
    AD["AD_User + DTD Role<br/>login principal"]
  end

  subgraph dtd["DTD roster (system of record for org links)"]
    C["Contractor<br/>(boundary org unit)"]
    M["Manager<br/>belongs to contractor"]
    R1["Rep A"]
    R2["Rep B"]
    T["Territories / address groups"]
  end

  AD -.->|login identity only| M
  AD -.->|login identity only| R1
  AD -.->|login identity only| R2

  C --> M
  C --> R1
  C --> R2
  R1 --> T
  R2 --> T
  M -->|sees / reassigns within contractor| R1
  M -->|sees / reassigns within contractor| R2
```

**Reading tip:** Edges from contractor down to manager and reps are membership. Manager → rep edges are **control within the same contractor**, not a separate parent org above contractors.

---

## 2. Control / assignment flow (who can do what)

```mermaid
flowchart LR
  subgraph actors["Actors"]
    Mgr["Manager"]
    Rep["Rep"]
    Seed["Ops / seed<br/>(M2 staging)"]
  end

  subgraph actions["DTD-owned actions"]
    SeeReps["See contractor's reps"]
    Reassign["Reassign territory / address<br/>(effective date + reason + audit)"]
    OwnWork["Own territories / addresses<br/>field visits & sales"]
    SeedRoster["Seed contractor / manager / rep / territory links"]
  end

  Mgr --> SeeReps
  Mgr --> Reassign
  Rep --> OwnWork
  Seed --> SeedRoster

  SeeReps -.->|scoped to same contractor| Boundary["Contractor boundary"]
  Reassign -.->|target rep must be same contractor| Boundary
```

| Actor | Control scope |
|-------|----------------|
| **Contractor** | Boundary: all managers, reps, and assignments for that unit stay inside it |
| **Manager** | Under one contractor; sees that contractor’s reps; reassigns territories/addresses among those reps |
| **Rep** | Under one contractor; owns assigned territories/addresses; does field work |
| **ZiP user** | Authenticates; may use DTD only with DTD Role; does **not** define org roster |
| **M2 seed / ops** | Populate staging roster for field-app exit; no scoped web admin required in M2 |
| **DTD Admin (before production)** | Light admin (**D-10**): CRUD contractors/users, membership, ZiP auth link, territory assign; keep history; minimize duplicate entry |
| **Zito (cross-contractor)** | Full visibility + admin control across all contractors / reps / territories / sales (Jim 2026-12-01) — productized admin surface before production |


---

## 3. Rules — can / cannot

### Can

- A **manager** belongs to a **contractor** and manages that contractor’s **reps** (list them; reassign territories/addresses with effective date, reason, and audit).
- A **rep** belongs to a **contractor**, owns territories/addresses, and performs field work inside those assignments.
- **DTD** stores and maintains org links: contractor ↔ manager ↔ reps ↔ territories/addresses.
- **ZiP** authenticates the user (`AD_User` + DTD Role) for **DTD login only** — no ZiP ERP functions for DTD reps in-app.
- **Backend** enforces contractor boundary on every reassignment (never trust client-only target lists).
- **M2 staging** uses a **seeded** roster for pilot (e.g. one contractor, manager, ≥2 reps, territories/addresses).
- **Contractor managers** manage their own reps + territory assignments **without routine Zito intervention** (Jim principle).
- **Zito** retains **full visibility + admin** across contractors (Jim principle); light **DTD admin before production** (**D-10**).
- Reassignment / deactivate keep **territory-assignment and sales history** (`critical-history`).

### Cannot

- A manager does **not** “manage contractors” as a parent of contractor orgs.
- A manager **cannot** see or reassign another contractor’s reps, territories, or addresses.
- A rep **cannot** enumerate other contractors’ reps or reassign work outside their role.
- **ZiP** does **not** own or list the DTD team/territory org roster.
- **M2 field-app exit** does **not** require the scoped web admin panel (seed only) — but admin **must** land **before production**.
- Rely on ongoing CodesOrbit seed for day-to-day joiners/leavers after admin lands (Jim: minimize unnecessary admin / duplicate entry).

---

## 4. Ownership reminder (one line)

| Concern | Owner |
|---------|--------|
| Login identity (auth only) for DTD app users | **ZiP** |
| Contractor / manager / rep / territory-address org links + reassignment | **DTD** |

Full matrix: [architecture-data-ownership](../architecture-data-ownership.md). Rationale and M2 build sketch: [manager-reps-territory-access](manager-reps-territory-access.md). Decision log: [client-decisions](../chats/client-decisions.md).

---

## 5. Version

| Version | Date | Change |
|---------|------|--------|
| 0.1 | 2026-11-27 | Initial locked hierarchy + control flow from client decisions; contractor = parent boundary |
| 0.2 | 2026-12-01 | Jim org/admin principles: simple admin; manager self-serve; Zito full visibility; history; **admin before production** (**D-10**) |
