"""Do the first two frames of each SLIM video belong to the list?   nice PYTHON -B analysis/slim-page/v2/first_two.py MP4FOLDER > analysis/slim-page/v2/first_two.txt
Written on 25 December 2026 before the run, after more.py (A) had shown that frames 21,600 and 21,601 of a video show the corners due if the list goes on, while frames 0 and 1 of the next video, which stand at the same places when the videos are joined by their first 21,600 frames, do not look like these corners.
READING TO TEST: in each file the list occupies frames 2 to 21,601, exactly twelve minutes, and frames 0 and 1 are something else. The older page said that frames 0 and 1 of SLIM 0 are the last two corners of a round that was not sent, because every video was joined from frame 0.
D1. For SLIM 1 to 3 the misfit (tint allowed) of frames 0 and 1 to the corners due there (as the older joining has it) against that of frames 21,600 and 21,601 of the video before. The reading holds if at least 5 of the 6 later frames are over 10 levels off or over the misfit of the earlier frame, and the 7 extra frames are again
    the best of all shifts. If both sets fit, the videos overlap by two frames.
D2. Frames 0 and 1 in the MP4: within 6 levels of the WebM they were in the upload.
D3. Do frames 0 and 1 of the four videos show corners at one other common place of the list (each video with its own round colours, shift -7,000 to 6,999 from the due place)? Best shift against the second and the middle. Also: is any of the eight equal (3 levels) to a frame within 5 frames, to the last frames of its file, or to one of the other seven?
D4. With frames 2 to 21,601 of each file joined, the list has 4 x 21,600 frames: whole squares at each border of two videos? 21,600 / 3 = 7,200."""
import sys, io, contextlib, numpy as np
src = open("analysis/slim-page/v2/more.py").read().replace('exec(compile(src, "again.py", "exec"), globals())', 'exec(compile(src, "again.py", "exec"), globals())')
with contextlib.redirect_stdout(io.StringIO()): exec(compile(src, "more.py", "exec"), globals())
D = np.concatenate([c[2:N + 2] for c in C])                              # the new joining: place = index mod 14,130
clean = {}; quiet_at = quiet[(((np.arange(len(D)) + 2) / p0 % 1) * 40).astype(int)]
for r in range(7):
    for k, L in g.items():
        q = np.array(L) + r * R; q = q[q < len(D)]; u = q[quiet_at[q]]; clean[r, k] = (np.median(D[u], 0) if len(u) else np.percentile(D[q], 75, 0) if len(q) else None, len(q))
print("D1. at each border of two videos: the corner due, without tint (its colour from frames other than these); the end of the earlier file; the start of the later file")
for v in range(3):
    for j in (0, 1):
        i = (v + 1) * N - 2 + j; r, p = divmod(i, R); k = int(P[p]); q = np.array(g[k]) + r * R; q = q[(q < len(D)) & (q != i)]; u = q[quiet_at[q]]
        ref = np.median(D[u], 0) if len(u) else np.percentile(D[q], 75, 0); print(f"   place {p} of round {r + 1}: due {ref} from {len(u) or len(q)} frames{'' if len(u) else ' (none quiet)'} | SLIM {v} frame {21600 + j} {C[v][21600 + j]} off by {tdist(C[v][21600 + j], ref):.1f} | SLIM {v + 1} frame {j} {C[v + 1][j]} off by {tdist(C[v + 1][j], ref):.1f}")
print("D2. frames 0 to 3, WebM and MP4:"); [print(f"   SLIM {v}: {C[v][:4].tolist()} | {M4[v][:4].tolist()}") for v in (0, 2, 3)]; print(f"   SLIM 1 (WebM only): {C[1][:4].tolist()}")
six = [(v, j) for v in (1, 2, 3) for j in (0, 1)]
def sc2(s, src):
    z = []
    for v, j in six:
        i = v * N - 2 + j + s; k = (i // R, int(P[i % R])); c, n = clean.get(k, (None, 0))
        if c is None: return np.nan
        z.append(np.log(3 + tdist(src(v, j), c)))
    return np.mean(z)
sh = np.arange(-7000, 7000)
for nm, src in (("frames 21,600 and 21,601 of SLIM 0 to 2", lambda v, j: C[v - 1][21600 + j]), ("frames 0 and 1 of SLIM 1 to 3", lambda v, j: C[v][j])):
    z = np.array([sc2(s, src) for s in sh]); o = np.argsort(np.where(np.isnan(z), 9, z))[:4]; print(f"D3. {nm}: best shifts {[(int(sh[i]), round(float(np.exp(z[i]) - 3), 1)) for i in o]}, middle {np.exp(np.nanmedian(z)) - 3:.1f}, place of shift 0: {int((z < z[7000]).sum()) + 1} of {(~np.isnan(z)).sum()}")
E8 = [(v, j) for v in range(4) for j in (0, 1)]
for v, j in E8:
    x = C[v][j]; near = [(f, round(float(dist(C[v][f], x)), 1)) for f in list(range(2, 7)) + list(range(21595, 21602)) if dist(C[v][f], x) < 3]; oth = [(a, b) for a, b in E8 if (a, b) != (v, j) and dist(C[a][b], x) < 3]; print(f"   SLIM {v} frame {j}: equal frames near by or at the end {near}; among the other seven {oth}")
print("D4. squares in 21,600 frames:", N / 3, "| list frames in all", len(D), "| after six rounds", len(D) - 6 * R, "=", (len(D) - 6 * R) / 3, "squares | rounds begin at", [(f"SLIM {k * R // N}", k * R % N + 2) for k in range(7)])
strict = (((np.arange(len(D)) + 2) / p0 % 1) > .12) & (((np.arange(len(D)) + 2) / p0 % 1) < .38); cs = np.full((2, len(G), 3), np.nan)
for n_, r in enumerate((0, 5)):
    for k, L in g.items():
        q = np.array(L) + r * R; q = q[strict[q]]
        if len(q): cs[n_, k] = np.median(D[q], 0)
kk = ~np.isnan(cs).any((0, 2)); M_ = turn(cs[0, kk], cs[1, kk]); v = agree(cs[0, kk], cs[1, kk]); bs = [np.degrees(np.arccos((np.trace(turn(cs[0, kk][i], cs[1, kk][i])) - 1) / 2)) for i in rng.integers(0, kk.sum(), (500, kk.sum()))]
print(f"The turn from corners seen in the middle of the quiet part (under 3% tinted) in rounds 1 and 6: {kk.sum()} corners, {np.degrees(np.arccos((np.trace(M_) - 1) / 2)):.1f} degrees ({np.percentile(bs, [2.5, 97.5]).round(1)}), agreement on the unused half {v[0]:.3f}, left {v[2]:.1f}")
