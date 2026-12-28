"""File sizes of public Unreal projects, from GitHub's public file listings (no login: 60 requests an hour).
usage: trees.py TREES_DIR OUT_DIR MAX     TREES_DIR holds one owner_repo.txt per project (first column = owner/repo).
Projects with the most starter-content and template files come first. Already fetched ones are skipped."""
import sys, os, re, json, urllib.request, time
src, out, mx = sys.argv[1], sys.argv[2], int(sys.argv[3]); os.makedirs(out, exist_ok=True); R = []
for f in os.listdir(src):
    t = open(f"{src}/{f}", errors="replace").read()
    if not t.strip(): continue
    repo = t.split("\t", 1)[0].strip(); n = len(re.findall(r"(?i)startercontent|FirstPerson|ThirdPerson|TP_|HeroTPP|/Engine/", t)); R.append((n > 0, t.count(".uasset"), repo))
R.sort(reverse=True); k = 0
for _, n, repo in R:
    p = f"{out}/{repo.replace('/', '__')}.json"
    if os.path.exists(p): continue
    if k >= mx: break
    k += 1
    try:
        q = urllib.request.Request(f"https://api.github.com/repos/{repo}/git/trees/HEAD?recursive=1", headers={"User-Agent": "file-size-check"})
        with urllib.request.urlopen(q, timeout=60) as r: b = r.read(); left = int(r.headers.get("X-RateLimit-Remaining", 0))
        json.loads(b); open(p, "wb").write(b)
        if left < 3: print("limit reached"); break
    except Exception as e: print(repo, e); 
    time.sleep(.5)
print(k, "asked;", len(os.listdir(out)), "of", len(R), "held")
