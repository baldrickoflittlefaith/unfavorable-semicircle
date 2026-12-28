"""base.py : the older programs on YouTube's own MP4 of CLEAN. CLEAN_RAR = folder with the archive's files, ROUND7_TMP = folder for the pulses."""
import os, sys, resource; os.environ["OMP_NUM_THREADS"] = "1"; resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, "..", d) for d in ("mnat-round8", "mnat-round7", "clean-left")]
import lib; old = lib.video
lib.video = lambda n, kind="webm": os.environ["CLEAN_RAR"] + "/\u2650CLEAN %d.mp4" % n if kind == "rar" else old(n, kind)
SHIFT = 1468 / 44100                                                          # shift.txt: YouTube's MP4 begins this much later, so times written for the WebM hold
_left = lib.left
lib.left = lambda f, a, b, side=0: _left(f, a + SHIFT, b + SHIFT, side) if f.startswith(os.environ["CLEAN_RAR"]) else _left(f, a, b, side)
def rerun(folder, name, *changes):
    """runs an older program as it stands, with only the replacements given (each must occur)"""
    f = os.path.join(H, "..", folder, name); s = open(f, encoding="utf-8").read()
    for a, b in changes: assert a in s, a; s = s.replace(a, b)
    exec(compile(s, f, "exec"), {"__name__": "__main__", "__file__": f})
