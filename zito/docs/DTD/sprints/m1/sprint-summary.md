# M1 Sprint summary

## Objective
Platform + integration proof: auth, shell, clickable journey, staging API — not full DTD features.

## Done
- Flutter shell + clickable sales-rep journey (static/demo data); client reviewed
- Offline/sync UI stubs only; clarified with client
- Auth design: username/password via ZiP portal APIs; DTD Role + test user (Leeanne)
- Nest auth (login, select-context, refresh, me, logout, health); staging deploy + Flutter wire-up (26 Nov plan)
- Architecture / data-ownership draft for Zito review
- Beck contract ask sent (awaiting schemas)
- Walkthrough feedback accepted (dispositions, contrast, serviceability follow-through, manager views later)

## Still open (M1 exit)
- ZiP integration decision matrix (non-auth routes + reschedule)
- DTD Postgres schema / migrations
- Contractor/role boundary proof at API (needs data model)
- Versioned Beck contract signed/agreed
- Login role UX (post-login picker vs CSR checkbox) — awaiting client
- Ease-of-use check with real DTD rep (clarification — demo/UAT, not a feature)

## Deliverables (plan)
Architecture/ownership record · approved mobile journey · ZiP matrix · authenticated shell + staging API · Beck contract

## Exit criteria (plan)
Login for test roles · contractor boundaries at API · every ZiP op has a route · no critical foundation defect

## Related
[architecture-data-ownership](../../architecture-data-ownership.md) · [status-log](../../status-reports/status-log.md) · [client-decisions](../../chats/client-decisions.md) · [raid-log](../../raid/raid-log.md)
