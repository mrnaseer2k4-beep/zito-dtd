#!/usr/bin/env python3
"""Build client-facing HTML under docs/DTD/web-docs from Library markdown sources.

Topic pages still skip sprint markdown. The Sprints readout is a hash route
that reads web-docs/metadata.json (tasks plus tag colors). Re-run after source
doc changes (see docs/DTD/rules.md).
"""

from __future__ import annotations

import html
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DTD = Path(os.environ.get("DTD_DOCS_ROOT", ROOT.parent / "zito" / "docs" / "DTD"))

# slug -> (source relative to DTD, nav title, short blurb)
# Maps page: client summary first, R&D second. Homepage links here.
TABBED: dict[str, tuple[tuple[str, str, str], ...]] = {
    "rnd-maps-google-vs-mapbox": (
        ("client", "Client facing", "rnd/maps-mapbox-client-brief.md"),
        ("rnd", "R&D", "rnd/maps-google-vs-mapbox.md"),
    ),
}

PAGES: list[tuple[str, str, str, str]] = [
    (
        "rnd-maps-google-vs-mapbox",
        "rnd/maps-google-vs-mapbox.md",
        "Mapbox vs Google Maps",
        "Decision, 1 Dec demo, licensing cost, native-maps assumption. Client tab first; R&D second.",
    ),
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

# Hash route for each page. GitHub Pages only has to serve index.html.
HASH: dict[str, str] = {
    "rnd-maps-google-vs-mapbox": "mapbox",
    "admin-provisioning-assignment-flow": "admin",
    "client-decisions": "decisions",
    "architecture-data-ownership": "architecture",
    "glossary": "glossary",
    "environments": "environments",
    "stakeholders": "stakeholders",
    "raid-log": "raid",
    "raid-overview": "raid-overview",
    "rnd-org-control-hierarchy": "org",
    "rnd-manager-reps-territory-access": "manager-reps",
    "rnd-manager-rep-territory-cardinality": "cardinality",
    "rnd-critical-history-broker": "critical-history",
    "zito-clarifications": "clarifications",
    "definition-of-done": "definition-of-done",
}


def route_href(slug: str) -> str:
    return "#/" + HASH[slug]


# Source path fragment -> in-app hash (for rewriting markdown links)
LINK_MAP: dict[str, str] = {}
for slug, src, _t, _b in PAGES:
    href = route_href(slug)
    LINK_MAP[src] = href
    LINK_MAP[src.replace(".md", "")] = href
    LINK_MAP[Path(src).name] = href
    LINK_MAP[Path(src).stem] = href
    LINK_MAP[f"{slug}.html"] = href

# Extra aliases used in docs
LINK_MAP.update(
    {
        "client-decisions.md": route_href("client-decisions"),
        "../chats/client-decisions.md": route_href("client-decisions"),
        "chats/client-decisions.md": route_href("client-decisions"),
        "architecture-data-ownership.md": route_href("architecture-data-ownership"),
        "../architecture-data-ownership.md": route_href("architecture-data-ownership"),
        "glossary.md": route_href("glossary"),
        "../glossary.md": route_href("glossary"),
        "environments.md": route_href("environments"),
        "../environments.md": route_href("environments"),
        "stakeholders.md": route_href("stakeholders"),
        "../stakeholders.md": route_href("stakeholders"),
        "raid-log.md": route_href("raid-log"),
        "../raid/raid-log.md": route_href("raid-log"),
        "raid/raid-log.md": route_href("raid-log"),
        "org-control-hierarchy.md": route_href("rnd-org-control-hierarchy"),
        "manager-reps-territory-access.md": route_href("rnd-manager-reps-territory-access"),
        "manager-rep-territory-cardinality.md": route_href("rnd-manager-rep-territory-cardinality"),
        "maps-google-vs-mapbox.md": route_href("rnd-maps-google-vs-mapbox"),
        "maps-mapbox-client-brief.md": route_href("rnd-maps-google-vs-mapbox"),
        "critical-history-broker.md": route_href("rnd-critical-history-broker"),
        "draft-ask-admin-provisioning-assignment-flow.md": route_href("admin-provisioning-assignment-flow"),
        "zito-clarifications.md": route_href("zito-clarifications"),
        "definition-of-done.md": route_href("definition-of-done"),
        "timezone-sync-cron-planning.md": "#/",
        "rules.md": "#/",
        "../rules.md": "#/",
        "index.html": "#/",
        "offline-map-download-demo.md": route_href("rnd-maps-google-vs-mapbox"),
        "sprints/m2/offline-map-download-demo.md": route_href("rnd-maps-google-vs-mapbox"),
        "../sprints/m2/offline-map-download-demo.md": route_href("rnd-maps-google-vs-mapbox"),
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
            target = LINK_MAP[c]
            return target if target.startswith("#") else target + frag
        if c.endswith(".md") and c[:-3] in LINK_MAP:
            target = LINK_MAP[c[:-3]]
            return target if target.startswith("#") else target + frag
    # unknown internal .md -> leave as text anchor to index note
    if url.endswith(".md") or "/sprints/" in url or url.endswith(".html"):
        return "#/"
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
                if code_lang == "mermaid":
                    out.append(f'<div class="chart">{body}</div>')
                else:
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


SPRINTS_SECTION = """
<section data-route="sprints" data-title="Sprints" hidden>
    <div class="hero">
      <div class="badge">Delivery</div>
      <h1>Sprints</h1>
      <p>One folder tab per sprint. Each item is a card. The check stays on the task name. Details, tags, and acceptance stay in the accordion until you open it. Colors come from <code>metadata.json</code>.</p>
    </div>
    <div id="sprints-app" data-metadata="metadata.json">
      <p class="note">Loading sprint metadata…</p>
    </div>
</section>
"""


def page_shell(title: str, body: str, *, is_index: bool = False, tabs: bool = False) -> str:
    if tabs:
        crumb = '<nav class="crumb" aria-label="Sections"><a href="#/">All topics</a> · <a href="#/sprints">Sprints</a></nav>'
    elif is_index:
        crumb = '<div class="crumb">Client review pack</div>'
    else:
        crumb = '<div class="crumb"><a href="#/">All topics</a></div>'
    brand = "#/" if tabs else "index.html#/"
    return (
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)} · DTD</title>
  <link rel="stylesheet" href="styles.css?v=4">
</head>
<body>
  <div class="wrap">
    <header class="topbar">
      <a class="brand" href="{brand}">DTD <span>Web docs</span></a>
      {crumb}
    </header>
"""
        + body
        + """
    <footer class="footer">
      CodesOrbit · Zito DTD — client review pack. Topics rebuild with <code>python3 build.py</code>. Sprint colors and tasks are read from <code>metadata.json</code>.
    </footer>
  </div>
"""
        + tab_script(tabs)
        + ('<script src="sprints.js"></script>\n' if tabs else "")
        + "</body>\n</html>\n"
    )


def tab_script(enabled: bool) -> str:
    if not enabled:
        return ""
    return """
<script>
document.querySelectorAll("[data-tabs]").forEach(function (root) {
  var tabs = root.querySelectorAll('[role="tab"]');
  var panels = root.querySelectorAll('[role="tabpanel"]');
  tabs.forEach(function (tab) {
    tab.addEventListener("click", function () {
      var id = tab.getAttribute("aria-controls");
      tabs.forEach(function (t) { t.setAttribute("aria-selected", t === tab ? "true" : "false"); });
      panels.forEach(function (p) { p.hidden = p.id !== id; });
    });
  });
});
</script>
"""


def render_tabs(slug: str) -> str:
    blocks = []
    buttons = []
    for index, (key, label, src) in enumerate(TABBED[slug]):
        path = DTD / src
        md = path.read_text(encoding="utf-8")
        panel_id = f"{slug}-{key}"
        selected = "true" if index == 0 else "false"
        hidden = "" if index == 0 else " hidden"
        buttons.append(
            f'<button type="button" role="tab" id="{panel_id}-tab" aria-selected="{selected}" aria-controls="{panel_id}">{html.escape(label)}</button>'
        )
        blocks.append(
            f'<div role="tabpanel" id="{panel_id}" aria-labelledby="{panel_id}-tab"{hidden}>\n{md_to_html(md)}\n</div>'
        )
    return (
        '<div class="tabs" data-tabs>\n'
        f'  <div class="tablist" role="tablist" aria-label="Mapbox vs Google Maps">\n    {"".join(buttons)}\n  </div>\n'
        + "\n".join(blocks)
        + "\n</div>"
    )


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


def spa_script() -> str:
    return """
<script src="https://cdn.jsdelivr.net/npm/mermaid@11.12.2/dist/mermaid.min.js"></script>
<script>
var chartsReady = false;
function drawCharts(root) {
  if (!root || root.hidden || !window.mermaid) return;
  var nodes = Array.prototype.slice.call(root.querySelectorAll(".chart:not([data-processed])"));
  if (!nodes.length) return;
  if (!chartsReady) {
    mermaid.initialize({ startOnLoad: false, securityLevel: "loose", theme: "neutral" });
    chartsReady = true;
  }
  requestAnimationFrame(function () {
    if (root.hidden || root.getBoundingClientRect().width === 0) return;
    mermaid.run({ nodes: nodes });
  });
}
function showRoute() {
  var raw = (location.hash || "").replace(/^#/, "").replace(/^\\//, "");
  var id = raw || "home";
  var known = false;
  var current = null;
  document.querySelectorAll("[data-route]").forEach(function (el) {
    var on = el.getAttribute("data-route") === id;
    if (on) { known = true; current = el; }
    el.hidden = !on;
  });
  if (!known) {
    document.querySelectorAll("[data-route]").forEach(function (el) {
      var on = el.getAttribute("data-route") === "missing";
      el.hidden = !on;
      if (on) current = el;
    });
  }
  drawCharts(current);
  window.scrollTo(0, 0);
}
window.addEventListener("hashchange", showRoute);
showRoute();
document.querySelectorAll("[data-tabs]").forEach(function (root) {
  var tabs = root.querySelectorAll('[role="tab"]');
  var panels = root.querySelectorAll('[role="tabpanel"]');
  tabs.forEach(function (tab) {
    tab.addEventListener("click", function () {
      var panelId = tab.getAttribute("aria-controls");
      tabs.forEach(function (t) { t.setAttribute("aria-selected", t === tab ? "true" : "false"); });
      panels.forEach(function (p) { p.hidden = p.id !== panelId; });
      var open = root.querySelector("#" + panelId);
      drawCharts(open);
    });
  });
});
</script>
"""


def write_404(redirects: dict[str, str]) -> None:
    pairs = ",\n".join(
        f'"{html.escape(name)}":"{html.escape(target)}"' for name, target in sorted(redirects.items())
    )
    body = """
    <div class="hero">
      <div class="badge">Not found</div>
      <h1>That page is not in the doc pack</h1>
      <p>The address does not match a topic. Known older links are sent back into the app.</p>
    </div>
    <article class="panel">
      <p><a href="index.html#/">Back to the docs</a></p>
    </article>
"""
    script = """
<script>
(function () {
  var routes = {
""" + pairs + """
  };
  var parts = location.pathname.split("/").filter(Boolean);
  var last = decodeURIComponent(parts[parts.length - 1] || "").split("?")[0];
  var hash = routes[last];
  if (!hash) return;
  var base = "/";
  if (location.hostname.endsWith("github.io") && parts.length > 1) base = "/" + parts[0] + "/";
  location.replace(location.origin + base + hash);
})();
</script>
"""
    doc = page_shell("Page not found", body, is_index=True)
    doc = doc.replace("</body>", script + "</body>")
    (ROOT / "404.html").write_text(doc, encoding="utf-8")
    print("wrote 404.html")


def build() -> None:
    for old in ROOT.glob("*.html"):
        old.unlink()

    cards: list[str] = []
    sections: list[str] = []
    redirects: dict[str, str] = {"index.html": "#/", "404.html": "#/"}
    for slug, route in HASH.items():
        redirects[f"{slug}.html"] = "#/" + route
        redirects[route] = "#/" + route
    redirects["sprints.html"] = "#/sprints"
    redirects["sprints"] = "#/sprints"

    for slug, src, title, blurb in PAGES:
        path = DTD / src
        if not path.exists():
            print(f"skip missing: {src}")
            continue
        route = HASH[slug]
        href = "#/" + route
        if slug in TABBED:
            body_html = render_tabs(slug)
            source_note = "Client summary first. R&amp;D comparison on the second tab."
        else:
            md = path.read_text(encoding="utf-8")
            md = strip_internal_sections(md, slug)
            body_html = md_to_html(md)
            source_note = f"Source: <code>{html.escape(src)}</code>"
        sections.append(
            f'<section data-route="{html.escape(route)}" data-title="{html.escape(title)}" hidden>\n'
            "    <div class=\"hero\">\n"
            "      <div class=\"badge\">Client review</div>\n"
            f"      <h1>{html.escape(title)}</h1>\n"
            f"      <p>{html.escape(blurb)} · {source_note}</p>\n"
            "    </div>\n"
            "    <article class=\"panel\">\n"
            + body_html
            + "\n    </article>\n</section>\n"
        )
        cards.append(
            f'<a class="card" href="{href}"><h2>{html.escape(title)}</h2><p>{html.escape(blurb)}</p></a>'
        )
        print(f"section #{route}")

    cards.insert(
        0,
        '<a class="card" href="#/sprints"><h2>Sprints</h2><p>M1 Foundation and M2 Territories. Task cards, acceptance, and tag colors.</p></a>',
    )
    sections.append(SPRINTS_SECTION.strip())

    home = """
    <section data-route="home" data-title="Client review pack">
    <div class="hero">
      <div class="badge">Zito DTD</div>
      <h1>Client review — web docs</h1>
      <p>One page for client review. Open a topic below, or the Sprints readout. The address after # is only for the browser, so GitHub Pages does not have to route it.</p>
    </div>
    <div class="note">Source markdown for topics is <code>zito/docs/DTD</code>. The Sprints page reads <code>metadata.json</code>. Rebuild topics with <code>python3 build.py</code> from <code>web-docs</code>.</div>
    <section class="decision">
      <div class="badge">Mapbox vs Google Maps</div>
      <h2>Map decision</h2>
      <p>CodesOrbit recommends <strong>Mapbox</strong> for the in-app map. Google Maps was the other option for that embedded map. It does not offer a supported way to download a custom offline territory pack.</p>
      <ul>
        <li><strong>Demo (1 Dec 2026, James):</strong> a Mapbox territory map that can be downloaded, with assigned-address markers listed on it.</li>
        <li><strong>James’s question — licensing cost:</strong> the Maps SDK is billed by monthly active users. It is free through 25,000 a month. About 50 reps in year 1 sits inside that tier, so the anticipated cost is about $0 / month. Offline basemap downloads are included. The Navigation SDK is not included.</li>
        <li><strong>Assumption:</strong> turn-by-turn navigation is handled by the phone’s native map apps (Google Maps or Apple Maps). The user leaves DTD.</li>
      </ul>
      <p><a href="#/mapbox">Open Mapbox vs Google Maps</a> — client-facing tab first, R&amp;D tab second.</p>
    </section>
    <div class="grid">
      """ + "".join(cards) + """
    </div>
    </section>
    <section data-route="missing" hidden>
      <div class="hero">
        <div class="badge">Not found</div>
        <h1>That topic is not in the pack</h1>
        <p><a href="#/">Back to all topics</a></p>
      </div>
    </section>
"""
    body = home + "\n" + "\n".join(sections)
    doc = page_shell("Client review pack", body, is_index=True, tabs=True)
    doc = doc.replace(tab_script(True), spa_script())
    (ROOT / "index.html").write_text(doc, encoding="utf-8")
    print("wrote index.html")
    write_404(redirects)


if __name__ == "__main__":
    build()
