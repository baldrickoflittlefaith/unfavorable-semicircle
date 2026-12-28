"""RUN's chords against a collection, NODE's melody and the project's other soundtracks (CHECKS.txt, 4).
   OMP_NUM_THREADS=1 nice PYTHON -I -B compare.py songs choco-data.zip | node | sounds      (numpy, scipy, ffmpeg)"""
import sys, os, json, re, zipfile, subprocess, collections; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
rg = np.random.default_rng(8); NM = "C C# D D# E F F# G G# A A# B".split(); G = json.load(open(HERE + "/chords4.json")); rows = [g for g in G["chords"] if g[0] > 47]; p = G["length"]
FORM = ["F#maj7", "G#7", "F#maj7", "Fm7"] + ["C#maj7", "D#m7"] * 4 + ["F#maj7", "G#7", "F#maj7", "Fm7"] * 3          # confirm.txt
SH = {"maj7": (0, 4, 7, 11), "m7": (0, 3, 7, 10), "7": (0, 4, 7, 10)}
def pcs(c): k = 2 if c[1:2] == "#" else 1; t = np.zeros(12); t[[(NM.index(c[:k]) + i) % 12 for i in SH[c[k:]]]] = 1; return t
Q = np.array([pcs(c) for c in FORM])
if sys.argv[1] == "songs":
    base = dict(zip("CDEFGAB", (0, 2, 4, 5, 7, 9, 11)))
    def tok(v):
        m = re.match(r"^([A-G])([#b]*)(?::?(.*))?$", v.strip())
        if not m: return None
        q = m[3] or ""; minor = bool(re.match(r"(min|m(?!aj)|dim|hdim|-)", q)) or ("b3" in q and not re.match("maj", q)); return (base[m[1]] + m[2].count("#") - m[2].count("b")) % 12 * 2 + minor
    S = {}; meta = {}; z = zipfile.ZipFile(sys.argv[2]); bad = 0
    for n in z.namelist():
        if not n.endswith(".jams"): continue
        try: j = json.loads(z.read(n))
        except Exception: bad += 1; continue
        for a in j.get("annotations", []):
            if "chord" not in a.get("namespace", ""): continue
            d = a["data"]; d = d if isinstance(d, list) else [dict(value=v) for v in d.get("value", [])]; o = []
            for e in d:
                v = e.get("value"); t = tok(v) if isinstance(v, str) else None
                if t is not None and (not o or o[-1] != t): o.append(t)
            if len(o) >= 4: S[n] = np.array(o); fm = j.get("file_metadata", {}); meta[n] = (str(fm.get("artist", ""))[:40], str(fm.get("title", ""))[:50]); break
    names = list(S); parts = collections.Counter(re.sub(r"[_\-]?\d+.*", "", os.path.basename(n)) for n in names); print(f"{len(names)} songs with four or more chords, {sum(map(len, S.values()))} chords after joining repeats; parts {dict(parts)}; unreadable files {bad}")
    I, ii, iii, IV, V, vi = 0, 5, 9, 10, 14, 19; X = (IV, vi); A = [(IV,), (V,), X, (iii,)]; Bb = [(I,), (ii,)]
    P1 = [A + Bb * 2]; P2 = [(A * 3)[k:k + 8] for k in range(4)]; P3 = [(Bb * 5)[k:k + 8] for k in (0, 1)]; a1 = [(A * 3)[k:k + 5] for k in range(4)]; b1 = [(Bb * 3)[k:k + 4] for k in (0, 1)]
    CH = "ABCDEFGHIJKLMNOPQRSTUVWX"; rx = lambda pats, k: re.compile("|".join("".join("[" + "".join(CH[(v + 2 * k) % 24] for v in al) + "]" for al in pt) for pt in pats))
    every = lambda pats: re.compile("|".join(rx(pats, k).pattern for k in range(12))); E = [every(P1), every(P2), every(P3), every(a1)]; ka = [rx(a1, k) for k in range(12)]; kb = [rx(b1, k) for k in range(12)]
    def count(L):
        H = [[] for _ in range(4)]
        for i, s in enumerate(L):
            w = "".join(CH[v] for v in s)
            for q in range(3):
                if E[q].search(w): H[q].append(i)
            if E[3].search(w) and any(ka[k].search(w) and kb[k].search(w) for k in range(12)): H[3].append(i)
        return [len(h) for h in H], H
    c, H = count([S[n] for n in names])
    step = {0: collections.Counter(), 1: collections.Counter()}
    for s in S.values():
        for a, b in zip(s[:-1], s[1:]): step[a % 2][(b // 2 - a // 2) % 12 * 2 + b % 2] += 1
    tab = {k: (np.array(list(v)), np.array(list(v.values())) / sum(v.values())) for k, v in step.items()}
    def chain(n, s0):
        d = {k: rg.choice(t[0], n, p=t[1]) for k, t in tab.items()}; o = [int(s0)]
        for i in range(n - 1): a = o[-1]; x = int(d[a % 2][i]); o.append((a // 2 + x // 2) % 12 * 2 + x % 2)
        return np.array(o)
    L = [count([chain(len(s), s[0]) for s in S.values()])[0] for _ in range(20)]; L = np.array(L)
    for q, nme in enumerate(("P1 turn from A to B, 8 chords", "P2 A twice, 8 chords", "P3 B, 8 chords", "P4 A once and B twice in one key")):
        print(f"{nme}: {c[q]} songs; chain {L[:, q].mean():.1f} on average (highest {L[:, q].max()})"); print("     ", "; ".join(f"{meta[names[i]][0]} - {meta[names[i]][1]} [{os.path.basename(names[i])[:-5]}]" for i in H[q][:25]))
elif sys.argv[1] == "node":
    M = "C4 F4 A3 D5 D5 B3 A4 G3 E4 C4 E4 F5 E5 D5 E4 F5 E4 C5 E4 D5 C4 F4 D4 E4 E4 E5 E4 E4 E3 E4".split(); m = np.array([NM.index(v[:-1]) for v in M]); n = len(m); sp = 2 ** np.linspace(-2, 2, 17); idx = []
    for s in sp:
        d = 11.25 * s; st = np.arange(0, 24 * p - d, 1.0) if d < 24 * p else np.array([0.])
        for a in st: idx.append(np.minimum(((a + (np.arange(n) + .5) * d / n) / p).astype(int), 23))
    idx = np.array(idx); K = np.array([np.roll(Q, -k, 1) for k in range(12)])            # K[k, chord, melody name]: is the note, moved up k, in the chord
    def best(m): v = np.array([K[k][idx, m[None]].mean(1) for k in range(12)]); a = np.unravel_index(v.argmax(), v.shape); return v.max(), a
    b, a = best(m); lk = np.array([best(rg.permutation(m))[0] for _ in range(2000)]); print(f"NODE's melody on RUN's chords: best share of chord notes {100 * b:.0f}%, moved up {a[0]} semitones, row {a[1]} of {len(idx)} placings; same notes in random order {100 * lk.mean():.0f}% on average, as good or better in {100 * (lk >= b - 1e-9).mean():.1f}% of 2,000")
elif sys.argv[1] in ("sounds", "one"):
    P = "/".join(HERE.split("/")[:-2]); r = 4410; hz = lambda m: 440 * 2 ** ((m - 69) / 12); W = r; F = np.fft.rfftfreq(2 * W, 1 / r); ms = np.arange(43, 77); ed = [(np.searchsorted(F, hz(m - .4)), np.searchsorted(F, hz(m + .4)) + 1) for m in ms]
    def chroma(f, t0=0, dur=600):
        x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", str(t0), "-t", str(dur), "-i", f, "-map", "0:a:0", "-ac", "1", "-ar", str(r), "-f", "f32le", "-"], capture_output=True).stdout, "<f4"); o = []
        for i in range(0, len(x) - W, r // 2):
            S = np.abs(np.fft.rfft(x[i:i + W] * np.hanning(W), 2 * W)); v = np.array([S[a:b].max() for a, b in ed]) + 1e-7; v = np.log(v); v = v - np.convolve(np.pad(v, 3, "edge"), np.ones(7) / 7, "valid"); c = np.zeros(12); np.add.at(c, ms % 12, np.clip(v, 0, 3)); o.append(c)
        C = np.array(o).reshape(-1, 12); C = C - C.mean(0) if len(C) else C; return C / (np.sqrt((C ** 2).sum(1)).mean() + 1e-9) if len(C) else C
    def scan(C, Qs, L=24):
        """best mean agreement of the chords Qs with the sound, over 12 keys, 5 speeds, every start; pieces of 12 chords"""
        out = np.full(len(Qs), -9.); C2 = np.cumsum(np.r_[np.zeros((1, 12)), C], 0)
        for u in (.5, 2 ** -.5, 1, 2 ** .5, 2):
            w = p * u * 2; e = np.round(np.arange(L + 1) * w).astype(int)
            if e[-1] > len(C): continue
            s = np.arange(0, len(C) - e[-1] + 1, 2); seg = np.stack([C2[s + e[j + 1]] - C2[s + e[j]] for j in range(L)], 1) / w        # starts, chords, 12
            for k in range(12): out = np.maximum(out, np.einsum("sjc,qjc->qs", np.roll(seg, -k, 2), Qs).max(1) / L)
        return out
    Qc = Q - Q.mean(0); Qc = Qc / np.sqrt((Qc ** 2).sum(1)).mean(); L = 12; rand = np.array([Qc[:L]] + [Qc[:L][rg.permutation(L)] for _ in range(300 if sys.argv[1] == 'sounds' else 5000)])
    man = dict(l.split("\t")[:2] for l in open(HERE + "/sounds.tsv").read().splitlines()); ps = []
    if sys.argv[1] == "one":           # one soundtrack more closely: its best fit, and 5,000 random orders
        C = chroma(P + "/" + man[sys.argv[2]]); v = scan(C, rand, L); print(f"{sys.argv[2]}: {len(C) / 2:.0f} s, {v[0]:.3f}, random orders as good {100 * (v[1:] >= v[0]).mean():.2f}% of 5,000 (highest {v[1:].max():.3f})")
        names = {n: Qc[FORM.index(n)] for n in dict.fromkeys(FORM)}; same = np.array([Qc[:L]] + [np.array([Qc[:L][j] for j in np.roll(np.arange(L), s)]) for s in range(1, L)]); print("   RUN's order begun at its 1st to 12th chord:", np.round(scan(C, same, L), 3).tolist())
        full = scan(C, np.array([Qc] + [Qc[rg.permutation(24)] for _ in range(500)]), 24); print(f"   all 24 chords: {full[0]:.3f}, random orders as good {100 * (full[1:] >= full[0]).mean():.1f}%" if full[0] > -5 else "   too short for all 24 chords"); sys.exit()
    for nme, f in man.items():
        C = chroma(P + "/" + f, 48 if nme.endswith("/run") else 0, 100 if nme.endswith("/run") else 600); v = scan(C, rand, L)
        if v[0] < -5: print(f"   {nme}: too short"); continue
        if v[1:].std() < 1e-6: print(f"   {nme}: silent"); continue
        ps.append(((v[1:].mean() - v[0]) / -v[1:].std(), nme, v[0], v[1:].max(), (v[1:] >= v[0]).mean()))
    ps.sort(reverse=True); print(f"{len(ps)} soundtracks long enough (12 chords at half length, 24 s); RUN's first 12 chords, 12 keys, 5 speeds, every second; luck: the 12 chords in random order, 300 times")
    for q in ps[:12] + [q for q in ps[12:] if q[1].endswith("/run")]: print(f"   {q[1]}: {q[2]:.3f}, highest of random orders {q[3]:.3f}, as good in {100 * q[4]:.1f}%, {q[0]:.1f} standard deviations")
