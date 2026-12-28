"""Runs the programs that join FEND's videos twice, untouched and with the corrected frames, and keeps both outputs.
   nice PYTHON -B analysis/fend-page/v2/rerun.py SCRATCH WORK OLDWORK PIECES     (project folder. WORK: dual-faces/decode.py's files; OLDWORK: dual-faces/sheet.py's; PIECES: walk/pieces.py's)
Every program is copied to SCRATCH/old and SCRATCH/new, with the same folders around it. Only the replacements below are made, each must be found, and nothing is written into the project but runs.txt."""
import os, pathlib, re, shutil, subprocess, sys
S, W, O, B = (os.path.abspath(p) for p in sys.argv[1:5]); R = pathlib.Path.cwd(); PY = sys.executable; H = R / "analysis/fend-page/v2"
CUT = ("[:50000]", "[2:50002]"); A = "analysis/"
FIX = {                                        # program: replacements for the corrected list
 "dual-faces/points.py": [CUT],
 "dual-faces/place.py": [("[88211:][:303929*3]", "[88209:][:303930*3]")],
 "dual-faces/charts.py": [("F[2+29403*k:2+29403*(k+1)]", "F[29403*k:29403*(k+1)]")],
 "dual-faces/charts2.py": [("[:50000,:3]", "[2:50002,:3]"), ("F[2+29403*k:2+29403*(k+1)]", "F[29403*k:29403*(k+1)]")],
 "dual-faces/sheet_in.py": [("[2+2*29403:2+3*29403]", "[2*29403:3*29403]")],
 "dual-faces/lead_cross.py": [("[2 + 3 * 29403:]", "[3 * 29403:]")],
 "dual-faces/figure.py": [("303,929", "303,930")],
 "dual-faces/sheet_cmp.py": [], "dual-faces/match.py": [], "dual-faces/fend_model.py": [], "dual-faces/control_fend.py": [], "dual-solid/fendside.py": [],
 "fend-page/walk/pieces_test.py": [("[2 + 3 * 29403:]", "[3 * 29403:]")],
 "fend-page/walk/stop.py": [("[2 + 3 * 29403:]", "[3 * 29403:]")],
 "fend-page/walk/model.py": [("[2 + 3 * 29403:]", "[3 * 29403:]")],
 "fend-page/walk/figures.py": [("c[2:2 + 3 * 29403]", "c[:3 * 29403]"), ("(0, 88211)", "(0, 88209)"), ("(2 + 29403 * (k + e))", "(29403 * (k + e))"), ("c[2 + 3 * 29403:]", "c[3 * 29403:]"), ("303,929", "303,930")],
 "text-pages/fend_check.py": [CUT, ("without the last 2", "without the first 2"), ("p = (g + 1) // 3", "p = g // 3"), ("P[1 + s * 9801:1 + (s + 1) * 9801]", "P[s * 9801:(s + 1) * 9801]"), ("a = (1 + s * 9801) * 3;", "a = s * 9801 * 3 + 1;"), ("P[29404:]", "P[29403:333333]"), ("P[1 + 2 * 9801:1 + 3 * 9801]", "P[2 * 9801:3 * 9801]"),
    ("(0, 88212), (88212, 300000)", "(0, 88210), (88210, 300000)"), ("(88211, 38211, 38211 / 30)", "(88209, 38209, 38211 / 30)"), ("(the first has two frames)", "(the last has one frame)"), ("d[:88212]", "d[:88210]"), ("first 88,212", "first 88,210")],
 "text-pages/figures.py": [CUT, ("p = (np.arange(len(P)) + 1) // 3", "p = np.arange(len(P)) // 3"), ("P[29404:]", "P[29403:333333]"), ("303,929", "303,930")],
 "ramps/fend.py": [CUT, ("p = (g + 1) // 3", "p = g // 3"), ("np.save(TMP + \"/fend.npy\", P)", "P = np.r_[P[:1], P[:333333]]; np.save(TMP + \"/fend.npy\", P)")],      # one place in front, so that the programs which read fend.npy from place 29,404 on stay as they are
 "diagrams-sound/fend_key.py": [],
 "joining/fend_rate.py": [CUT, ("a[2 + k * 29403:2 + (k + 1) * 29403]", "a[k * 29403:(k + 1) * 29403]")],
 "mnat-repo/solids/fend_turn.py": [CUT, ("f[2 + 29403 * k:2 + 29403 * (k + 1)]", "f[29403 * k:29403 * (k + 1)]")],
 "fresh-reader/fend_by_hand.py": [CUT, ("s[2 + 29403 * i:2 + 29403 * (i + 1)]", "s[29403 * i:29403 * (i + 1)]"), ("s[88211:999998]", "s[88209:999999]"), ("s[88211:]", "s[88209:]"), ("s[58808:88202]", "s[58806:88200]")],
 "3d-page/pictures.py": [CUT, ("[88211:]", "[88209:]")],
}
SHORT = {"dual-faces/control_fend.py": ("for t in ((1,2,0),(1,3,0))", "for t in ()"),                                     # only FEND's own line; the control was made without FEND
         "dual-faces/charts2.py": ("for nm,q in S.items():", "print('FEND Y shifts:',R[:,:,0].ravel()); sys.exit()\nfor nm,q in S.items():")}
