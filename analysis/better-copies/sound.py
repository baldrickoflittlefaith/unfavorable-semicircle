"""python -B sound.py PACKEDFOLDER OUT.tsv PAIRS.tsv [NAME ...]: marks S1, S2, S4, S5, S7 for every video of groups.tsv (or those named)."""
import csv, sys, itertools
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); from lib import *
H = Path(__file__).resolve().parent; P = H.parents[1]; pack = Path(sys.argv[1]); sos = signal.butter(6, [500, 16000], "band", fs=R, output="sos")
real = lambda f: str(pack / f[7:]) if f.startswith("packed/") else str(P / f)
G = {}
for r in csv.DictReader(open(H / "groups.tsv", encoding="utf-8"), delimiter="\t"): G.setdefault(r["video"], []).append(r)
names = [n for n in G if n in sys.argv[4:] or len(sys.argv) < 5]; o = open(sys.argv[2], "w"); q = open(sys.argv[3], "w")
print("video\tfile\tused\tchannels\tunlike\tL-R_dB\tedge\tedge_highest\tloud_dB\ttail_s\ttail_dB\terror3_dB", file=o); print("video\tA\tB\tlikeness\tlowest\tshift_ms\tnext_video\tleft_over_dB\t<500\t500-4k\t4-8k\t8-16k\t>16k", file=q)
db = lambda v: 10 * np.log10(v + 1e-20)
for ni, name in enumerate(names):
    C = [r for r in G[name] if r["a_codec"]]; seen = {}; 
    if not C: continue
    T = min(float(r["a_seconds"]) for r in C); n = 12 if T > 120 else max(1, int(T // 10)); L = min(10.0, T * .8); at = [T * (i + .5) / n - L / 2 for i in range(n)]
    if sum(db((sound(real(C[0]["file"]), t, L, 1) ** 2).mean()) > -80 for t in at) < n / 2:        # mostly silent: look the sounding seconds up
        raw = subprocess.run(ff + ["-i", "file:" + real(C[0]["file"]), "-map", "0:a:0", "-vn", "-ac", "1", "-ar", "8000", "-t", f"{T:.2f}", "-f", "f32le", "-"], capture_output=True).stdout; y = np.frombuffer(raw, "<f4"); y = y[:len(y) // 8000 * 8000].reshape(-1, 8000)
        loud = np.flatnonzero((y ** 2).mean(1) > 1e-8); print(name, "seconds with sound:", len(loud), "of", len(y), file=sys.stderr)
        if len(loud): at = [float(np.clip(loud[int(len(loud) * (i + .5) / n)] - L / 2, 0, T - L)) for i in range(n)]
    data = []
    for r in C:
        ch = int(r["channels"]); X = [sound(real(r["file"]), t - 3, L + 6, ch, float(r["a_seconds"])) for t in at]; data.append(X)
        core = [x[3 * R:3 * R + round(L * R)] for x in X]; dif = max(float(np.abs(x[:, 0] - x[:, -1]).max()) for x in core); m = sum((x ** 2).mean() for x in core) / n
        s = [np.mean([10 ** (spectrum(x[:, c]) / 10) for x in core], 0) for c in range(ch)]; e = [edge(spectrum(x.mean(1) if ch < 2 or dif < 1e-3 else x[:, 0])) for x in core]
        r["m"] = [max(edge(db(v)) for v in s), max(e), db(m), dif, db(sum(((x[:, 0] - x[:, -1]) ** 2).mean() / 4 for x in core) / n)]
        tail = ("", ""); u = float(C[0]["a_seconds"]); d = float(r["a_seconds"])
        if d - u >= 1: y = sound(real(r["file"]), u, min(d - u, 60), ch); tail = (f"{d - u:.1f}", f"{db((y ** 2).mean()):.1f}")
        r["tail"] = tail
    mix = [[x.mean(1) for x in X] for X in data]; other = None
    if len(names) > 1 or len(G) > 1:
        k = list(G)[(list(G).index(name) + 1) % len(G)]; w = next((r for r in G[k] if r["a_codec"]), None)
        if w: t = min(at[0], max(0, float(w["a_seconds"]) - L)); other = sound(real(w["file"]), t - 3, L + 6, int(w["channels"]), float(w["a_seconds"])).mean(1)
    left = {}; core = lambda x: x[3 * R:3 * R + round(L * R)]
    for i, j in itertools.combinations(range(len(C)), 2):
        sc = []; sh = []; AG = np.zeros((2, 5)); E = 0.
        for a, b in zip(mix[i], mix[j]):
            a = core(a)
            if (a ** 2).mean() < 1e-9: continue
            y, d, l = line_up(a, b, 3 * R); sc.append(abs(l)); sh.append(d); v, g = agreement(a, y); AG += v
            E += (signal.sosfiltfilt(sos, a - g * y) ** 2).sum()
        left[i, j] = E
        if sc: 
            ctl = f"{abs(line_up(core(mix[i][0]), other, 3 * R)[2]):.3f}" if other is not None else ""
            print(name, C[i]["file"], C[j]["file"], f"{np.median(sc):.4f}", f"{min(sc):.4f}", f"{np.median(sh) / R * 1000:.3f}", ctl, f"{db(AG[1].sum() / AG[0].sum()):.1f}", *(f"{x:.1f}" for x in db(AG[1] / (AG[0] + 1e-20))), sep="\t", file=q, flush=True)
        else: print(name, C[i]["file"], C[j]["file"], "silent", sep="\t", file=q, flush=True)
    for i, r in enumerate(C):
        e3 = ""
        if len(C) == 3:
            j, k = [z for z in range(3) if z != i]; D = lambda a, b: left[min(a, b), max(a, b)]; tot = sum((signal.sosfiltfilt(sos, core(a)) ** 2).sum() for a in mix[0]); v = (D(i, j) + D(i, k) - D(j, k)) / 2; e3 = f"{db(v / tot):.1f}" if v > 0 else "cannot tell"
        m = r["m"]; print(name, r["file"], r["in_use"], r["channels"], f"{m[3]:.4f}", f"{m[4]:.1f}", m[0], m[1], f"{m[2]:.1f}", *r["tail"], e3, sep="\t", file=o, flush=True)
