"""Render the readable edition and its source-reader shell from pinned metadata."""

from hashlib import sha256
from html import escape
from datetime import datetime
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import quote

from explorer_views import breadcrumbs, map_overview, result_link, route_intro
from proof_editions import COMPARISON as COMPARE, ROUTES, SERNAU_PASS_UTC, VERIFICATION_URL as MIT
from sernau_readings import MARKDOWN
from site_release import replace_file

MAP, ROUTE, LIST, READER = (ROUTES['sernau'][name] for name in ('map', 'route', 'list', 'reader'))


def esc(value):
    return escape(str(value), quote=True)


def link(href, label, attrs=""):
    return f'<a href="{esc(href)}"{attrs}>{esc(label)}</a>'


def number(value):
    return f"{value:,}"


def provenance(record):
    origin = record.get("labelOrigin") or "Explorer wording"
    review = record.get("labelReview")
    if review == "reviewed":
        origin += " · source wording reviewed"
    elif review == "draft":
        origin += " · draft"
    evidence = record.get("labelEvidence") or []
    return link(evidence[0]["github"], origin) if evidence else esc(origin)


def group_row(group):
    return (
        f'<li data-group-row="{esc(group["id"])}">{link(group["href"], group["label"])}'
        f'<small><code>{esc(group["id"])}</code> · {number(group["moduleCount"])} '
        f'{"file" if group["moduleCount"] == 1 else "files"} · '
        f'{group["depth"]} group steps from Main</small></li>'
    )


def list_group_row(group):
    count = group['moduleCount']
    depth = group['depth']
    tree = group['id'].split('.')[0]
    color = {'New': 'var(--by)', 'Lib': 'var(--accent)'}.get(tree, 'var(--gold)')
    detail = f'{group["id"]} · {number(count)} {"file" if count == 1 else "files"}'
    end = f'{depth} group {"step" if depth == 1 else "steps"}'
    return f'<li data-group-row="{esc(group["id"])}">{result_link(group["href"], group["label"], detail, color, end)}</li>'


def module_row(module):
    reading = f'{link(module["readHref"], "Read this file")} · ' if "readHref" in module else ""
    return (
        f'<li data-module-row="{esc(module["name"])}">{link(module["href"], module["label"])}'
        f'<small><code>{esc(module["name"])}.lean</code> · {module["depth"]} module steps · '
        f'{reading}{link(module["github"], "Pinned source")}</small></li>'
    )


