"""packages.py FOLDER LIMIT_MB : the packages chosen in step 4, fetched one by one as raw bytes into the folder of their repository. Nothing is executed. Counts printed only."""
import sys, json, os, re, urllib.request, urllib.parse, time
from concurrent.futures import ThreadPoolExecutor
R = sys.argv[1]; lim = float(sys.argv[2]) * 1e6; tot = 0; J = []; seen = set()
for l in open(f"{R}/_lists/trees.jsonl"):
    r = json.loads(l); fp = any(p.endswith("FirstPersonCharacter.uasset") for _, p in r["files"])
    for h, p in r["files"]:
        b = p.split("/")[-1][:-7]; a = len(b) == 22 and b.endswith("Character"); c = "FirstPerson" in b and not re.search("Mesh|Material|Anim|Texture|Skeleton|Physics|FirstPerson_|Projectile$|HUD", b); d = fp and re.search("Blueprint", p) and not re.search("Mesh|Material|Texture|Audio|Sound|/Meshes/|StarterContent|Particles|Anim", p); g = fp and re.search("Character|Player|Pawn", b) and not re.search("Mesh|Material|Mat_|Texture|Skeleton|Physics|Anim|Audio", p)
        if p.endswith(".uasset") and (a or c or d or g) and h not in seen: seen.add(h); J.append((r["repo"], r["commit"], r["dir"], h, p, bool(a or c or g)))
J.sort(key=lambda j: -j[5]); print("chosen packages", len(J), "in", len({j[0] for j in J}), "repositories")
def one(j):
    global tot
    n, c, d, h, p, _ = j; o = f"{d}-files/{h}.bin"
    if os.path.exists(o) or tot > lim: return 0
    try:
        q = urllib.request.Request(f"https://raw.githubusercontent.com/{n}/{c}/" + urllib.parse.quote(p), headers={"User-Agent": "generic-client"}); b = urllib.request.urlopen(q, timeout=30).read(4_000_001)
    except Exception: return -1
    if len(b) > 4e6 or b[:4] != b"\xc1\x83\x2a\x9e": return -2
    os.makedirs(f"{d}-files", exist_ok=True); open(o, "wb").write(b); tot += len(b); return 1
with ThreadPoolExecutor(2) as ex: r = list(ex.map(one, J))
print("fetched", r.count(1), "failed", r.count(-1), "too large or no package", r.count(-2), "not fetched", r.count(0), "| MB", round(tot / 1e6))
