# DTD — Environments

Staging URLs and deploy notes for the DTD Sales API (field app backend). Client-facing copy says “backend” not Nest.

**Related:** [architecture / data ownership](architecture-data-ownership.md) · [client-decisions](chats/client-decisions.md)

---

## Staging

| | |
|--|--|
| **Base URL** | `http://zipsand-csr-staging-base.zito.media/dtd-api` |
| **Health** | `http://zipsand-csr-staging-base.zito.media/dtd-api/health` |

**Setup:** Same pattern as the CSR API — systemd service + Apache reverse proxy.

**Source:** NestJS DTD Sales API from repo `dtd-sales-app-flutter`, branch `backend/` (deployed by Ahmad Imran, 2026-11-26).

**Flutter:** Point the app at the **Base URL** above for staging integration (auth wiring next — Uzair).

**Observability:** OpenTelemetry is **production-intent / decision-table only** — **not** on staging now. **PII excluded** from OTel telemetry. See [client-decisions](chats/client-decisions.md) (2026-11-30 OTel) · RAID **D-11**.

**Mattermost:** [staging deploy note](https://mattermost.codesorbit.com/codesorbit/pl/c1ftxukxhty3mg8zs3ow71jyde)
