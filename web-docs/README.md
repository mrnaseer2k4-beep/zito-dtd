# DTD — Web docs (client review pack)

HTML pack for **client review**. It is one page: open [`index.html`](index.html). Topics use hash addresses (`#/mapbox`), so GitHub Pages only serves this file and `styles.css`.

[`404.html`](404.html) is the GitHub Pages missing-page file. A known old address (for example `rnd-maps-google-vs-mapbox.html`) is sent to the matching hash. Anything else shows the not-found note.

## Included

- Mapbox vs Google Maps (homepage decision + page with Client facing / R&D tabs)
- Admin provisioning & territory assignment ask  
- Client decisions / chat log
- Dispositions (`#/dispositions`): two folder tabs. Client facing is the sheet for Leeanne to mark. R&D and decisions is the working record (standing, marketing notes, and the forward action). Sources: [`../zito/docs/DTD/dispositions-client.md`](../zito/docs/DTD/dispositions-client.md) and [`../zito/docs/DTD/dispositions.md`](../zito/docs/DTD/dispositions.md). The short ownership matrix stays in the 2026-12-09 decisions entry.  
- Architecture & data ownership  
- Glossary · Environments · Stakeholders  
- RAID (log + overview)  
- R&D (org hierarchy, manager/reps, cardinality, maps, critical-history)  
- Zito clarifications · Definition of done  
- BigQuery integration (Beck draft 0.1: daily home list and event read)
- Sprints (`#/sprints`): folder tabs, task cards, and tag colors from `metadata.json`
- Client prototype sale flow ([`prototype-sale-flow.html`](prototype-sale-flow.html)): frozen clickable prototype for start sale, resume sale, and the three sample offer packages. Linked from the homepage. Kept as its own page (not a hash section).
- User journey ([`user-journey.html`](user-journey.html)): Manager and Reps folder tabs. Each tab has the actions, a journey flowchart, a use-case diagram, and a sequence diagram of the main path. Linked from the homepage. Kept as its own page.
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
