"""Was BRILL 49999 made from the FILE behind ♐150399, or from the public clip itself, slowed down?
In the clip the file's bytes became heights by the A-law rule, which reorders them: byte 0xD5 is silence, 0x55 is almost silence, 0x2A and 0xAA are the two ends. If someone slowed the clip, BRILL 49999 holds those heights. If someone opened the file itself as plain 8-bit sound, it holds the bytes.
Both are laid on the same 22 pieces that lead_check.py found (offset 1,152, 2,400 a second), and compared piece by piece. Other rules of reading the same bytes (signed 8-bit, mu-law) are given as further rivals.
MARKS, written before running: the file is shown if the plain bytes fit better than the clip's heights in at least 18 of 22 pieces and at least 1.5 times as well on average; the clip if the reverse; else undecided."""
import numpy as np, contextlib, io
with contextlib.redirect_stdout(io.StringIO()): exec(open("analysis/brill49999-package/lead_check.py").read())
x = dec(clip, 0); b = to_bytes(x); s8 = np.where(b > 127, b - 256, b)
def mulaw(b): b = 255 - b.astype(int); s = ((b & 15) << 3) + 132; s = (s << ((b >> 4) & 7)) - 132; return np.where(b & 128, -s, s).astype(float)
forms = {"plain bytes (the file, opened as 8-bit sound)": b, "the clip's heights (the clip, slowed)": x, "bytes as signed numbers": s8, "bytes by the mu-law rule": mulaw(b), "the clip's heights without sign": np.abs(x)}
X = np.diff(read(2400)); T = {}
line = [k for k, q, _ in P if abs(q - 1152) <= 3]
for name, F in forms.items():
    F = np.diff(F); r = []
    for t in line:
        a = X[t * 2400:t * 2400 + 4800]; p = round((t - .327) * 2400) + 1152; r.append(max(float(np.corrcoef(a, F[p + d:p + d + 4800])[0, 1]) for d in (-1, 0, 1)))
    T[name] = np.array(r); print(f"{name}: average likeness {T[name].mean():.3f}, by piece {np.round(T[name], 2).tolist()}")
A, C = T[list(T)[0]], T[list(T)[1]]; print(f"plain bytes better than the clip's heights in {(A > np.abs(C)).sum()} of {len(A)} pieces; ratio of averages {A.mean() / max(abs(C.mean()), 1e-3):.1f}")
# The pieces were found with the plain bytes. So that this does not favour them, the search is run again with the clip's heights, over the whole file.
for name in list(forms)[:4]: run(forms[name], 2400, "   searched anew with " + name)