def overview_content(data, *, home=False):
    groups, edition = data["groups"], data["edition"]
    total = edition["totals"]
    readme = f'{edition["repository"]}/blob/{edition["revision"]}/grh/README.md'
    guide = next(doc["github"] for doc in edition["documents"] if doc["id"] == "guide")
    theorem = next(t for t in data["theorems"] if t["name"] == "riemannHypothesis")
    stats = [
        (label, number(total[key]))
        for label, key in (("Source groups", "groups"), ("Lean files", "modules"), ("File imports", "moduleEdges"))
    ]
    title = 'The <em>Lean</em> proof of the Riemann hypothesis, mapped' if home else 'Sernau’s <em>readable</em> Lean proof'
    introduction = (
        'Explore Luke Sernau’s readable rewriting of Levent Alpöge’s proof, or switch to the original archive map.'
        if home else 'Luke Sernau, colleagues at Anthropic and Claude rewrote Levent Alpöge’s argument in readable Lean.'
    )
    browse = [
        (MAP, "Sernau readable map"), (LIST, "Browse readable groups and files"),
        (ROUTE, "Follow the readable route"), (theorem["href"], "Read the readable main theorem"),
    ]
    if home:
        browse.extend([
            ("/alpoge/", "Alpöge original map"), ("/list/", "Browse original clusters"),
            ("/route/", "Follow the original route"), (theorem["editions"]["original"]["href"], "Read the original main theorem"),
            ("/learn/", "Learning path"), ("/proof-in-numbers/#community-proof-size", "Track community proof size"),
        ])
    browse.append((COMPARE, "Compare all three editions"))
    browse_links = "".join(f'<li>{link(href, label)}</li>' for href, label in browse)
    actions = (
        '<div class="cta">'
        f'{link(theorem["href"], "Read the main theorem →", ' class="btn primary"')} '
        f'{link(ROUTE, "Proof route", ' class="btn"')}</div>'
    )
    body = f"""
  <h2>Read the graph</h2>
  <p>Each dot is a Lean file. Select a dot to see its direct imports, or select a group label to see its files and connections. An arrow points from the importing file to the file it imports.</p>
  <p class="meta">Zoom in for more labels. With a keyboard, Tab to a group, then use the arrow keys to move between its files and Enter to select.</p>
  <p>The readable release contains {number(total["physicalLines"])} physical lines under <code>grh/src/</code>. The pinned README gives its code-line estimate.</p>
  <p class="meta">Andrew Sutherland’s paranoid Comparator run passed on {datetime.fromisoformat(SERNAU_PASS_UTC).strftime('%-d %B %Y at %H:%M:%S UTC')}. {link(MIT, "Independent verification record")}.</p>
  <h2>Explore the proof</h2>
  <ul class="rows">{browse_links}</ul>
  <p class="meta">{link(readme, "Pinned readable README")} · {link(guide, "Upstream reading guide")}</p>
  <h2 id="groups-title">Source groups</h2><ul class="rows">{"".join(group_row(g) for g in groups)}</ul>
"""
    home_intro = ("<p class=\"lede\">As of 4 Dec 2026, Alpöge's Lean proof of the Riemann hypothesis has been "
                  '<a href="/how-we-know/">machine-checked and independently re-checked</a> '
                  '(assuming the Lean kernel and checkers are free of bugs); no peer-reviewed paper has been announced, '
                  'and Clay still lists the problem as <a href="https://www.claymath.org/millennium/riemann-hypothesis/">"Active"</a>. '
                  "This map shows Luke Sernau's shorter, readable rewrite of that proof, which "
                  '<a href="https://math.mit.edu/~drew/shortgrh/">MIT\'s checks</a> also accepted. '
                  '<a href="/status/">Proof status →</a> · <a href="/alpoge/">Switch to Alpöge\'s original →</a></p>'
                  '<p>The Riemann hypothesis is a claim about where a famous function, the Riemann zeta function, equals zero. '
                  'It says that every "non-trivial" zero lies on one straight line. '
                  '<a href="/what-is-the-riemann-hypothesis/#simple">Riemann hypothesis explained simply →</a></p>' if home else None)
    return map_overview(edition='Sernau readable', title=title, lede=introduction, stats=stats,
                        peek_actions=actions, desktop_actions=f'<div class="dk">{actions}</div>',
                        verification=f'<a class="mstatus" href="{MIT}"><i></i>Comparator passed <span>· verification ›</span></a>',
                        body=body, id='map-detail', opening=home_intro)



def map_filters(data):
    depths = range(data["edition"]["totals"]["maxGroupDepth"] + 1)
    options = ''.join(f'<option value="{d}">{d}</option>' for d in depths)
    return f"""
<div class="sr-map-selects">
  <label>Source tree <select id="tree" aria-controls="map-graph map-count" disabled><option value="">All groups</option><option value="main">Entry files</option><option value="new">Argument · New</option><option value="lib">Background · Lib</option></select></label>
  <label>Group steps <select id="depth" aria-controls="map-graph map-count" disabled><option value="">Any distance</option>{options}</select></label>
  <label>Colour <select id="colour" aria-controls="map-graph" disabled><option value="tree">Source tree</option><option value="depth">Group distance</option></select></label>
</div>
<p id="map-count" role="status"></p>
<div id="map-legend" aria-label="File colours"></div>"""


