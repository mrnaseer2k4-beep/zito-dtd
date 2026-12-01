#!/usr/bin/env python3
"""Build client-facing HTML under docs/DTD/web-docs from Library markdown sources.

Excludes sprints/. Re-run after source doc changes (see docs/DTD/rules.md).
"""

from __future__ import annotations

import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DTD = ROOT.parent

# slug -> (source relative to DTD, nav title, short blurb)
PAGES: list[tuple[str, str, str, str]] = [
    (
        "admin-provisioning-assignment-flow",
        "chats/draft-ask-admin-provisioning-assignment-flow.md",
        "Admin provisioning & territory assignment",
        "Client ask — who uses the app, Admin later, manager assignment rules",
    ),
    (
        "client-decisions",
        "chats/client-decisions.md",
        "Client decisions & chat log",
        "Requirements and decisions from Mattermost / client chat",
    ),
    (
        "architecture-data-ownership",
        "architecture-data-ownership.md",
        "Architecture & data ownership",
        "Which system owns what (DTD, ZiP, Beck)",
    ),
    (
        "glossary",
        "glossary.md",
        "Glossary",
        "Shared terminology (DTD, ZiP, Beck, …)",
    ),
    (
        "environments",
        "environments.md",
        "Environments",
        "Staging backend URL / health for the field app",
    ),
    (
        "stakeholders",
        "stakeholders.md",
        "Stakeholders",
        "Zito and CodesOrbit contacts",
    ),
    (
        "raid-log",
        "raid/raid-log.md",
        "RAID log",
        "Risks, assumptions, issues, dependencies",
    ),
    (
        "raid-overview",
        "raid/README.md",
        "RAID overview",
        "How the global RAID log is maintained",
    ),
    (
        "rnd-org-control-hierarchy",
        "rnd/org-control-hierarchy.md",
        "R&D — Org control hierarchy",
        "Contractor boundary; manager and rep roles",
    ),
    (
        "rnd-manager-reps-territory-access",
        "rnd/manager-reps-territory-access.md",
        "R&D — Manager / reps / territories",
        "DTD-owned roster; ZiP auth; reassignment",
    ),
    (
        "rnd-manager-rep-territory-cardinality",
        "rnd/manager-rep-territory-cardinality.md",
        "R&D — Manager / rep / territory cardinality",
        "How many managers, reps, territories relate",
    ),
    (
        "rnd-maps-google-vs-mapbox",
        "rnd/maps-google-vs-mapbox.md",
        "R&D — Maps (Google vs Mapbox)",
        "CodesOrbit Mapbox recommendation",
    ),
    (
        "rnd-critical-history-broker",
        "rnd/critical-history-broker.md",
        "R&D — Critical-history delivery",
        "Audit bus options (gated on capacity / retention)",
    ),
    (
        "zito-clarifications",
        "zito-clarifications.md",
        "Zito clarifications",
        "Accepted product clarifications",
    ),
    (
        "definition-of-done",
        "definition-of-done.md",
        "Definition of done",
        "Shared acceptance bar",
    ),
]

# Source path fragment -> web slug (for rewriting markdown links)
LINK_MAP: dict[str, str] = {}
for slug, src, _t, _b in PAGES:
    LINK_MAP[src] = f"{slug}.html"
    LINK_MAP[src.replace(".md", "")] = f"{slug}.html"
    LINK_MAP[Path(src).name] = f"{slug}.html"
    LINK_MAP[Path(src).stem] = f"{slug}.html"

# Extra aliases used in docs
LINK_MAP.update(
    {
        "client-decisions.md": "client-decisions.html",
        "../chats/client-decisions.md": "client-decisions.html",
        "chats/client-decisions.md": "client-decisions.html",
        "architecture-data-ownership.md": "architecture-data-ownership.html",
        "../architecture-data-ownership.md": "architecture-data-ownership.html",
        "glossary.md": "glossary.html",
        "../glossary.md": "glossary.html",
        "environments.md": "environments.html",
        "../environments.md": "environments.html",
        "stakeholders.md": "stakeholders.html",
        "../stakeholders.md": "stakeholders.html",
        "raid-log.md": "raid-log.html",
        "../raid/raid-log.md": "raid-log.html",
        "raid/raid-log.md": "raid-log.html",
        "org-control-hierarchy.md": "rnd-org-control-hierarchy.html",
        "manager-reps-territory-access.md": "rnd-manager-reps-territory-access.html",
        "manager-rep-territory-cardinality.md": "rnd-manager-rep-territory-cardinality.html",
        "maps-google-vs-mapbox.md": "rnd-maps-google-vs-mapbox.html",
        "critical-history-broker.md": "rnd-critical-history-broker.html",
        "draft-ask-admin-provisioning-assignment-flow.md": "admin-provisioning-assignment-flow.html",
        "zito-clarifications.md": "zito-clarifications.html",
        "definition-of-done.md": "definition-of-done.html",
        # drop internal / sprint / rules targets from client pack
        "timezone-sync-cron-planning.md": "index.html",
        "rules.md": "index.html",
        "../rules.md": "index.html",
        # sprint demo note stays out of pack; send readers to maps R&D
        "offline-map-download-demo.md": "rnd-maps-google-vs-mapbox.html",
        "sprints/m2/offline-map-download-demo.md": "rnd-maps-google-vs-mapbox.html",
        "../sprints/m2/offline-map-download-demo.md": "rnd-maps-google-vs-mapbox.html",
    }
)