RUN = [("text-pages/fend_check.py", []), ("text-pages/figures.py", ["order"]), ("ramps/fend.py", []), ("diagrams-sound/fend_key.py", []), ("dual-faces/match.py", [W, O]), ("dual-faces/lead_cross.py", [O + "/chart3.npy", W]), ("dual-faces/sheet_cmp.py", [W, O]),
       ("dual-faces/control_fend.py", [W, O]), ("dual-faces/figure.py", [W, O]), ("dual-faces/fend_model.py", [W, O]), ("dual-solid/fendside.py", [W, O]), ("dual-faces/charts.py", [W]), ("dual-faces/charts2.py", [W]), ("joining/fend_rate.py", []),
       ("mnat-repo/solids/fend_turn.py", []), ("fend-page/walk/pieces_test.py", [W, B]), ("fend-page/walk/stop.py", [W, O]), ("fend-page/walk/figures.py", [W, O]), ("fend-page/walk/model.py", [W]), ("fresh-reader/fend_by_hand.py", ["F"]), ("3d-page/pictures.py", [])]
out = {}
for side in ("old", "new"):
    T = pathlib.Path(S, side); shutil.rmtree(T, ignore_errors=True); (T / A).mkdir(parents=True)
    for n in ("viewer", "archive-org", "tools", "sources", "wiki"): (T / n).symlink_to(R / n)
    for d in {k.split("/")[0] for k in FIX} | {"shorter-pages", "remesh-order", "pictures-study", "turned-shapes", "diagrams-sound"}:       # small files only; big ones are read where they are
        for f in (R / A / d).rglob("*"):
            if f.is_file() and f.suffix in (".py", ".npy", ".npz", ".rgb", ".txt", ".ttf") and "v2" not in f.parts:
                g = T / f.relative_to(R); g.parent.mkdir(parents=True, exist_ok=True); shutil.copy(f, g) if f.suffix == ".py" else g.symlink_to(f)
    (T / A / "3d-page/thumbs").mkdir(parents=True, exist_ok=True); w = T / A / "ramps/work"; shutil.rmtree(w, ignore_errors=True); w.mkdir(parents=True)
    for k, L in FIX.items():
        p = T / A / k; t = p.read_text()
        if side == "new":
            for a, b in L: assert a in t, (k, a); t = t.replace(a, b)
        if k in SHORT: a, b = SHORT[k]; assert a in t, k; t = t.replace(a, b)
        if k == "3d-page/pictures.py":         # only FEND's small picture
            i = t.index("br = np.concatenate"); fe = re.search(r"fe = np\.concatenate.*?mean\(1\)", t)[0]; fe = fe.replace("; fe = fe", "\nfe = fe"); t = t[:i] + fe + '\ncloud(fe, 300, (-.2, .12)).quantize(64, dither=0).save(D + "thumbs/fend.png", optimize=True); print(len(fe))\n'
        p.unlink(); p.write_text(t)
    F = pathlib.Path(S, "byhand"); F.mkdir(exist_ok=True)
    for v in range(20):
        if not (F / f"fend{v}.rgb").exists(): (F / f"fend{v}.rgb").symlink_to(R / f"viewer/composites/series/fend-{v}.rgb")
    for k, a in RUN:
        if k == "dual-faces/match.py": pass
        a = [str(F) if q == "F" else q for q in a]; q = subprocess.run([PY, "-B", A + k, *a], cwd=T, capture_output=True, text=True, env={**os.environ, "OMP_NUM_THREADS": "2", "OPENBLAS_NUM_THREADS": "2"}); out[side, k] = q.stdout + ("" if q.returncode == 0 else "FAILED: " + q.stderr[-1500:]); print(side, k, q.returncode, flush=True)
strip = lambda t: re.sub(r"; \d+s$", "", t.replace(S, "SCRATCH"), flags=re.M).splitlines()
with open(H / "runs.txt", "w") as f:
    print("Old and new output of every program run again. Lines that agree are counted; lines that differ stand below each other.", file=f)
    for k, _ in RUN:
        a, b = strip(out["old", k]), strip(out["new", k]); same = sum(x == y for x, y in zip(a, b)); print(f"\n=== {k}: {same} of {max(len(a), len(b))} lines the same", file=f)
        for i in range(max(len(a), len(b))):
            x, y = (l[i] if i < len(l) else "-" for l in (a, b))
            if x != y: print("  old", x, "\n  new", y, file=f)