def source_provenance(edition):
    docs = " · ".join(link(d["href"], d["label"]) for d in edition["documents"] if d["id"].lower() in ("license", "notice", "attribution"))
    upstream = f'{edition["repository"]}/tree/{edition["revision"]}/{edition["sourceRoot"]}'
    mathlib = edition["mathlibRevision"]
    return (
        f'<p><strong>Sernau readable</strong> · <code>{esc(edition["sourceRoot"])}</code> · '
        f'{link(upstream, edition["revision"][:12], f' title="{esc(edition["revision"])}"')} · {esc(edition["leanToolchain"])} · '
        f'{link("https://github.com/leanprover-community/mathlib4/tree/" + mathlib, "Mathlib " + mathlib[:8])}</p>'
        f'<p>{link(MIT, "Independent verification")} · {link(COMPARE, "Edition comparison")}'
        f'{(" · " + docs) if docs else ""} · {link("/api/editions.json", "Edition data")}</p>'
    )


def edge_list(group, neighbors, data, incoming):
    groups = {g["id"]: g for g in data["groups"]}
    edges = {(e["from"], e["to"]): e["evidence"] for e in data["edges"]}
    items = []
    for other in neighbors:
        left, right = (other, group["id"]) if incoming else (group["id"], other)
        evidence = edges[(left, right)]
        examples = "".join(
            f'<li>{link(e["href"], e["from"] + " → " + e["to"])} '
            f'<small>{link(e["github"], "Pinned line " + str(e["line"]))}</small></li>'
            for e in evidence
        )
        items.append(
            f'<li><details><summary><code>{esc(other)}</code><small>{number(len(evidence))} '
            f'{"file import" if len(evidence) == 1 else "file imports"}</small></summary>'
            f'<p>{link(groups[other]["href"], groups[other]["label"] + " →")}</p>'
            f'<ul class="sr-rows sr-evidence">{examples}</ul></details></li>'
        )
    return f'<ul class="sr-edge-list">{"".join(items)}</ul>' if items else '<p class="sr-muted">None among the readable groups.</p>'


def cites_count(n):
    """The count on a group page's guide row: how many of the group's files the guide cites."""
    return f"{number(n)} {'file' if n == 1 else 'files'}" if n else ""


def guide_rows(resources, md=False):
    """The guides that cite a group, one row each: 'short name · title' as the link, the file count at the right.
    resources: (href, short name, title, files cited; 0 = listed by hand, no count)."""
    if md:
        return "\n".join(f"- [{short} · {title}]({href})" + (f" · {cites_count(n)}" if n else "") for href, short, title, n in resources)
    rows = "".join(
        f'<li><a href="{esc(href)}"><span class="t">{esc(short)} · {esc(title)}</span>'
        + (f'<span class="end">{cites_count(n)}</span>' if n else "") + "</a></li>"
        for href, short, title, n in resources)
    return f'<ul class="rows sr-guide-rows">{rows}</ul>'


def group_content(group, data, share_slot, resources, reading):
    groups = {g["id"]: g for g in data["groups"]}
    modules = [data["modules"][name] for name in group["modules"]]
    route = " <span aria-hidden=\"true\">→</span> ".join(link(groups[name]["href"], name) for name in group["route"])
    folder = group["id"].split(".")[0]
    scope = {
        "New": "The upstream project puts the argument and its setup under New.",
        "Lib": "The upstream project puts background and supporting material under Lib.",
    }.get(folder, "One of the readable project’s two entry modules.")
    overview = reading_section("Group overview", reading) + "\n" if reading else ""
    return f"""
{breadcrumbs([('Sernau readable', MAP), ('Source group', '')])}
<section class="sr-subhero">
  <div class="eyebrow">Sernau readable · Source group</div>
  <h1>{esc(group["label"])}</h1>
  <p><code>{esc(group["id"])}</code> · {provenance(group)}</p>
  <p>{scope}</p>
  <p class="sr-actions">{link(MAP + "?group=" + quote(group["slug"]), "Locate on the map →", ' class="sr-primary"')}</p>
  <div class="sr-guides"><h2>Guides that cite this group</h2>{guide_rows(resources)}</div>
  <p class="meta">{link("/status/#shorter-editions", "Verification of the shorter editions")}</p>
  {share_slot}
</section>
<div class="sr-overview-notes">
  <section class="sr-card">
    <h2>Shortest group route from Main</h2><p class="sr-route-chain">{route or "No group route from Main."}</p>
    <p>{number(group["depth"])} group steps</p>
  </section>
  <section class="sr-card">
    <h2>Reach through file imports</h2>
    <p>{number(group["moduleCount"])} member files · {number(group["reach"])} other readable files reachable from its members.</p>
  </section>
</div>
{overview}<div class="sr-group-layout">
  <section class="sr-card">
    <h2>Member modules</h2>
    <ul class="sr-rows">{"".join(module_row(m) for m in modules)}</ul>
  </section>
  <div>
    <section class="sr-card"><h2>Imports</h2>{edge_list(group, group["imports"], data, False)}</section>
    <section class="sr-card"><h2>Imported by</h2>{edge_list(group, group["importers"], data, True)}</section>
  </div>
</div>"""


