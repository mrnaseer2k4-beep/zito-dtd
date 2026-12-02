# DTD — Web docs (client review pack)

HTML pack for **client review**. It is one page: open [`index.html`](index.html). Topics use hash addresses (`#/mapbox`), so GitHub Pages only serves this file and `styles.css`.

[`404.html`](404.html) is the GitHub Pages missing-page file. A known old address (for example `rnd-maps-google-vs-mapbox.html`) is sent to the matching hash. Anything else shows the not-found note.

## Included

- Mapbox vs Google Maps (homepage decision + page with Client facing / R&D tabs)
- Admin provisioning & territory assignment ask  
- Client decisions / chat log  
- Architecture & data ownership  
- Glossary · Environments · Stakeholders  
- RAID (log + overview)  
- R&D (org hierarchy, manager/reps, cardinality, maps, critical-history)  
- Zito clarifications · Definition of done  
- Sprints readout (`#/sprints`) — folder tab per sprint, task cards, acceptance, tag colors from [`metadata.json`](metadata.json)

## Excluded

- Full sprint markdown (`docs/DTD/sprints/**`) is not pasted into the topic pages. The readout above is the client view of M1 and M2.  
- Internal-only R&D (e.g. `timezone-sync-cron-planning.md`)  
- Client-requirements binary uploads (PDF/DOCX stay in `client-requirements/`)

## Rebuild

Source of truth = Library markdown under `docs/DTD`. After editing those sources:

```bash
python3 build.py
```

Run that from `web-docs`. It rewrites `index.html` and `404.html` and removes the old per-topic HTML files.

See **Web docs (client review pack)** in [`../rules.md`](../rules.md).
