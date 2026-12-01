# DTD — Web docs (client review pack)

HTML pack for **client review**. Open [`index.html`](index.html) in a browser.

## Included

- Admin provisioning & territory assignment ask  
- Client decisions / chat log  
- Architecture & data ownership  
- Glossary · Environments · Stakeholders  
- RAID (log + overview)  
- R&D (org hierarchy, manager/reps, cardinality, maps, critical-history)  
- Zito clarifications · Definition of done  

## Excluded

- **Sprints** (`docs/DTD/sprints/**`) — delivery-only  
- Internal-only R&D (e.g. `timezone-sync-cron-planning.md`)  
- Client-requirements binary uploads (PDF/DOCX stay in `client-requirements/`)

## Rebuild

Source of truth = Library markdown under `docs/DTD`. After editing those sources:

```bash
python3 docs/DTD/web-docs/build.py
```

Then run `~/Documents/projects/zito/sync-docs.sh` so the Documents mirror updates.

See **Web docs (client review pack)** in [`../rules.md`](../rules.md).
