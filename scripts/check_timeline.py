"""Validate the timeline: schema, cross-references, and frozen history against a previous version.

usage: python scripts/check_timeline.py [data.json] [schema.json] [previous_data.json]
Defaults: data/inference-timeline.json and schema/inference-timeline.schema.json.
"""
import json, sys, jsonschema
args = sys.argv[1:] + [None] * 3
data_p = args[0] or "data/inference-timeline.json"
schema_p = args[1] or "schema/inference-timeline.schema.json"
prev_p = args[2]
d = json.load(open(data_p, encoding="utf-8")); s = json.load(open(schema_p, encoding="utf-8"))
errs = []
try: jsonschema.validate(d, s, format_checker=jsonschema.FormatChecker())
except jsonschema.ValidationError as e: errs.append(f"schema: {e.message} at {list(e.absolute_path)}")
ids = [n['id'] for n in d['nodes']]; nodes = set(ids); lanes = {l['id'] for l in d['lanes']}
fams = {f['id'] for f in d['families']}; srcs = {x['id'] for x in d['sources']}; edges = {e['id'] for e in d['edges']}
preds = {p['id'] for p in d.get('predictions', [])}
dup = {i for i in ids if ids.count(i) > 1}
if dup: errs.append(f"duplicate node ids {dup}")
for l in d['lanes']:
    if l['family'] not in fams: errs.append(f"lane {l['id']}: unknown family")
for n in d['nodes']:
    if n['lane'] not in lanes: errs.append(f"node {n['id']}: unknown lane {n['lane']}")
    for x in n.get('sources', []) + n.get('caveat_sources', []):
        if x not in srcs: errs.append(f"node {n['id']}: unknown source {x}")
    for x in n.get('combines', []):
        if x not in nodes: errs.append(f"node {n['id']}: combines unknown {x}")
    for x in n.get('predictions', []):
        if x not in preds: errs.append(f"node {n['id']}: unknown prediction {x}")
for e in d['edges']:
    for k in ('from', 'to'):
        if e[k] not in nodes: errs.append(f"edge {e['id']}: unknown {k} {e[k]}")
    for x in e.get('sources', []):
        if x not in srcs: errs.append(f"edge {e['id']}: unknown source {x}")
for b in d.get('story', []):
    for x in b['focus_nodes']:
        if x not in nodes: errs.append(f"{b['id']}: unknown node {x}")
    for x in b.get('focus_edges', []):
        if x not in edges: errs.append(f"{b['id']}: unknown edge {x}")
for p in d.get('predictions', []):
    for x in p['nodes']:
        if x not in nodes: errs.append(f"{p['id']}: unknown node {x}")
    for x in p.get('evidence', []) + [y for c in p['criteria'] for y in c.get('evidence', [])]:
        if x not in srcs: errs.append(f"{p['id']}: unknown evidence {x}")
    if p.get('likelihood') and p['likelihood']['source'] not in srcs: errs.append(f"{p['id']}: likelihood without a known source")
    if p.get('supersedes') and p['supersedes'] not in preds: errs.append(f"{p['id']}: supersedes unknown")
if prev_p:  # immutability
    old = json.load(open(prev_p, encoding="utf-8"))
    oldn = {n['id'] for n in old['nodes']}
    for i in oldn - nodes: errs.append(f"node {i} was deleted; ids are permanent")
    oldp = {p['id']: p for p in old.get('predictions', [])}
    newp = {p['id']: p for p in d.get('predictions', [])}
    for i, op in oldp.items():
        if i not in newp: errs.append(f"prediction {i} was deleted"); continue
        np = newp[i]
        for k in ('claim', 'made_on', 'author', 'check_by'):
            if op.get(k) != np.get(k): errs.append(f"prediction {i}: frozen field '{k}' changed")
        if [(c['id'], c['text']) for c in op['criteria']] != [(c['id'], c['text']) for c in np['criteria']]:
            errs.append(f"prediction {i}: criteria text changed")
        if op['status'] != 'open' and np['status'] != op['status']: errs.append(f"prediction {i}: resolved status changed")
    oldc = {n['id']: len(n.get('corrections', [])) for n in old['nodes']}
    for n in d['nodes']:
        if len(n.get('corrections', [])) < oldc.get(n['id'], 0): errs.append(f"node {n['id']}: corrections removed")
print("\n".join(errs) if errs else f"OK: {len(nodes)} nodes, {len(edges)} edges, {len(preds)} predictions, {len(srcs)} sources")
sys.exit(1 if errs else 0)
