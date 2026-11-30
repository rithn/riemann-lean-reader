"""Remap the Adriazola original-archive guide (data/guide-refs/adriazola-reconstruction.tsv and its rows of
data/guide-decls.tsv.gz) to his current repository (G29b, 30 Nov 2026). Written once for that pin; rerun it only for a new one.

usage: uv run --no-project --with pymupdf python -I remap_adriazola.py <sources dir> <xref dir> <site modules.json> <lean src tree>
                                                                      <new repo dir> <new commit> <accepted.jsonl>
                                                                      <refs tsv> <decls tsv.gz> <report.json>

<sources dir>   research/guides/sources (only its manifest.tsv is read, by the matcher)
<xref dir>      research/lean-reader/xref (decls.tsv.gz: the archive's declarations at 40e56bab)
<site modules.json>  module -> cluster rows, as match_guides.py reads them
<lean src tree> src/lean/src
<new repo dir>  git checkout of RH-Alpoge-Reconstruction at <new commit> (research/guides/sources/adriazola-reconstruction/repo-7bb26c7)
<accepted.jsonl>  research/guides/n4/out/accepted-after-spotcheck.jsonl: the proposals of the 24 Nov agent pass (quote, name,
                  modules per proposal), the full lists behind the evidence column's first four items
<refs tsv>, <decls tsv.gz>  the live files; both are rewritten (adriazola rows only in the second)
<report.json>   counts and lists

What it does, in this order (no new LLM-judged matching):
 1. deterministic bases, by the code of match_guides.py (executed, not copied): the repository's *.md files (all folders but
    JustRH/, the readable-edition account that belongs to the guide adriazola-readable) and every page of manuscript/main.pdf;
    bases exact-name, exact-path, exact-module, unique-filename; page_url at the new commit.
 2. `agent` rows of the 24 Nov short-name pass: kept only for a proposal whose quoted text is still on the same page of the same
    file (verbatim, whitespace and ligatures ignored, as confirm.py checks it); a row survives if one proposal does and
    its evidence lists the surviving ones. A file that no longer exists drops its rows. A script row for the same
    cluster and page wins (as in merge_agent_rows.py). URL re-pointed to the new commit.
 3. `author-ledger` rows: review/passage-ledger.tsv, every declaration a manuscript passage is linked to, resolved to a
    cluster by the declaration's module (decls.tsv.gz), with the ledger's archive_path as check. One row per
    (cluster, passage); page = 'passage 1 (sec17_effectiveK.tex)', page_url = that TeX range at the new commit.
Rows of the old file that point at a commit other than the one of the new repository are not kept as such.
"""
import sys, os, re, csv, json, gzip, glob, collections

(src_dir, xref, modules_json, tree, NEW_DIR, NEW_COMMIT, ACC, REFS, DECLS, REPORT) = sys.argv[1:11]
GID = 'adriazola-reconstruction'
SLUG = 'jimjamzola/RH-Alpoge-Reconstruction'
BLOB = f'https://github.com/{SLUG}/blob/{NEW_COMMIT}/'

# the matcher: everything of match_guides.py above the per-guide loop (reference data, text variants, find_hits, merge_rows)
here = os.path.dirname(os.path.abspath(__file__))
_mg = open(os.path.join(here, 'match_guides.py'), encoding='utf-8').read().split('# blueprint labels')[0]
sys.argv = ['match_guides.py', src_dir, xref, modules_json, tree, '/dev/null']
exec(compile(_mg, 'match_guides.py', 'exec'))

LIGS = {'ﬀ': 'ff', 'ﬁ': 'fi', 'ﬂ': 'fl', 'ﬃ': 'ffi', 'ﬄ': 'ffl', 'ﬅ': 'st', 'ﬆ': 'st', '­': '', '​': '', '‌': '',
        '‍': '', '⁠': '', '﻿': '', '’': "'", '‑': '-', '‐': '-', '∕': '/', ' ': ' '}
LIGS_RE = re.compile('|'.join(map(re.escape, LIGS)))


def _clean(s):
    return LIGS_RE.sub(lambda m: LIGS[m.group(0)], s)


def _ws(s):
    return re.sub(r'\s+', ' ', _clean(s)).strip()


def _ns(s):
    return re.sub(r'\s+', '', _clean(s))