def reading_section(title, record):
    return f'<section class="sr-card sr-reading"><h2>{esc(title)}</h2>{record["html"]}</section>'


def reading_resources(record, guides):
    return [guides[slug] for slug in record["outsideReadings"]]


def static_reading(module, group, record, modules, resources):
    name = module["name"]
    links = [(module["href"], "Open interactive viewer"), (module["raw"], "Raw Lean source"),
             (module["github"], "Pinned source")]
    header = f"""
{breadcrumbs([('Sernau readable', MAP), (group["id"], group["href"]), ('File reading', '')])}
<section class="sr-subhero">
  <h1>{esc(module["label"])}</h1>
  <p><code>{esc(name)}.lean</code></p>
  <p class="sr-actions">{link(*links[0], ' class="sr-primary"')}
    <span>{" · ".join(link(href, label) for href, label in links[1:])}</span></p>
</section>"""
    body = [header]
    if record["html"]:
        body.append(reading_section("Reading", record))
    mirror = [
        f'`{name}.lean` · [{group["id"]}]({group["href"]})',
        " · ".join(f"[{label}]({href})" for href, label in links),
        "## Reading",
        record["markdown"],
    ]
    if record.get("remainder") and record["remainder"]["text"].strip():
        rest = record["remainder"]
        body.append(f'<details class="sr-card sr-reading"><summary>Rest of upstream introduction</summary>'
                    f'{MARKDOWN.render(rest["text"])}<p>{link(rest["github"], "Pinned source lines")}</p></details>')
    headlined = {entry["name"] for entry in record["headlineTheorems"]}
    if headlined:
        statements = []
        mirror.append("## Main theorem statements")
        for entry in record["headlineTheorems"]:
            declaration, line = entry["name"], entry["line"]
            pinned = f'[Pinned line {line}]({entry["github"]})'
            related = " · ".join(f'[`{ref["name"]}`]({ref["href"]})' for ref in entry["references"])
            summary = (f'{entry["statement"]}\n\n'
                       f'[`{declaration}`]({entry["href"]}) · {pinned}\n\n'
                       f'Uses {related}')
            statements.append(
                f'<li class="sr-read-anchor" id="{esc(declaration)}">'
                f'<h3 id="L{line}" class="sr-read-anchor">{esc(entry["label"])}</h3>{MARKDOWN.render(summary)}</li>'
            )
            mirror.extend([f'### {entry["label"]}', summary])
        body.append(f'<section class="sr-card sr-reading"><h2>Main theorem statements</h2>'
                    f'<ul class="sr-rows">{"".join(statements)}</ul></section>')

    declarations = []
    mirror.append("## Declarations")
    for decl in record["declarations"]:
        declaration, line = decl["name"], decl["line"]
        anchors = "" if declaration in headlined else f' id="{esc(declaration)}"'
        line_anchor = "" if declaration in headlined else f' id="L{line}"'
        title = f'[`{declaration}`]({decl["href"]}) · [Pinned line {line}]({decl["github"]})'
        signature = f'```lean\n{decl["signature"]}\n```'
        source_links = MARKDOWN.render(title)
        declarations.append(
            f'<li class="sr-read-anchor"{anchors}><div class="sr-read-anchor"{line_anchor}>'
            f'{source_links}</div>{MARKDOWN.render(signature)}</li>'
        )
        mirror.extend([title, signature])
    body.append(f'<section class="sr-card sr-reading"><h2>Declarations</h2>'
                f'<ul class="sr-rows">{"".join(declarations)}</ul></section>')

    chain = [f'`{name}`']
    for step in record["routeToMain"][:-1]:
        importer, line = step["importer"], step["line"]
        chain.append(f'[`{importer}`]({modules[importer]["href"]}#L{line}) '
                     f'([pinned import]({step["github"]}))')
    route = " → ".join(chain)
    body.append(f'<section class="sr-card sr-reading"><h2>Import route to Main</h2>{MARKDOWN.render(route)}</section>')
    mirror.extend(["## Import route to Main", route])
    if resources:
        outside = "\n".join(f"- [{label}]({href})" for href, label in resources)
        body.append(f'<section class="sr-card sr-reading"><h2>Outside reading</h2>{MARKDOWN.render(outside)}</section>')
        mirror.extend(["## Outside reading", outside])
    return "\n".join(body), "\n\n".join(mirror)


