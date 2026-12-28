"""How exactly do the notes lie on semitones?   python -B tune.py > tune.txt    First reference (237.54 s, right) at speeds in steps of 0.001 semitone round its strongest places in hits.tsv."""
import csv, collections; import lib as L; L.SR = 8000; from lib import *; SR = 8000
A = dec(RATEF, SR); R = [ready(A[c]) for c in (0, 1)]; H = [r for r in csv.DictReader(open(D / "hits.tsv"), delimiter="\t") if r["reference"] == "S00" and float(r["likeness"]) > .5]; ref = torch.tensor(R[1][int(237.56 * SR):int((237.56 + .9 * B2) * SR)], device=G); o = collections.defaultdict(list)
for h in H:
    s0 = round(float(h["semitones"])); t = float(h["start"]); y = torch.tensor(R["LR".index(h["side"])][int((t - .05) * SR):int((t + 1.6) * SR)], device=G); b = (0,)
    for d in np.arange(-.05, .0501, .001):
        q = resample(ref, 2 ** ((s0 + d) / 12)); q = q[:int(.9 * (B2 if 206 < t < 396 else B3 if t > 400 else .503) * SR)]; q = q / q.norm(); c = torch.fft.irfft(torch.fft.rfft(y, 32768) * torch.fft.rfft(q, 32768).conj(), 32768)[:int(.1 * SR)].abs(); v = float(c.max()) / float(y[int(.05 * SR):int(.05 * SR) + len(q)].norm()); b = max(b, (v, s0 + d))
    o[s0].append((b[1], b[0], t))
for s in sorted(o): print("%+d semitones: %d places, exact pitch middle %.4f, spread %.4f, likeness middle %.2f; by part:" % (s, len(o[s]), np.median([x[0] for x in o[s]]), np.std([x[0] for x in o[s]]), np.median([x[1] for x in o[s]])), *["%s %.4f" % (n, np.median(v)) for n, a, b in (("1", 0, 206), ("2", 206, 400), ("3", 400, 550)) if (v := [x[0] for x in o[s] if a < x[2] < b])])
