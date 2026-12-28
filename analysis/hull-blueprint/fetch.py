"""fetch.py REPOS.json KNOWN OUT LOG : file lists of freely licensed public projects not seen before (GitHub, no login, one request every 4 s, at most 56), then their packages of 15 to 400 kB that are not plainly pictures, meshes or sounds; one at a time, each in a new empty folder; 350 MB at most. Nothing is opened but by our own reader.
LOG: address, licence, bytes, sha256. Stops at the first refusal. Run: python3 -I fetch.py REPOS.json KNOWN OUT LOG"""
import sys, os, re, json, time, hashlib, urllib.request, urllib.parse, urllib.error
R = json.load(open(sys.argv[1])); K = {l.strip() for l in open(sys.argv[2])}; out = sys.argv[3]; log = open(sys.argv[4], "a"); seen = set(); tot = 0; H = {"User-Agent": "file-size-check"}
L = sorted(((v[0], k, v[1]) for k, v in R.items() if v[1] not in ("none named", "NOASSERTION") and k.replace("/", "_") not in K and v[0] > 200)); T = []
for size, repo, lic in L[:56]:
    try:
        with urllib.request.urlopen(urllib.request.Request("https://api.github.com/repos/%s/git/trees/HEAD?recursive=1" % repo, headers=H), timeout=60) as r: d = json.load(r); left = int(r.headers.get("X-RateLimit-Remaining", 0))
    except urllib.error.HTTPError as e:
        print("list refused", e.code)
        if e.code in (403, 429): break
        continue
    except Exception as e: print("list failed", str(e)[:50]); continue
    F = [(q["sha"], q["path"], q.get("size", 0)) for q in d["tree"] if q["path"].lower().endswith(".uasset") and 15000 <= q.get("size", 0) <= 400000 and not re.search(r"(?i)(/|^)(t|m|mi|mat|sm|sk|s|a|anim|p|ps|bs|phys)_[^/]*$|/(textures?|materials?|meshes|audio|sounds?|animations?|particles)/", q["path"])]
    T += [(repo, lic, *f) for f in F]; print("project of %d kB, %s: %d packages to look at" % (size, lic, len(F)), flush=True); time.sleep(4)
    if left < 3: print("limit of the lists reached"); break
print("packages to fetch:", len(T), "MB", sum(t[4] for t in T)/1e6, flush=True); bad = 0
for repo, lic, sha, path, size in T:
    if sha in seen or tot > 350e6: continue
    seen.add(sha); u = "https://raw.githubusercontent.com/%s/HEAD/%s" % (repo, urllib.parse.quote(path))
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=60) as r: b = r.read(500000)
    except urllib.error.HTTPError as e:
        if e.code in (403, 429): print("refused", e.code, "- stopped"); break
        continue
    except Exception: bad += 1; continue
    os.makedirs(out+"/"+sha); open(out+"/"+sha+"/"+sha, "wb").write(b); tot += len(b); log.write("%s\t%s\t%d\t%s\n" % (u, lic, len(b), hashlib.sha256(b).hexdigest())); log.flush(); time.sleep(.35)
print("fetched %d files, %.0f MB, failed %d" % (len(os.listdir(out)), tot/1e6, bad))