def route_content(data):
    main = next(theorem for theorem in data["theorems"] if theorem["name"] == "riemannHypothesis")
    refs = {r["name"]: r for r in main["references"]}
    implication, bound = refs["New.zeta_zeros_on_line"], refs["New.grh"]
    first, second, third = (data["modules"][m] for m in ("Main", "New.Main", "New.Reduction.OneSidedBound"))
    pins = [main, implication, bound]
    steps = [
        (first, "State classical RH", "The top-level theorem applies New.zeta_zeros_on_line to New.grh."),
        (second, "Go from a zero-free half-plane to the critical line",
         "The implication takes a nonvanishing hypothesis in the half-plane Re(s) > ½ and concludes classical RH."),
        (third, "Prove the half-plane nonvanishing result",
         "New.grh supplies the nonvanishing input used by the first step."),
    ]
    cards = "".join(
        f'<li class="sr-card"><p class="sr-kicker">{esc(module["name"])}.lean</p><h2>{esc(title)}</h2>'
        f'<p>{esc(description)}</p><p class="sr-actions">'
        f'{link(pin["href"], pin["name"], " class=\"sr-primary\"")}'
        f'{link(pin["github"], "Pinned line " + str(pin["line"]))}</p></li>'
        for (module, title, description), pin in zip(steps, pins)
    )
    groups = data["groups"]
    depths = "".join(
        f'<li><p><b>{d}</b> {"group step" if d == 1 else "group steps"} · {len(items)} '
        f'{"group" if len(items) == 1 else "groups"}</p><ul class="sr-rows">'
        f'{"".join(group_row(g) for g in items)}</ul></li>'
        for d in range(data["edition"]["totals"]["maxGroupDepth"] + 1)
        for items in [[g for g in groups if g["depth"] == d]]
    )
    theorem_links = "".join(
        f'<li>{link(t["href"], t["label"])}<small><code>{esc(t["name"])}</code></small></li>'
        for t in data["theorems"]
    )
    return f"""
{route_intro('Sernau readable', 'Route', 'From the theorem to its dependencies', 'Start with classical RH and follow the two named references in its Lean proof.')}
<ol class="sr-route-cards route-steps">{cards}</ol>
<section class="sr-card">
  <h2>The file import path</h2>
  <p class="sr-route-chain">{link(first["href"], first["name"])} → {link(second["href"], second["name"])} → {link(third["href"], third["name"])}</p>
  <p>{link(first["href"] + "#L2", "Main import at line 2")} · {link(second["href"] + "#L1", "New.Main import at line 1")}</p>
  <p>The arrows in this path mark imports. The steps above mark named declarations in those files.</p>
</section>
<section class="sr-card">
  <h2>Five statements in Main</h2><ul class="sr-rows sr-columns">{theorem_links}</ul>
</section>
<section class="sr-card">
  <h2>Group distance from Main</h2>
  <p>Each ring counts one group import step. The deepest module is {data["edition"]["totals"]["maxModuleDepth"]} module import steps from Main.</p>
  <div id="route-rings" hidden></div>
  <ol class="sr-depth-list" id="depth-list">{depths}</ol>
</section>"""


