# Web docs moved

| Role | Path |
|------|------|
| **Markdown source of truth** | Project Library `docs/DTD/` → `/cursor/stores/self/docs/DTD/` (e.g. `docs/DTD/rnd/maps-mapbox-client-brief.md`) |
| **Documents mirror** | `~/Documents/projects/zito/docs/DTD/` |
| **Client HTML (edit/rebuild here)** | **`Github/zito-dtd/web-docs/`** — https://github.com/mrnaseer2k4-beep/zito-dtd |

```bash
# 1) Edit Library .md under docs/DTD/
# 2) Rebuild HTML:
cd Github/zito-dtd/web-docs
python3 build.py
# 3) Commit/push zito-dtd
```

See `docs/DTD/rules.md` — **Document locations**.