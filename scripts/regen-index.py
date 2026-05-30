"""Regenerate wiki/index.md from all wiki page frontmatter."""
import os, re, yaml
from collections import defaultdict

WIKI = 'wiki'
DATE = "2026-05-19"

def parse_frontmatter(path):
    with open(path, encoding='utf-8') as f:
        txt = f.read()
    m = re.match(r'^---\n(.*?)\n---', txt, re.DOTALL)
    if not m:
        return None
    try:
        return yaml.safe_load(m.group(1))
    except Exception:
        return None

def gather(subdir):
    pages = []
    p = os.path.join(WIKI, subdir)
    if not os.path.isdir(p):
        return pages
    for f in sorted(os.listdir(p)):
        if not f.endswith('.md'): continue
        fm = parse_frontmatter(os.path.join(p, f))
        if not fm: continue
        slug = f[:-3]
        pages.append({
            'slug': slug,
            'title': fm.get('title', slug),
            'tldr': fm.get('tldr', ''),
            'type': fm.get('type', ''),
            'tags': fm.get('tags', []),
            'confidence': fm.get('confidence', ''),
        })
    return pages

sources = gather('sources')
concepts = gather('concepts')
entities = gather('entities')
projects = gather('projects')
outputs = gather('outputs')
sops = gather('sops')
syntheses = gather('syntheses')

# Filter out meta pages (type:meta) from main listings
sources_meta = [p for p in sources if p['type'] == 'meta']
sources = [p for p in sources if p['type'] != 'meta']

def fmt_line(p, stub_marker=True):
    suffix = ''
    if stub_marker and p.get('confidence') == 'low' and 'stub' in (p.get('tags') or []):
        suffix = ' (stub)'
    return f'- [[{p["slug"]}]] - {p["tldr"]}{suffix}'

# Group concepts by topical sub-cluster from tags
concept_groups = defaultdict(list)
for c in concepts:
    tags = [t for t in (c.get('tags') or []) if t not in ('stub', 'research')]
    # Heuristic clustering
    if any(t in tags for t in ['investment', 'finance']):
        concept_groups['Investment / 投資'].append(c)
    elif any(t in tags for t in ['cognition', 'decision-making', 'dual-process', 'individual-differences']):
        concept_groups['Cognition / Decision'].append(c)
    elif any(t in tags for t in ['cooperation', 'social-dilemma', 'in-group', 'experimental-game', 'evolutionary', 'social-identity']):
        concept_groups['Research: Cooperation & Social Dilemmas'].append(c)
    elif any(t in tags for t in ['trust', 'org-psychology', 'cross-cultural']):
        concept_groups['Research: Trust & Organisation Psychology'].append(c)
    elif any(t in tags for t in ['education']):
        concept_groups['Research: Epistemology & Education'].append(c)
    elif 'session-memory' in tags or 'meta' in tags:
        continue
    else:
        concept_groups['Research: Other & Stubs'].append(c)

entity_groups = defaultdict(list)
for e in entities:
    tags = [t for t in (e.get('tags') or []) if t not in ('stub', 'research')]
    if 'org' in tags:
        entity_groups['Institutions / 組織'].append(e)
    elif 'person' in tags:
        entity_groups['People / 研究者・著者'].append(e)
    elif any(t in tags for t in ['investment']):
        entity_groups['Investment / 投資対象企業'].append(e)
    else:
        entity_groups['Other'].append(e)

# Investment companies (sony, nintendo etc.) - check by content
inv_companies = ['sony', 'nintendo', 'maybank', 'sunway-berhad', 'sega-sammy', 'toyota']
for e in list(entity_groups.get('Institutions / 組織', [])) + list(entity_groups.get('People / 研究者・著者', [])) + list(entity_groups.get('Other', [])):
    if e['slug'] in inv_companies:
        for k in list(entity_groups.keys()):
            if e in entity_groups[k]:
                entity_groups[k].remove(e)
        entity_groups['Investment / 投資対象企業'].append(e)

# Content creators
cc = ['ryu-obsidian', 'andrej-karpathy', 'kepano']
for e in list(entity_groups.get('People / 研究者・著者', [])):
    if e['slug'] in cc:
        entity_groups['People / 研究者・著者'].remove(e)
        entity_groups['Content creators / 発信者'].append(e)

# Tools
tools = ['obsidian', 'claude-code', 'codex']
for e in list(entity_groups.get('Institutions / 組織', []) + entity_groups.get('Other', [])):
    if e['slug'] in tools:
        for k in list(entity_groups.keys()):
            if e in entity_groups[k]:
                entity_groups[k].remove(e)
        entity_groups['Tools / プラットフォーム'].append(e)

