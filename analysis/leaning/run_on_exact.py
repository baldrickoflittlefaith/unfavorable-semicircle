"""Runs an older script unchanged, but BROTHER and CLEAN come from the corrected arrays whenever it opens set.npz, and everything it writes under analysis/ goes to analysis/leaning/OUT/ instead.
   [ONLY=BROTHER,CLEAN] [LEAN=1] [SUB=file with replacements] nice PY -B analysis/leaning/run_on_exact.py OUT SCRIPT ARGUMENTS...      (project folder)
ONLY: the set holds these pictures only. LEAN=1: the old arrays, to repeat an old run in the same way. SUB: a Python file with S = [(old text, new text), ...], used on the script's own text, each once and only if found."""
import sys, os, io, builtins, numpy as np
sys.path.insert(0, "analysis/leaning"); import fix
out, script = sys.argv[1:3]; sys.argv = sys.argv[2:]; ROOT = os.path.realpath("."); BASE = os.path.join(ROOT, "analysis"); OUT = os.path.join(BASE, "leaning", out); os.makedirs(OUT, exist_ok=True)
_load, _open, _replace = np.load, builtins.open, os.replace; only = [k for k in os.environ.get("ONLY", "").split(",") if k]
def away(p):
    q = os.path.realpath(os.fspath(p)); return os.path.join(OUT, os.path.basename(q)) if q.startswith(BASE + os.sep) and not q.startswith(OUT) else p
def load(f, *a, **k):
    if isinstance(f, (str, os.PathLike)) and str(f).endswith("shared-sources/set.npz"):
        Z = fix.Set({n: v for n, v in _load(f).items()}) if os.environ.get("LEAN") else fix.load(f); return fix.Set({n: Z[n] for n in Z if not only or n in only})
    return _load(f, *a, **k)
def opened(f, mode="r", *a, **k):
    if isinstance(f, (str, os.PathLike)):
        if set(mode) & set("wax+"): f = away(f)
        elif isinstance(away(f), str) and os.path.exists(away(f)) and os.path.realpath(os.fspath(f)).startswith(BASE): f = away(f)
    return _open(f, mode, *a, **k)
fixload = fix.np.load; fix.np = type("N", (), {**{k: getattr(np, k) for k in ("round", "clip")}, "load": staticmethod(_load)})
np.load = load; builtins.open = io.open = opened; os.replace = lambda a, b: _replace(away(a), away(b))
sys.path.insert(0, os.path.dirname(os.path.abspath(script))); s = _open(script).read()
if os.environ.get("SUB"):
    d = {}; exec(_open(os.environ["SUB"]).read(), d)
    for a, b in d["S"]: assert s.count(a) == 1, a; s = s.replace(a, b)
G = {"__name__": "__main__", "__file__": os.path.abspath(script)}; files = []
_o2 = builtins.open
def kept(*a, **k): f = _o2(*a, **k); files.append(f) if f.writable() else None; return f
builtins.open = io.open = kept
try: exec(compile(s, script, "exec"), G)
finally: [f.close() for f in files if not f.closed]      # written out before the interpreter ends
