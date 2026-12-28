"""Test 1b, step 2: the seconds of scope_loop.tsv and 20 plants, mixed, on sheets of 60. Writes scope_eye-N.png and scope_eye_key.tsv (open last). Run: python3 -B scope_eye.py"""
import sys, io, contextlib, subprocess, csv, numpy as np
sys.path.insert(0, "analysis/mnat-round14")
from scope_loop import loop; from scope_scan import SR
from PIL import Image, ImageDraw
src = open("analysis/mnat-round14/scope_sheet.py").read().split("F = {l.split")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
P = [loop(c.astype(float)) for _, _, c in items]; print("plants, likeness of round to round:", [round(p[0], 2) if p else None for p in P]); print("plants with 0.8 or more:", sum(bool(p) and p[0] >= .8 for p in P), "of 20")
F = {l.split("\t")[0]: l.rstrip("\n").split("\t")[3] for l in open(D + "scope_list.tsv")}; n = 0; tr = 0
for r in csv.reader(open(D + "scope_loop.tsv"), delimiter="\t"):
    if r[0] == "title": continue
    tr += 1
    if not r[3].strip(): continue
    n += 1
    for q in r[3].split():
        s, p, hz = q.split(":"); x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", s, "-t", "1", "-i", F[r[0]], "-vn", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, 2)
        if len(x) > 1000: items.append(("REAL", f"{r[0]} at {s} s, {p}, {hz} a second", x))
print(f"different sounds tested: {tr}; with at least one such second: {n}; panels {len(items)}")
o = rng.permutation(len(items)); S = 150; key = open(D + "scope_eye_key.tsv", "w"); C, Rr = 12, 6
for sh in range(0, len(o), C * Rr):
    im = Image.new("L", (C * S, Rr * (S + 13)), 40); dr = ImageDraw.Draw(im)
    for n, i in enumerate(o[sh:sh + C * Rr]):
        k, name, x = items[i]; x = x - x.mean(0); q = np.quantile(np.abs(x), .998, axis=0) + 1e-9; u = np.clip((x[:, 0] / q[0] + 1.1) / 2.2 * S, 0, S - 1).astype(int); w = np.clip((1.1 - x[:, 1] / q[1]) / 2.2 * S, 0, S - 1).astype(int)
        h = np.bincount(w * S + u, minlength=S * S).reshape(S, S).astype(float); h = (np.minimum(h / max(np.quantile(h[h > 0], .97), 1), 1) ** .5 * 255).astype(np.uint8); X, Y = n % C * S, n // C * (S + 13); im.paste(Image.fromarray(h[:S - 2, :S - 2]), (X, Y + 13)); dr.text((X + 3, Y), str(sh + n + 1), fill=255); key.write(f"{sh+n+1}\t{k}\t{name}\n")
    im.save(f"{D}scope_eye-{sh // (C * Rr) + 1}.png")
