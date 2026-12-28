"""Are "no dots" in the disputed NEO, AZO, NODE, DIFF and GEN safe? BRING's MP4 has lost the dots that its WebM has. Data spent on a frame, against the number of 4 x 4 blocks that differ from one plain colour, shows how hard each copy was compressed.   python3 -B analysis/dots-formats/none.py
Also: the largest distance of any single pixel from the plain colour in plain parts of 10 x 10 (a faint trace of a dot), as the 99th percentile over frames."""
import glob, numpy as np, sys; sys.argv = [""]; exec(open("analysis/dots-formats/formats.py").read().split('print("ACCEPTED, both')[0])
X = T + "Third YouTube/"; F = [("BRING", glob.glob("one-offs/second-channel/*BRING*.webm")[0]), ("BRING", glob.glob("one-offs/second-channel/*BRING*.mp4")[0])] + [(n, f"{X}♐{n}.{x}") for n, x in (("NEO", "mp4"), ("NODE", "mp4"), ("DIFF", "webm"), ("GEN", "mp4"))] + [(f"AZO {k}", sorted(glob.glob(glob.escape(X) + "AZO series/*"))[k]) for k in (0, 3)]
for n, f in F:
    c, N, bits, d = info(f); P = frames(f, d, 12, 60); busy = []; out = []; cnt = []
    for y in (y for p in P for y in p):
        q = y.reshape(5, 10, 5, 10).transpose(0, 2, 1, 3).reshape(25, 100); m = np.median(q, 1)[:, None]; e = np.abs(q - m); plain = (e < 12).mean(1) >= .97; busy.append(1 - plain.mean())
        if plain.any(): out.append(e[plain].max()); cnt.append((e[plain] > 25).sum() / plain.sum() * 25)
    print(f"{n:8} {f[-5:]:5} {c:5} {bits:7.0f} bits a frame | share of 25 parts that are not plain {np.mean(busy):.2f} | pixels over 25 levels out, for a whole frame {np.mean(cnt):.2f} | strongest pixel in the plain parts: middle {np.median(out):.0f}, highest 1% {np.percentile(out, 99):.0f}")