def inline_format(text: str) -> str:
    # code
    text = re.sub(r"`([^`]+)`", lambda m: f"<code>{html.escape(m.group(1))}</code>", text)
    # bold
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    # italic
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)
    # links [text](url)
    def repl_link(m: re.Match[str]) -> str:
        label, url = m.group(1), m.group(2)
        url = rewrite_href(url)
        return f'<a href="{html.escape(url, quote=True)}">{label}</a>'

    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl_link, text)
    return text


def rewrite_href(url: str) -> str:
    if url.startswith(("http://", "https://", "mailto:", "#")):
        return url
    # strip cursor store absolute-ish paths
    url = url.replace("/cursor/stores/self/docs/DTD/", "")
    url = re.sub(r"^(\.\./)+", "", url)
    # try basename and full relative
    candidates = [url, Path(url).name, url.split("#")[0], Path(url.split("#")[0]).name]
    frag = ""
    if "#" in url:
        frag = "#" + url.split("#", 1)[1]
        candidates = [c.split("#")[0] for c in candidates]
    for c in candidates:
        if c in LINK_MAP:
            return LINK_MAP[c] + frag
        if c.endswith(".md") and c[:-3] in LINK_MAP:
            return LINK_MAP[c[:-3]] + frag
    # unknown internal .md -> leave as text anchor to index note
    if url.endswith(".md") or "/sprints/" in url:
        return "index.html" + frag
    return url


def md_to_html(md: str) -> str:
    lines = md.replace("\r\n", "\n").split("\n")
    out: list[str] = []
    i = 0
    in_code = False
    code_lang = ""
    code_buf: list[str] = []
    list_type: str | None = None

    def close_list() -> None:
        nonlocal list_type
        if list_type:
            out.append(f"</{list_type}>")
            list_type = None

    while i < len(lines):
        line = lines[i]

        if line.startswith("```"):
            close_list()
            if not in_code:
                in_code = True
                code_lang = line[3:].strip()
                code_buf = []
            else:
                body = html.escape("\n".join(code_buf))
                cls = f' class="language-{html.escape(code_lang)}"' if code_lang else ""
                out.append(f"<pre><code{cls}>{body}</code></pre>")
                in_code = False
            i += 1
            continue

        if in_code:
            code_buf.append(line)
            i += 1
            continue

        # table block
        if "|" in line and i + 1 < len(lines) and re.match(r"^\s*\|?\s*:?-+:?\s*\|", lines[i + 1]):
            close_list()
            rows = []
            while i < len(lines) and "|" in lines[i]:
                raw = lines[i].strip()
                if re.match(r"^\|?\s*:?-+:?\s*\|", raw):
                    i += 1
                    continue
                cells = [c.strip() for c in raw.strip("|").split("|")]
                rows.append(cells)
                i += 1
            if rows:
                out.append("<table>")
                out.append("<thead><tr>" + "".join(f"<th>{inline_format(c)}</th>" for c in rows[0]) + "</tr></thead>")
                out.append("<tbody>")
                for row in rows[1:]:
                    out.append("<tr>" + "".join(f"<td>{inline_format(c)}</td>" for c in row) + "</tr>")
                out.append("</tbody></table>")
            continue

        if re.match(r"^#{1,6}\s+", line):
            close_list()
            level = len(line) - len(line.lstrip("#"))
            text = line[level:].strip()
            out.append(f"<h{level}>{inline_format(text)}</h{level}>")
            i += 1
            continue

        if re.match(r"^---+\s*$", line):
            close_list()
            out.append("<hr>")
            i += 1
            continue

        if re.match(r"^>\s?", line):
            close_list()
            quote = [re.sub(r"^>\s?", "", line)]
            i += 1
            while i < len(lines) and re.match(r"^>\s?", lines[i]):
                quote.append(re.sub(r"^>\s?", "", lines[i]))
                i += 1
            out.append("<blockquote><p>" + "<br>".join(inline_format(q) for q in quote) + "</p></blockquote>")
            continue

        m_ul = re.match(r"^[-*]\s+(.*)$", line)
        m_ol = re.match(r"^(\d+)\.\s+(.*)$", line)
        if m_ul or m_ol:
            kind = "ul" if m_ul else "ol"
            if list_type != kind:
                close_list()
                list_type = kind
                out.append(f"<{kind}>")
            item = m_ul.group(1) if m_ul else m_ol.group(2)
            out.append(f"<li>{inline_format(item)}</li>")
            i += 1
            continue

        if not line.strip():
            close_list()
            i += 1
            continue

        close_list()
        # paragraph (merge soft-wrapped? keep simple: one line = one p unless continuation)
        para = [line]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(
            r"^(#{1,6}\s+|```|---+\s*$|[-*]\s+|\d+\.\s+|>\s?|\|)", lines[i]
        ):
            para.append(lines[i])
            i += 1
        out.append("<p>" + inline_format(" ".join(para)) + "</p>")

    close_list()
    return "\n".join(out)


