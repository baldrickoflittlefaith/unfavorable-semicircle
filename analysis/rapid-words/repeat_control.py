"""Control of C3: a piece of a reading planted twice between strokes.  PY -B analysis/rapid-words/repeat_control.py WORK plant ; PYTORCH -B analysis/rapid-words/repeat_control.py WORK find > analysis/rapid-words/repeat-control.txt"""
import sys, json, os, numpy as np; W, MODE = sys.argv[1:3]; _a = sys.argv; sys.path.insert(0, "analysis/rapid-words"); LEV = (12, 0, -6, -12)
if MODE == "plant":
    import model as O; from scipy.signal import butter, sosfiltfilt; P = json.load(open(W + "/model.json")); t = json.load(open(W + "/strokes.json"))["t"]; bp = butter(4, (100, 4800), "band", fs=44100, output="sos"); N = [l.split("\t")[0] for l in open(W + "/list.tsv") if l.split("\t")[1] == "reading"]; rows = []; os.makedirs(W + "/plant2", exist_ok=True)
    for lev in LEV:
        for f in range(10):
            rng = np.random.default_rng(9000 + 100 * lev + f); z = O.filt(O.noise(rng), P["eq"]); zb = sosfiltfilt(bp, z).std(); add = np.zeros(O.L); gain = np.ones(O.L); n = int(.8 * 44100)
            for q in range(4):
                s = sosfiltfilt(bp, np.load(f"{W}/k/{N[int(rng.integers(len(N)))]}.npy").astype(float)); cs = np.r_[0, np.cumsum(s * s)]; E = (cs[n:] - cs[:-n])[::441]; a = int(rng.choice(np.flatnonzero(E > np.quantile(E, .6)))) * 441; w = s[a:a + n] * np.hanning(n) ** .25; w *= zb * 10 ** (lev / 20) / w.std(); u, v = q * 6 + rng.uniform(.5, 4.5), 24 + q * 6 + rng.uniform(.5, 4.5)
                for p in (u, v): i = int(p * 44100); add[i:i + n] += w; gain[i:i + n] = 1 / np.sqrt(1 + 10 ** (lev / 10))
                rows.append((lev, f, u, v))
            O.cut((z + add) * gain, O.strokes(t), 7000 + 10 * f + lev, P["g"], P["a"]).astype("<f4").tofile(f"{W}/plant2/{lev}_{f}.f32")
    json.dump(rows, open(W + "/plant2.json", "w")); sys.exit()
sys.argv = [_a[0], W, "lib"]; import waves as V, torch; rows = json.load(open(W + "/plant2.json")); B = json.load(open(W + "/repeat-bounds.json"))
for lev in LEV:
    got = {.4: 0, .8: 0}; m = 0; key = None
    for l, f, u, v in rows:
        if l != lev: continue
        m += 1
        if key != f: x = V.down(np.fromfile(f"{W}/plant2/{l}_{f}.f32", "<f4").astype(float)); X = np.fft.rfft(x); X[np.fft.rfftfreq(len(x), 1 / V.SR) < 300] = 0; y = np.fft.irfft(X, len(x)); H = V.Host(y); key = f
        for d in got:
            n = int(d * V.SR); A = [a for a in range(0, len(y) - n, V.SR // 10) if u - .05 <= a / V.SR <= u + .8 - d + .05]; o = H.run(torch.fft.rfft(torch.tensor(np.array([y[a:a + n] * np.hanning(n) ** .25 for a in A]), dtype=torch.float32, device="cuda"), V.N), [n] * len(A))[0]
            got[d] += any(float(o[i, max(0, int((v - u) * V.SR) + a - 200):int((v - u) * V.SR) + a + 200].max()) > B[str(d)] for i, a in enumerate(A))
    print(f"{lev:+d} dB: repeats found with pieces of 0.4 s {got[.4]} of {m}, of 0.8 s {got[.8]} of {m}", flush=True)
