# CSR — Client requirements & decisions (from chat)

Zito CSR / ERP admin (iDempiere). Formal docs: [client-requirements](/cursor/stores/self/docs/CSR/client-requirements/).

---

## 2026-11-19 — Security review ask (Commercial / Flutter web)

**Client:** Comprehensive security review after mid-August deploy; disclosed hardcoded client secrets, shared non-revocable credentials, non-prod URLs in builds, broken session expiration.

**Our reply:** Short non-technical client comment + detailed proposal. Phases: contain → assess → remediate → harden → verify. CodesOrbit owns client + backend; Flutter web.

**Decision / impact:** Client-facing copy avoids stack jargon (“backend” not Nest). Full audit not claimed until kickoff.

**Artifacts:** [Client security reply](/cursor/stores/self/docs/CSR/client-security-reply.md), [Security remediation proposal](/cursor/stores/self/docs/CSR/security-remediation-proposal.md)
