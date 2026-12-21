# DTD — Web docs (client review pack)

HTML pack for **client review**. It is one page: open [`index.html`](index.html). Topics use hash addresses (`#/mapbox`), so GitHub Pages only serves this file and `styles.css`.

[`404.html`](404.html) is the GitHub Pages missing-page file. A known old address (for example `rnd-maps-google-vs-mapbox.html`) is sent to the matching hash. Anything else shows the not-found note.

## Included

- Mapbox vs Google Maps (homepage decision + page with Client facing / R&D tabs)
- Locked user requirements (`#/requirements`): user provisioning, sales rep use cases, and manager use cases. Source: [`../zito/docs/DTD/locked-requirements.md`](../zito/docs/DTD/locked-requirements.md).
- Admin provisioning & territory assignment ask (earlier). The locked flow is `#/requirements`.
- Authentication flow using SSO (`#/sso`): two folder tabs. Docs is first and holds Dustin's outline. Flow is second and holds the side-by-side charts for rep and manager provisioning, and for rep and manager SSO login. Source: [`../zito/docs/DTD/sso-authentication.md`](../zito/docs/DTD/sso-authentication.md).
- DTD Authentication Overview (`#/auth-overview`): markdown copy of the architecture Leeanne sent with Dustin. Source: [`../zito/docs/DTD/dtd-authentication-overview.md`](../zito/docs/DTD/dtd-authentication-overview.md).
- Client decisions / chat log
- Dispositions (`#/dispositions`): two folder tabs. Client facing is the locked list of 15 names and the three actions. R&D and decisions keeps the earlier working record. Sources: [`../zito/docs/DTD/dispositions-client.md`](../zito/docs/DTD/dispositions-client.md) and [`../zito/docs/DTD/dispositions.md`](../zito/docs/DTD/dispositions.md).  
- Architecture & data ownership  
- Glossary · Environments · Stakeholders  
- RAID (log + overview)  
- R&D (org hierarchy, manager/reps, cardinality, maps, critical-history)  
- Zito clarifications · Definition of done  
- BigQuery integration (Beck draft 0.1: daily home list and event read)
- Sprints (`#/sprints`): folder tabs, task cards, and tag colors from `metadata.json`
- Handoffs to lock (`#/handoffs`): a separate DTD server with no network binding, SSO, the notification sign-off, and the other replies still needed. Source: [`../zito/docs/DTD/handoffs.md`](../zito/docs/DTD/handoffs.md).
- Notification service (`#/notifications`): the five known notices, the recommendation to build a small service, and the Novu comparison. Its own topic on the home page. Source: [`../zito/docs/DTD/notifications.md`](../zito/docs/DTD/notifications.md).
- Client prototype sale flow ([`prototype-sale-flow.html`](prototype-sale-flow.html)): start sale and resume sale for the sale label, with the locked disposition names. Linked from the homepage and from the disposition sheet. Kept as its own page (not a hash section). The clickable prototype file is left as it was.
- User journey ([`user-journey.html`](user-journey.html)): points at `#/requirements`, where the provisioning, rep, and manager flows now sit.
- Seed and mobile API ([`mobile-api.html`](mobile-api.html)) and Swagger ([`api.html`](api.html), [`openapi/dtd-mobile-v1.yaml`](openapi/dtd-mobile-v1.yaml)). Field-app contract only. Provisioning stays separate. Kept as their own pages.
- Offline snapshots ([`offline-snapshots.html`](offline-snapshots.html)): planning for what a download can hold, and what still needs a signal. Kept as its own page. The Swagger contract stays the thin M2 snapshot until the open points on that page are confirmed.
- R&D source for that plan: [`../zito/docs/DTD/rnd/offline-snapshots.md`](../zito/docs/DTD/rnd/offline-snapshots.md), published in the pack at `#/snapshot-rnd`.

Glossary lives in the pack at `#/glossary` (`glossary.html` redirects there). **Offer package** is a row in that table.

## Excluded

- Internal-only R&D (e.g. `timezone-sync-cron-planning.md`)  
- Client-requirements binary uploads (PDF/DOCX stay in `client-requirements/`)
- The clickable prototype `Zito_DTD_v6_Clickable_Prototype.html` (it is not in this pack, and this pack does not edit it)

## Rebuild

Source of truth = Library markdown under `docs/DTD`. After editing those sources:

```bash
python3 build.py
```

Run that from `web-docs`. It rewrites `index.html` and `404.html` and removes the old per-topic HTML files. It keeps `prototype-sale-flow.html`, `user-journey.html`, `mobile-api.html`, `api.html`, and `offline-snapshots.html`, and links them from the homepage. The OpenAPI file under `openapi/` is not an HTML page, so the rebuild leaves it in place. When `glossary.md` is present, the rebuild adds the **Offer package** row if the source table does not already have it.

See **Web docs (client review pack)** in [`../rules.md`](../rules.md).
