import json, math, re
from datetime import datetime, timezone

rows = [json.loads(l) for l in open('/home/x1/research/claude-code-free/repo_db.jsonl')]

# relevance keywords weighted
KW = {
    'claude code': 1.0, 'claude-code': 1.0, 'claudecode': 1.0,
    'proxy': 0.7, 'router': 0.7, 'gateway': 0.6,
    'anthropic': 0.6, 'openai-compatible': 0.6, 'openai compatible': 0.6,
    'free': 0.4, 'bypass': 0.5, 'multi-provider': 0.5,
    'codex': 0.3, 'gemini': 0.3, 'ollama': 0.3,
}

now = datetime.now(timezone.utc)

scored = []
for r in rows:
    blob = ((r.get('id') or '') + ' ' + (r.get('desc') or '')).lower()
    rel = 0.0
    for k, w in KW.items():
        if k in blob:
            rel += w
    # must mention claude to be relevant at all
    if 'claude' not in blob:
        rel *= 0.35
    rel = min(rel / 2.6, 1.0)

    stars = r.get('stars') or 0
    try:
        upd = datetime.fromisoformat((r.get('updated') or '').replace('Z', '+00:00'))
        days = (now - upd).days
    except Exception:
        days = 999
    act = 1.0 if days < 30 else 0.75 if days < 90 else 0.4 if days < 365 else 0.15
    qual = min(math.log10(stars + 1) / 3.2, 1.0)
    if r.get('license') in (None, 'none', 'NOASSERTION'):
        qual *= 0.85
    if r.get('archived'):
        qual *= 0.5
    comp = rel * 0.55 + qual * 0.25 + act * 0.20
    r['relevance'] = round(rel, 3)
    r['composite'] = round(comp, 4)
    scored.append(r)

scored.sort(key=lambda x: -x['composite'])
top = [r for r in scored if r['relevance'] >= 0.25][:35]

with open('/home/x1/research/claude-code-free/ranked_repos.jsonl', 'w') as f:
    for r in top:
        f.write(json.dumps(r) + '\n')

print('total=%d relevant>=0.25=%d selected=%d' % (len(scored), sum(1 for r in scored if r['relevance'] >= 0.25), len(top)))
for r in top[:30]:
    print('%-7s %-46s %s' % (r['composite'], r['id'], (r.get('desc') or '')[:78]))
