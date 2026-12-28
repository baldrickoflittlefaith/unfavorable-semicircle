"""Is the order of the small faces after subdivision the same in the versions of Blender around 2016? Reads the files that analysis/breadth-steps/versions.py leaves in FOLDER.
  python3 analysis/blender-versions/subdivision.py FOLDER > analysis/blender-versions/subdivision.txt"""
import difflib, os, re, sys
D = sys.argv[1]; V = ["v2.76b", "v2.77", "v2.77a", "v2.78c", "v2.79b"]
def bare(t): t = re.sub(r"/\*.*?\*/", "", t, flags=re.S); return re.sub(r"\s+", " ", re.sub(r"//[^\n]*", "", t))
def function(t, name): return re.search(r"^[^\n;]*\b" + name + r"\s*\([^;{]*\)\s*\{.*?^\}", t, re.S | re.M)[0]
def order(t):                                                        # what is left decides which corner is written where
    t = bare(function(t, "ccgDM_copyFinalLoopArray")).replace("mv++, i++", "mv++; i++")
    t = re.sub(r"BLI_rw_mutex_\w+\([^;]*;", "", t); a = t.index("if (!ccgdm->ehash)"); b = t.index("totface ="); return re.sub(r"\s+", " ", t[:a] + t[b:])
g = {v: open(os.path.join(D, v + "-subsurf_ccg.c"), encoding="utf-8", errors="replace").read() for v in V}; r = {v: order(g[v]) for v in V}
print("ccgDM_copyFinalLoopArray, without the locks and the table of edges:", {v[1:]: "same" if r[v] == r["v2.77a"] else "DIFFERS" for v in V}, f"({len(r['v2.77a'])} characters)")
lines = lambda v: [re.sub(r"\s+", " ", l).strip() for l in re.sub(r"//[^\n]*", "", re.sub(r"/\*.*?\*/", "", open(os.path.join(D, v + "-CCGSubSurf.c"), encoding="utf-8", errors="replace").read(), flags=re.S)).splitlines() if l.strip()]
a = lines("v2.77a")
for v in V:                                                          # the method itself: every line that differs is printed
    d = [l for l in difflib.unified_diff(a, lines(v), lineterm="", n=0) if l[:1] in "+-" and l[:3] not in ("+++", "---")]; print(f"CCGSubSurf.c, 2.77a against {v[1:]}: {len(d)} lines differ of {len(a)}", *d, sep="\n    ")