out = []
out.append('---')
out.append('title: "Wiki Index"')
out.append('tldr: "Master catalog of all wiki pages with TLDRs for fast scanning"')
out.append('date_created: 2026-05-11')
out.append(f'date_modified: {DATE}')
out.append('type: meta')
out.append('explored: false')
out.append('confidence: medium')
out.append('---')
out.append('')
out.append('# Wiki Index')
out.append('')
out.append('_Scan TLDRs to find relevant pages. Load full pages only when needed._')
out.append(f'_Pages: {len(sources)} sources, {len(concepts)} concepts, {len(entities)} entities, {len(projects)} projects, {len(outputs)} outputs. Last updated: {DATE}._')
out.append('')
out.append('## Sources')
out.append('')
# Sub-group sources by domain
src_motoki = [s for s in sources if s['slug'].startswith('motoki-')]
src_ryu = [s for s in sources if s['slug'].startswith('ryu-')]
src_yamagishi = [s for s in sources if any(k in s['slug'] for k in ['yamagishi', 'cook-yamagishi', 'hayashi-yamagishi', 'tanida-yamagishi', 'shinada-yamagishi', 'mifune-', 'foddy-', 'karp-', 'liu-yamagishi', 'watabe-ban', 'schug-', 'takagishi-', 'takahashi-', 'nishina-', 'romano-', 'hashimoto-', 'platow-', 'fermin-', 'mifune-', 'eriksson-', 'inaba-', 'inoue-', 'komiyama-', 'bowles-'])]
# remaining
already = set(s['slug'] for s in src_motoki + src_ryu + src_yamagishi)
src_other = [s for s in sources if s['slug'] not in already]

if src_motoki:
    out.append('### Motoki own work')
    out.extend(fmt_line(s) for s in src_motoki)
    out.append('')
if src_yamagishi:
    out.append('### Yamagishi-school research papers (2026-05-17 INGEST)')
    out.extend(fmt_line(s) for s in src_yamagishi)
    out.append('')
if src_ryu:
    out.append('### Ryu obsidian posts')
    out.extend(fmt_line(s) for s in src_ryu)
    out.append('')
if src_other:
    out.append('### Other')
    out.extend(fmt_line(s) for s in src_other)
    out.append('')

# Meta-sources (image-only tracking page)
out.append('### Meta / tracking')
for sm in sources_meta:
    out.append(fmt_line(sm))
out.append('')

out.append('## Concepts')
out.append('')
for group in ['Investment / 投資', 'Research: Trust & Organisation Psychology',
              'Research: Cooperation & Social Dilemmas', 'Cognition / Decision',
              'Research: Epistemology & Education', 'Research: Other & Stubs']:
    items = concept_groups.get(group, [])
    if not items: continue
    out.append(f'### {group}')
    out.extend(fmt_line(c) for c in sorted(items, key=lambda x: x['slug']))
    out.append('')

# karpathy-knowledge-base goes to engineering — special case
eng_concepts = [c for c in concept_groups.get('Research: Other & Stubs', []) if 'engineering' in (c.get('tags') or []) or c['slug'] == 'karpathy-knowledge-base']
# Don't redo — keep as-is

out.append('## Entities')
out.append('')
for group in ['Investment / 投資対象企業', 'People / 研究者・著者',
              'Institutions / 組織', 'Content creators / 発信者',
              'Tools / プラットフォーム', 'Other']:
    items = entity_groups.get(group, [])
    if not items: continue
    out.append(f'### {group}')
    out.extend(fmt_line(e) for e in sorted(items, key=lambda x: x['slug']))
    out.append('')

out.append('## Projects')
out.append('')
if projects:
    out.extend(fmt_line(p) for p in projects)
else:
    out.append('_No projects yet._')
out.append('')

out.append('## SOPs')
out.append('')
if sops:
    out.extend(fmt_line(s) for s in sops)
else:
    out.append('_No SOPs yet._')
out.append('')

out.append('## Syntheses')
out.append('')
if syntheses:
    out.extend(fmt_line(s) for s in syntheses)
else:
    out.append('_No syntheses yet._')
out.append('')

out.append('## Outputs')
out.append('')
if outputs:
    out.extend(fmt_line(o) for o in outputs)
else:
    out.append('_No outputs yet._')
out.append('')

with open('wiki/index.md', 'w', encoding='utf-8') as f:
    f.write('\n'.join(out))
print(f'Wrote wiki/index.md: {len(out)} lines')
print(f'Sources: {len(sources)} + {len(sources_meta)} meta')
print(f'Concepts: {len(concepts)}')
print(f'Entities: {len(entities)}')
print(f'Projects: {len(projects)}')