def quote_on(quote, text):
    """confirm.py's check: every fragment of the quote is verbatim on the page (whitespace ignored; or with all whitespace removed)"""
    frags = [p for p in (x.strip() for x in re.split(r'\s*(?:\[\.\.\.\]|\[…\]|\.\.\.|…)\s*', quote)) if p]
    if not frags:
        return None
    t, tn = _ws(text), _ns(text)
    ok = 'verbatim'
    for f in frags:
        if _ws(f) in t:
            continue
        if _ns(f) and _ns(f) in tn:
            ok = 'joined'
            continue
        return None
    return ok


def one_line(s):
    return re.sub(r'\s+', ' ', s.replace('\t', ' ')).strip()


def shorten(ev):
    ev = list(dict.fromkeys(ev))
    return '; '.join(ev[:4]) + (f'; +{len(ev) - 4} more' if len(ev) > 4 else '')


HDR = ['cluster', 'page', 'page_url', 'basis', 'evidence']
report = {'new_commit': NEW_COMMIT}

# ---------------- old state
old = list(csv.DictReader(open(REFS, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
with gzip.open(DECLS, 'rt', encoding='utf-8') as fh:
    drows = [l.rstrip('\n').split('\t') for l in fh]
dhdr, drows = drows[0], drows[1:]


def commit_of_url(u):
    m = re.search(r'/blob/([0-9a-f]{7,40})/', u)
    return m.group(1)[:8] if m else '?'


report['old_rows'] = len(old)
report['old_by_basis_commit'] = {f'{b} @ {c}': n for (b, c), n in sorted(collections.Counter(
    (r['basis'], commit_of_url(r['page_url'])) for r in old).items())}
report['old_clusters'] = sorted({r['cluster'] for r in old})

# ---------------- 1. deterministic rows on the new files
page_hits = collections.OrderedDict()
decl_out = set()          # (cluster, page, kind, name, module)
md_files = [p for p in sorted(glob.glob(os.path.join(NEW_DIR, '**', '*.md'), recursive=True))]
justrh = collections.Counter()
for path in md_files:
    rel = os.path.relpath(path, NEW_DIR)
    h, _ = find_hits(open(path, encoding='utf-8', errors='replace').read())
    if rel.startswith('JustRH/'):
        for hit in h:
            justrh[(hit[0], rel)] += 1
        continue
    page_hits[(rel, BLOB + rel)] = h
doc = pymupdf.open(os.path.join(NEW_DIR, 'manuscript', 'main.pdf'))
pdf_text = {}
for i, pg in enumerate(doc):
    t = pg.get_text()
    pdf_text[f'p. {i + 1}'] = t
    h, _ = find_hits(t)
    page_hits[(f'p. {i + 1}', f'{BLOB}manuscript/main.pdf#page={i + 1}')] = h
det = merge_rows(page_hits)
for (page, url), hs in page_hits.items():
    for h in hs:
        ref = h[3]
        decl_out.add((h[0], page, ref[0], ref[1], ref[2] if ref[0] == 'd' else ref[1]))
report['md_files_scanned'] = len([1 for k in page_hits if not k[0].startswith('p. ')])
report['pdf_pages_scanned'] = len(pdf_text)
report['det_rows_by_basis'] = dict(collections.Counter(r[3] for r in det))
report['justrh_md_hits_not_used'] = {'clusters': len({c for c, _ in justrh}), 'files': sorted({f for _, f in justrh}),
                                     'hits': sum(justrh.values())}
det_keys = {(r[0], r[1]) for r in det}

# ---------------- 2. agent rows of the 24 Nov pass
acc = collections.defaultdict(list)       # (cluster, page) -> proposals (md pages)
accp = collections.defaultdict(list)      # cluster -> proposals on manuscript pages (268-page edition numbering)
for ln in open(ACC, encoding='utf-8'):
    if ln.strip():
        r = json.loads(ln)
        if r['guide'] == GID:
            (accp[r['cluster']] if r['page'].startswith('p.') else acc[(r['cluster'], r['page'])]).append(r)
old_decl_names = collections.defaultdict(set)   # (cluster, page) -> names of the old guide-decls rows
for r in drows:
    if r[0] == GID:
        old_decl_names[(r[1], r[2])].add(r[4])


def items_of(ev):    # the quote/name items shown in an evidence cell
    return re.findall(r'"(.*?)" -> (\S+?)(?:;|$)', ev)


old_agent = [r for r in old if r['basis'] == 'agent']
kept, dropped = [], collections.Counter()
dropped_rows = []
agent_decls = set()
new_text = {}
for r in old_agent:
    c, page = r['cluster'], r['page']
    ispdf = page.startswith('p. ')
    if ispdf:
        # the 16 manuscript rows were renumbered by hand to the 297-page edition after the pass (its proposals carry the
        # 268-page numbers, the old decls rows too): the row's own evidence names the items; "+N more" are the pool's
        # other items of the cluster whose quote is on this page
        text = pdf_text.get(page)
        pool = accp.get(c, [])
    else:
        f = os.path.join(NEW_DIR, page)
        if not os.path.exists(f):
            dropped['file no longer exists'] += 1
            dropped_rows.append((c, page, 'file no longer exists'))
            continue
        text = new_text.setdefault(page, open(f, encoding='utf-8', errors='replace').read())
        pool = acc.get((c, page), [])
    shown = items_of(r['evidence'])
    assert pool, (c, page)
    if ispdf:
        cand, seen = [], set()
        for q, n in shown:
            a = next(a for a in pool if a['name'] == n and one_line(a['quoted_text']) == q)
            cand.append(a); seen.add(id(a))
        more = re.search(r'\+(\d+) more', r['evidence'])
        extra = [a for a in pool if a['name'] not in {x['name'] for x in cand}
                 and text and quote_on(a['quoted_text'], text)]
        if more:
            if len(extra) != int(more.group(1)):
                report.setdefault('pdf_more_mismatch', []).append((c, page, int(more.group(1)), len(extra)))
            cand += extra[:int(more.group(1))]
        pool = cand
    else:
        names_pool = {(a['name']) for a in pool}
        assert all(n in names_pool for _, n in shown), (c, page, shown, names_pool)
    surv, lost = [], 0
    seen = set()
    for a in pool:
        key = (a['name'], a['quoted_text'])
        if key in seen:
            continue
        seen.add(key)
        if text and quote_on(a['quoted_text'], text):
            surv.append(a)
        else:
            lost += 1
    dropped['agent proposals whose quote is gone'] += lost
    if not surv:
        dropped['agent rows whose quotes are all gone'] += 1
        dropped_rows.append((c, page, 'quote not on the page at the new commit'))
        continue
    if (c, page) in det_keys:
        dropped['agent rows now covered by a script row'] += 1
        continue
    url = f'{BLOB}manuscript/main.pdf#page={page[3:]}' if page.startswith('p. ') else BLOB + page
    ev = [f'"{one_line(a["quoted_text"])}" -> {a["name"]}' for a in surv]
    kept.append({'cluster': c, 'page': page, 'page_url': url, 'basis': 'agent', 'evidence': shorten(ev),
                 'partial': bool(lost)})
    for a in surv:
        for m in a['modules']:
            agent_decls.add((c, page, 'd' if a['kind'] == 'decl' else 'f', a['name'], m if a['kind'] == 'decl' else a['name']))
report['agent_old_rows'] = len(old_agent)
report['agent_kept_rows'] = len(kept)
report['agent_kept_rows_with_some_proposals_lost'] = sum(1 for k in kept if k['partial'])
report['agent_dropped'] = dict(dropped)
report['agent_dropped_rows_list'] = dropped_rows

# ---------------- 3. the author's passage ledger
LEDGER = os.path.join(NEW_DIR, 'review', 'passage-ledger.tsv')
led = list(csv.DictReader(open(LEDGER, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
tex_lines = {}
by_cp = collections.OrderedDict()        # (cluster, passage) -> info
led_notes = collections.Counter()
led_unres = []
led_d = []
for i, r in enumerate(led):
    name, apath = r['lean_declaration'], r['archive_path']
    pm = apath[4:-5].replace('/', '.') if apath.startswith('src/') and apath.endswith('.lean') else None
    c_path = cluster_of_module(pm) if pm else None
    mods = decl_mods.get(name, set())
    cls = {cluster_of_module(m) for m in mods} - {None}
    if len(cls) == 1:
        c, how = next(iter(cls)), 'declaration'
    elif len(cls) > 1 and c_path in cls:
        c, how = c_path, 'declaration (several clusters), narrowed by archive_path'
    elif not cls and c_path:
        c, how = c_path, 'archive_path only (declaration not in decls.tsv)'
    else:
        c, how = None, 'unresolved'
    if c and c_path and c != c_path:
        led_notes['declaration cluster differs from archive_path cluster'] += 1
    led_notes[how] += 1
    if not c:
        led_unres.append((i + 2, r['passage'], name, apath))
        continue
    tf = os.path.join(NEW_DIR, 'manuscript', r['tex_file'])
    if tf not in tex_lines:
        tex_lines[tf] = sum(1 for _ in open(tf, encoding='utf-8', errors='replace')) if os.path.exists(tf) else None
    if tex_lines[tf] is None or int(r['last_line']) > tex_lines[tf]:
        led_notes['tex range not in manuscript file'] += 1
    mod = sorted(m for m in mods if cluster_of_module(m) == c)
    modname = mod[0] if mod else pm
    info = by_cp.setdefault((c, r['passage']), {'tex': r['tex_file'], 'a': r['first_line'], 'b': r['last_line'],
                                                'what': r['comparison'], 'ev': [], 'line': i + 2})
    info['ev'].append(f'"{one_line(r["comparison"])}" -> {name}')
    led_d.append((c, r['passage'], name, modname))
led_rows = []
page_of = {}
for (c, p), info in by_cp.items():
    a, b = info['a'], info['b']
    page = f'passage {int(p[1:])} ({info["tex"]})'   # the line range is in page_url (#La-Lb); cluster pages truncate long labels
    page_of[(c, p)] = page
    led_rows.append({'cluster': c, 'page': page, 'page_url': f'{BLOB}manuscript/{info["tex"]}#L{info["a"]}-L{info["b"]}',
                     'basis': 'author-ledger', 'evidence': shorten(info['ev'])})
led_decls = {(c, page_of[(c, p)], 'd', n, m) for c, p, n, m in led_d}
report['ledger'] = {'rows_in_ledger': len(led), 'passages': len({r['passage'] for r in led}),
                    'declarations': len({r['lean_declaration'] for r in led}), 'resolution': dict(led_notes),
                    'unresolved': led_unres, 'rows_written': len(led_rows), 'clusters': len({r['cluster'] for r in led_rows}),
                    'max_page_label_length': max(len(r['page']) for r in led_rows)}

# ---------------- write
rows = [dict(zip(HDR, r)) for r in det] + kept + led_rows
rows.sort(key=lambda r: (r['cluster'], r['page']))
assert len({(r['cluster'], r['page']) for r in rows}) == len(rows)
with open(REFS, 'w', encoding='utf-8') as fh:
    fh.write('\t'.join(HDR) + '\n')
    for r in rows:
        fh.write('\t'.join(one_line(r[h]) for h in HDR) + '\n')
new_d = {(GID, c, p, k, n, m) for c, p, k, n, m in decl_out | agent_decls | led_decls}
keep_d = [tuple(r) for r in drows if r[0] != GID]
allr = sorted(set(keep_d) | new_d)
with gzip.GzipFile(DECLS, 'wb', mtime=0) as gz:
    gz.write(('\t'.join(dhdr) + '\n' + ''.join('\t'.join(r) + '\n' for r in allr)).encode('utf-8'))
report['new_rows'] = len(rows)
report['new_by_basis_commit'] = {f'{b} @ {c}': n for (b, c), n in sorted(collections.Counter(
    (r['basis'], commit_of_url(r['page_url'])) for r in rows).items())}
report['new_clusters'] = sorted({r['cluster'] for r in rows})
report['new_clusters_by_basis'] = {b: len({r['cluster'] for r in rows if r['basis'] == b}) for b in sorted({r['basis'] for r in rows})}
report['decl_rows'] = {'old': sum(1 for r in drows if r[0] == GID), 'new': len(new_d)}
json.dump(report, open(REPORT, 'w'), indent=1, ensure_ascii=False)
print(json.dumps({k: v for k, v in report.items() if k not in ('old_clusters', 'new_clusters', 'agent_dropped_rows_list')}, indent=1, ensure_ascii=False))
