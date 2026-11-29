import json, subprocess, os, time

out = '/home/x1/research/claude-code-free/phase2_discovery/search_results'
os.makedirs(out, exist_ok=True)

queries = [
    "claude code proxy free api",
    "claude code router proxy",
    "claude-code openai compatible proxy",
    "anthropic api proxy free",
    "claude code multi provider router",
    "claude code bypass subscription",
    "claude code third party provider",
    "claude code free models",
]

JQ = '.items[] | {id:.full_name,stars:.stargazers_count,desc:.description,lang:.language,updated:.pushed_at,archived:.archived,license:(.license.spdx_id // "none")}'

allrows = {}
for i, q in enumerate(queries, 1):
    cmd = ["gh", "api", "-X", "GET", "search/repositories",
           "-f", "q=" + q, "-f", "sort=stars", "-f", "order=desc",
           "-f", "per_page=50", "--jq", JQ]
    r = subprocess.run(cmd, capture_output=True, text=True)
    rows = [json.loads(l) for l in r.stdout.splitlines() if l.strip()]
    print("q%d %r -> %d repos err=%s" % (i, q, len(rows), r.stderr.strip()[:100]))
    for row in rows:
        row["q"] = q
        allrows[row["id"]] = row
    time.sleep(2.5)

path = '/home/x1/research/claude-code-free/repo_db.jsonl'
with open(path, 'w') as f:
    for v in allrows.values():
        f.write(json.dumps(v) + '\n')
print("unique repos:", len(allrows))
