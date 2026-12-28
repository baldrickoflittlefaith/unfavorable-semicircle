"""survey.py WORK PROJECT [ID ...] > survey.tsv: the detectors of detect.py on every soundtrack of list.tsv. Up to 3 stretches of 60 s (at 1/6, 1/2, 5/6 of the length; moved on by 60 s, up to 5 times, if silent), each side (left, right; one if they are the same)."""
import sys, subprocess, numpy as np; from detect import *
W, PR = sys.argv[1:3]; lib(W+"/adpcm.so"); K = ["V", "V2", "err", "S", "nS", "D", "law", "H", "claw", "L", "r1", "ph"]; F = lambda v: v if isinstance(v, str) else "%d" % v if isinstance(v, int) else "%.3f" % v
only = sys.argv[3:]
print("id\tgroup\twhat\tside\tstart\tG\tperiod\tchanges\treturn\tedge dB\tedge Hz\trate\thow\t"+"\t".join(K)+"\tP")
def get(f, t, d, ch, r): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", "%.2f" % t, "-i", f, "-t", "%.2f" % d, "-map", "0:a:0", "-ac", str(ch), "-ar", str(r), "-f", "s16le", "-"], capture_output=True).stdout, "<i2").reshape(-1, ch).T
for l in open(H+"/list.tsv"):
    i, g, w, d, ch, f = l.rstrip("\n").split("\t"); d = float(d); ch = min(int(ch), 2); f = PR+"/"+f
    if only and i not in only: continue
    q = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=sample_rate", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip().strip(",")); T = [0] if d <= 75 else [d*a-30 for a in (1/6, .5, 5/6)]
    for t in T:
        for k in range(6):
            x = get(f, t+60*k, min(60, d), ch, q)
            if x.shape[1] > q and abs(x.astype(int)).max() > 60: break
        else: print(i, g, w, "-", "%.0f" % t, "silent", sep="\t"); continue
        S = [("one", x[0])] if ch == 1 else [("both", x[0])] if (x[0].astype(float)-x[1]).std() < .003*max(x[0].std(), x[1].std()) else [("L", x[0]), ("R", x[1])]
        for s, y in S:
            if abs(y.astype(int)).max() < 60: print(i, g, w, s, "%.0f" % t, "silent", sep="\t"); continue
            a = np.flatnonzero(abs(y.astype(int)) > 60); z = y[a[0]:a[-1]+1]; m, o = measure(z, q) if len(z) > 6000 else ({}, []); pv = P(z/32768., q)
            for r, h, v in o: print(i, g, w, s, "%.0f" % (t+60*k), F(m["G"]), "%.2f" % m["P"], m["nG"], F(m["ac"]), "%.1f" % m["edge"][0], "%.0f" % m["edge"][1], "%.2f" % r, h, *[F(v[a]) for a in K], F(pv), sep="\t", flush=True)