def page_shell(title: str, body: str, *, is_index: bool = False) -> str:
    crumb = "Client review pack" if is_index else '<a href="index.html">Client review pack</a>'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)} · DTD</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <div class="wrap">
    <header class="topbar">
      <a class="brand" href="index.html">DTD <span>Web docs</span></a>
      <div class="crumb">{crumb}</div>
    </header>
    {body}
    <footer class="footer">
      CodesOrbit · Zito DTD — generated for client review. Source of truth remains the Library markdown under docs/DTD (excluding sprints). Rebuild with <code>python3 build.py</code>.
    </footer>
  </div>
</body>
</html>
"""


def strip_internal_sections(md: str, slug: str) -> str:
    """Light client polish: drop Internal tracking blocks from the ask draft."""
    if slug == "admin-provisioning-assignment-flow":
        md = re.sub(r"\n---\n\n## Internal tracking[\s\S]*$", "\n", md)
        # Soften draft meta for client reading
        md = md.replace("# Draft — Client ask: admin provisioning + territory assignment flow",
                        "# Admin provisioning & territory assignment flow")
        md = re.sub(r"\*\*Status:\*\* Draft — ready to paste to Mattermost\s*", "", md)
    # environments: prefer client wording
    if slug == "environments":
        md = md.replace("NestJS DTD Sales API", "DTD Sales API")
        md = md.replace("branch `backend/`", "backend branch")
    return md


def build() -> None:
    cards = []
    for slug, src, title, blurb in PAGES:
        path = DTD / src
        if not path.exists():
            print(f"skip missing: {src}")
            continue
        md = path.read_text(encoding="utf-8")
        md = strip_internal_sections(md, slug)
        body_html = md_to_html(md)
        body = f"""
    <div class="hero">
      <div class="badge">Client review</div>
      <h1>{html.escape(title)}</h1>
      <p>{html.escape(blurb)} · Source: <code>{html.escape(src)}</code></p>
    </div>
    <article class="panel">
{body_html}
    </article>
"""
        (ROOT / f"{slug}.html").write_text(page_shell(title, body), encoding="utf-8")
        cards.append(
            f'<a class="card" href="{slug}.html"><h2>{html.escape(title)}</h2><p>{html.escape(blurb)}</p></a>'
        )
        print(f"wrote {slug}.html")

    index_body = f"""
    <div class="hero">
      <div class="badge">Zito DTD</div>
      <h1>Client review — web docs</h1>
      <p>Shareable HTML pack for client review. Sprint plans are intentionally excluded. Open a topic below, or start with the admin provisioning ask.</p>
    </div>
    <div class="note">These pages mirror Library markdown under <code>docs/DTD</code>. When source docs change, re-run <code>python3 docs/DTD/web-docs/build.py</code> (see <code>docs/DTD/rules.md</code>).</div>
    <div class="grid">
      {''.join(cards)}
    </div>
"""
    (ROOT / "index.html").write_text(page_shell("Client review pack", index_body, is_index=True), encoding="utf-8")
    print("wrote index.html")


if __name__ == "__main__":
    build()