def list_content(data):
    return f"""
{breadcrumbs([('Sernau readable', MAP), ('List', '')])}
<div class="eyebrow">Sernau readable · List view</div>
<h1 id="lv-h" tabindex="-1">Groups and Lean files</h1>
<p class="meta">Browse {len(data["groups"])} groups or search the {len(data["modules"])} project files by English label or Lean name.</p>
<form class="sr-list-controls lv-ctl" action="{LIST}" hidden
  data-max-group-depth="{data["edition"]["totals"]["maxGroupDepth"]}"
  data-max-module-depth="{data["edition"]["totals"]["maxModuleDepth"]}">
  <label for="list-query"><span class="sr-screen">Filter by name or topic</span> <input type="search" id="list-query" name="q" data-clarity-mask="true" placeholder="Filter groups or Lean files…" autocomplete="off"></label>
  <label for="list-level">Show <select id="list-level" name="show"><option value="groups">Groups</option><option value="files">Files</option></select></label>
  <label for="list-tree">Source tree <select id="list-tree" name="tree"><option value="">All</option><option value="main">Entry files</option><option value="new">Argument · New</option><option value="lib">Background · Lib</option></select></label>
  <label for="list-depth">Distance <select id="list-depth" name="depth"><option value="">Any distance</option></select></label>
  <label for="list-sort">Order <select id="list-sort" name="order"><option value="depth">By distance</option><option value="folder">By source folder</option><option value="name">By name</option></select></label>
</form>
<p class="meta lv-n" id="list-count" role="status" hidden></p>
<section class="lv-out"><ul class="rows" id="list-rows">{"".join(list_group_row(g) for g in data["groups"])}</ul></section>
<p class="sr-muted">Source folder and import distance are available for every file. Field, era, level, new-work and guide-match filters have no readable-edition dataset.</p>"""


def reader_content(data):
    pins = "".join(f'<li>{link(t["github"], t["label"] + " (pinned source)")}</li>' for t in data["theorems"])
    return f"""
<section id="reader" aria-busy="true" aria-label="Lean source workspace">
  <div class="lx-miss">
    <p class="sr-kicker">Sernau readable · Lean source</p>
    <h1 id="file-title">Lean source reader</h1>
    <p id="reader-status" class="meta" role="status"></p>
    <p>{link(MAP, "Sernau map")} · {link(LIST, "Browse Lean files")}</p>
    <noscript><p>Use JavaScript to open a file in the reader, or follow the
    {link(ROUTE, "classical RH route")} for pinned sources.</p><ul class="rows">{pins}</ul></noscript>
  </div>
</section>"""


def readable_card(out, groups, edition):
    from PIL import ImageDraw
    from og_cards import GOLD, FG, FG2, background, font, star

    revision, totals = edition['revision'], edition['totals']
    img = background(GOLD, int(revision[:8], 16))
    canvas = ImageDraw.Draw(img)
    canvas.text((75, 82), "RH LEAN EXPLORER  /  SERNAU READABLE", font=font("semi", 25), fill=GOLD)
    canvas.text((75, 161), "The shorter Riemann", font=font("serif", 69), fill=FG)
    canvas.text((75, 247), "hypothesis proof", font=font("serif", 69), fill=FG)
    canvas.text((79, 380), "A source map of the readable Lean edition", font=font("reg", 31), fill=FG2)
    canvas.text((79, 472), f'{totals["modules"]:,} Lean files   ·   {totals["groups"]:,} source groups   ·   {revision[:8]}',
                font=font("med", 23), fill=GOLD)
    cx, cy = 1000, 225
    star(canvas, cx, cy, 16, GOLD)
    from math import cos, sin, tau
    for depth in range(1, max(g["depth"] for g in groups) + 1):
        ring = [g for g in groups if g["depth"] == depth]
        r = depth * 26
        canvas.circle((cx, cy), r, outline=(67, 72, 103), width=1)
        for i in range(len(ring)):
            angle = tau * (i / len(ring) + depth / 9)
            x, y = cx + r * cos(angle), cy + r * sin(angle)
            canvas.circle((x, y), 3, fill=(115, 201, 188))
    dest = out / "og" / "sernau.png"
    dest.parent.mkdir(exist_ok=True)
    with TemporaryDirectory(prefix='sernau-card-') as tmp:
        rendered = Path(tmp) / dest.name
        img.quantize(colors=256).save(rendered, optimize=True)
        if not dest.is_file() or dest.read_bytes() != rendered.read_bytes():
            replace_file(rendered, dest)
    return "/og/sernau.png?v=" + sha256(dest.read_bytes()).hexdigest()[:10]


