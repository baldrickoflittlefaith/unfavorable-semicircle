"""Are the Blender tools that made BREADTH the same in 2.77a and 2.79b? Compares the public source files, comments and white space left out.
   python3 versions.py FOLDER > versions.txt      (FOLDER keeps the downloads; needs a connection)"""
import difflib, os, re, sys, urllib.request as U
D = sys.argv[1]; V = ["v2.76b", "v2.77", "v2.77a", "v2.78c", "v2.79b"]
FILES = {"Screw modifier": "source/blender/modifiers/intern/MOD_screw.c", "Solidify modifier": "source/blender/modifiers/intern/MOD_solidify.c", "Subdivision Surface modifier": "source/blender/modifiers/intern/MOD_subsurf.c",
  "Subdivision, list of corners": "source/blender/blenkernel/intern/subsurf_ccg.c", "Subdivision, method": "source/blender/blenkernel/intern/CCGSubSurf.c", "Random numbers": "source/blender/blenlib/intern/rand.c", "Random numbers, table": "source/blender/blenlib/intern/noise.c",
  "Select Random and Delete": "source/blender/editors/mesh/editmesh_select.c", "Seed that rises": "source/blender/windowmanager/intern/wm_operator_props.c", "New cube": "source/blender/bmesh/operators/bmo_primitive.c"}
def get(v, f):
    p = os.path.join(D, v + "-" + os.path.basename(f))
    if not os.path.exists(p):
        with U.urlopen(f"https://raw.githubusercontent.com/blender/blender/{v}/{f}", timeout=60) as r: open(p, "wb").write(r.read())
    return open(p, encoding="utf-8", errors="replace").read()
def bare(t): t = re.sub(r"/\*.*?\*/", "", t, flags=re.S); t = re.sub(r"//[^\n]*", "", t); return [re.sub(r"\s+", " ", l).strip() for l in t.splitlines() if l.strip()]
def function(t, name):
    m = re.search(r"^[^\n;]*\b" + name + r"\s*\([^;{]*\)\s*\{.*?^\}", t, re.S | re.M); return m[0] if m else ""
for n, f in FILES.items():
    a = {}
    for v in V:
        try: a[v] = bare(get(v, f))
        except Exception as e: print(n, v, "not read:", e)
    print(f"\n== {n}: {f}")
    for v in V:
        if v != "v2.77a" and v in a: d = [l for l in difflib.unified_diff(a["v2.77a"], a[v], lineterm="", n=0) if l[0] in "+-" and l[:3] not in ("+++", "---")]; print(f"   2.77a against {v[1:]}: {len(d)} lines differ of {len(a['v2.77a'])}")
        if v == "v2.79b": [print("      ", l[:170]) for l in d[:60]]
def safe(v, f):
    try: return get(v, f)
    except Exception: return ""
print()
SAME = lambda t: re.sub(r"MEM_(\w+?)N\(sizeof\(([^()]*)\) \* ([^;]*?), ", r"MEM_\1N(\2, \3, ", " ".join(bare(t)))
for f, names in (("source/blender/editors/mesh/editmesh_select.c", ["edbm_select_random_exec", "MESH_OT_select_random"]), ("source/blender/windowmanager/intern/wm_operator_props.c", ["WM_operator_properties_select_random", "WM_operator_properties_select_random_seed_increment_get"]),
  ("source/blender/blenlib/intern/rand.c", ["BLI_rng_srandom", "BLI_rng_seed", "BLI_rng_get_float", "BLI_rng_get_int", "rng_step"]), ("source/blender/bmesh/operators/bmo_primitive.c", ["bmo_create_cube_exec"]),
  ("source/blender/blenkernel/intern/subsurf_ccg.c", ["ccgDM_copyFinalVertArray", "ccgDM_copyFinalEdgeArray", "ccgDM_copyFinalLoopArray", "ccgDM_copyFinalPolyArray", "ss_sync_from_derivedmesh", "ss_sync_ccg_from_derivedmesh"]),
  ("source/blender/modifiers/intern/MOD_solidify.c", ["applyModifier", "dm_calc_normal"]), ("source/blender/modifiers/intern/MOD_screw.c", ["applyModifier"])):
    for k in names:
        g = {v: SAME(function(safe(v, f), k)) for v in V}; print(f"function {k}: " + ", ".join(f"{v[1:]} {'absent' if not g[v] else 'same' if g[v] == g['v2.77a'] else 'differs'}" for v in V))
print("\ntable of random numbers (noise.c, hash): " + ", ".join(f"{v[1:]} {'same' if (h := re.search(r'hash.512. = .(.*?)};', safe(v, FILES['Random numbers, table']), re.S)) and h[1].split() == re.search(r'hash.512. = .(.*?)};', safe('v2.77a', FILES['Random numbers, table']), re.S)[1].split() else 'differs'}" for v in V))
