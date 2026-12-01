# Zito — Common terminology

| Term | Meaning |
|------|---------|
| **DTD** | Door-to-Door app — field sales / inspections & dispositions (Flutter + backend) |
| **Contractor** | Org **boundary** unit in DTD (company/vendor). Managers and reps belong under it. Not a field-app login role. |
| **Contractor manager** | DTD app user under one contractor; manages that contractor’s reps and territory assignments (self-serve; no routine Zito intervention — Jim 2026-12-01) |
| **Rep** | DTD field user under one contractor; works assigned territories/addresses |
| **DTD Admin** | Light dashboard operator (Option A / **D-10**) for contractor/user CRUD, membership, ZiP **auth** link, territory assign, deactivate-with-history. Must be available **before production** (Jim). Not the same as Zito CSR. |
| **Zito CSR** | Customer Service / admin panel built by CodesOrbit on top of ZiP (separate from DTD Admin) |
| **ZiP** | Zito Portal — Zito’s extended/modified **iDempiere** ERP. For DTD field users: **login/auth only** (no ZiP ERP functions in the DTD app path) |
| **iDempiere** | Open-source ERP that ZiP is based on |
| **Beck** | Analytics / campaign side (eligibility in, visit/sale events out) |
| **OSGi** | ZiP/iDempiere plugin layer used for some server transactions |
| **AD_User** | iDempiere/ZiP user identity (login principal) |
| **backend** | CodesOrbit API layer for DTD (client-facing: say “backend”, not Nest) |
| **critical-history** | Immutable who/what/when history for reassignment, roster/admin changes, deactivate, territory assignment (and sales history on reassignment) |