def build_sernau_pages(data, render, *, share_slot, group_guides, group_cites, group_shorts):
    """Supply the shared writer with readable page content and its Markdown mirrors."""
    groups_md = "\n".join(f'- [{g["label"]}]({g["href"]}) · `{g["id"]}`' for g in data["groups"])
    totals = data["edition"]["totals"]
    render(
        MAP, "Sernau readable · Map of the Riemann hypothesis proof",
        f'Explore Luke Sernau’s readable Lean rewrite in {totals["groups"]:,} source groups, trace file imports, and open the pinned proofs.',
        "map", overview_content(data),
        f"[Follow the classical RH route]({ROUTE}) · [Browse groups and Lean files]({LIST}) · [Compare editions]({COMPARE})\n\n"
        f'{number(totals["modules"])} Lean files and {number(totals["moduleEdges"])} direct project-internal module imports at the readable revision.\n\n'
        f'## Source groups\n\n{groups_md}',
    )
    render(
        ROUTE, "Sernau readable · Route from Main", "Trace classical RH to its two named dependencies in the readable Lean edition.",
        "route", route_content(data),
        "\n".join(
            f'- [{t.get("label", t["name"])}]({t["href"]}) · [Pinned Lean line {t["line"]}]({t["github"]})'
            for t in [data["theorems"][0], *data["theorems"][0]["references"]]
        ),
    )
    render(
        LIST, "Sernau readable · Groups and Lean files", "A text index of the readable edition’s groups and Lean files.",
        "list", list_content(data), groups_md, noindex=True,
    )
    groups = {group["id"]: group for group in data["groups"]}
    for group in groups.values():
        reading = data["readings"]["groups"].get(group["id"])
        guides = group_guides.get(group["id"], {})
        cites = group_cites.get(group["id"], {})   # guide slug -> how many of this group's files it cites (0: no file list)
        shorts = group_shorts.get(group["id"], {})
        resources = [(href, shorts[slug], label, cites.get(slug, 0)) for slug, (href, label) in guides.items()]   # already in page order
        resources_md = ("## Guides that cite this group\n\n" + guide_rows(resources, True)
                        + "\n\n[Verification of the shorter editions](/status/#shorter-editions)")
        members = []
        for name in group["modules"]:
            module = data["modules"][name]
            read = f' · [Read this file]({module["readHref"]})' if "readHref" in module else ""
            members.append(f'- [{module["label"]}]({module["href"]}) · `{name}`{read} · [Pinned source]({module["github"]})')
        summary_md = f'\n\n## Group overview\n\n{reading["markdown"]}' if reading else ""
        render(
            group["href"], f'{group["label"]} · Sernau readable',
            f'{group["id"]} is a readable-edition source group with {group["moduleCount"]} Lean files.',
            "group", group_content(group, data, share_slot, resources, reading),
            f"{resources_md}{summary_md}\n\n## Member modules\n\n" + "\n".join(members),
        )
    for name, record in data["readings"]["files"].items():
        module = data["modules"][name]
        group = groups[module["group"]]
        guides = reading_resources(record, group_guides.get(group["id"], {}))
        body, mirror = static_reading(module, group, record, data["modules"], guides)
        render(module["readHref"], f"{name}.lean · Sernau readable",
               f"Read {name}.lean with pinned declarations and the import route to Main.", "read", body, mirror)
    render(
        READER, "Lean source reader · Sernau readable", "Read the pinned Lean files of the Sernau readable edition.",
        "reader", reader_content(data), noindex=True,
    )
