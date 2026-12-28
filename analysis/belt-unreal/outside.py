"""outside.py TREES HEADS OUT : one request a project (licence file present, packages not held) for the sizes of its files. No login, 5 s apart, at most 50, stops at the first refusal. Prints counts only.
Run: python3 -I outside.py TREES HEADS OUT"""
import sys, os, re, glob, json, time, urllib.request, urllib.error
trees, heads, out = sys.argv[1:4]; held = {f for f in os.listdir(heads) if "." not in f}; Q = []; os.makedirs(out, exist_ok=True)
for t in sorted(glob.glob(trees+"/*.txt")):
    P = [l.rstrip("\n").split("\t") for l in open(t, errors="replace")]; P = [p for p in P if len(p) > 2]
    if not any(re.fullmatch(r'"?(un)?(licen[cs]e|copying)([.-][^/]*)?"?', p[2].lower()) for p in P): continue
    n = [p for p in P if p[2].lower().strip('"').endswith((".uasset", ".umap")) and p[1].split()[2] not in held]
    b = sum(bool(re.search(r"(^|[_/])(bp|abp|wbp|umg|widget)[_a-z]|blueprint|character|controller|pawn|gamemode|hud|menu|\.umap", p[2].lower())) for p in n)
    if b: Q.append((b, P[0][0]))
Q.sort(reverse=True); print("projects with a licence file and packages not held:", len(Q)); done = 0; big = []
for b, r in Q[:50]:
    f = out+"/"+re.sub(r"\W", "_", r)+".json"
    if not os.path.exists(f):
        try: d = urllib.request.urlopen(urllib.request.Request(f"https://api.github.com/repos/{r}/git/trees/HEAD?recursive=1", headers={"User-Agent": "curl/8"}), timeout=60).read()
        except urllib.error.HTTPError as e:
            print("answer", e.code, "after", done)
            if e.code in (403, 429): break
            continue
        except Exception as e: print("failed", type(e).__name__); continue
        open(f, "wb").write(d); time.sleep(5)
    done += 1
    try: d = json.load(open(f))
    except Exception: continue
    for e in d.get("tree", []):
        p = e.get("path", "").lower()
        if p.endswith((".uasset", ".umap")) and e["sha"] not in held and 2.6e6 <= e.get("size", 0) <= 4e7: big.append((r, e["sha"], e["size"], e["path"]))
json.dump(big, open(out+"/big.list", "w")); print("projects read", done, "| packages of 2.6 to 40 MB not held:", len(big))
