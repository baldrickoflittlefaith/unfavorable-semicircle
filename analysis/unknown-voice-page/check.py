"""Measures again, with code of its own, the numbers on the wiki page "The unknown voice". Run from the project folder:
  OMP_NUM_THREADS=1 nice python3 -B analysis/unknown-voice-page/check.py > analysis/unknown-voice-page/check.txt
Shares no code with analysis/voice-page/measure.py. Needs the archive of short clips, transcripts/ and ffmpeg."""
import csv, glob, json, os, subprocess, collections as C, numpy as np
A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"; R = 22050
def snd(f, r=R, ch="-ac 1", *o):
    return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", *o, "-i", f, "-map", "0:a:0", *ch.split(), "-ar", str(r), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(float)
FULL = glob.glob("viewer/review/source/*100453-*")[0]; X = snd(FULL); SEG = {s["letter"]: s for s in json.load(open("viewer/review/segments.json"))}
def slide(u, x):                      # normalised likeness of u at every place of x
    n = len(u); m = 1 << (len(x) + n).bit_length(); u = u - u.mean()
    c = np.fft.irfft(np.fft.rfft(x, m) * np.fft.rfft(u, m).conj(), m)[:len(x) - n + 1]; s = np.r_[0, np.cumsum(x)]; q = np.r_[0, np.cumsum(x * x)]
    v = q[n:] - q[:-n] - (s[n:] - s[:-n]) ** 2 / n; return c / np.sqrt(np.maximum(v, 1e-9) * (u @ u))
def ends(a):
    b = 220; e = np.sqrt((a[:len(a) // b * b].reshape(-1, b) ** 2).mean(1)); k = np.flatnonzero(e > 5e-5); return k[0] * b, (k[-1] + 1) * b
def up(a, k=8): F = np.fft.rfft(a); return np.fft.irfft(np.r_[F, np.zeros(len(a) * k // 2 + 1 - len(F))], len(a) * k) * k   # 8 times as many samples, by the Fourier transform
def near(u, w, k=8, r=24):            # highest correlation when w is moved by up to r / 8 samples (0.14 ms); the first and last 30 samples only give room
    c = u[30 * k:-30 * k]; return max(cor(c, w[30 * k + d:len(w) - 30 * k + d]) for d in range(-r, r + 1))
cor = lambda a, b: float(np.corrcoef(a, b)[0, 1])
if __name__ == "__main__":
    V = list(csv.DictReader(open("analysis/videos.csv", encoding="utf-8"))); T = list(csv.DictReader(open("transcripts/retranscribed.csv", encoding="utf-8")))
    print("1. COUNTS"); n = C.Counter((v["series"], v["char"] if len(v["char"]) == 1 else "ABC" if v["char"].startswith("ABC") else "other") for v in V)
    for s in ("unnamed", "brill"): print("  ", s, "one character", sum(k for (a, c), k in n.items() if a == s and len(c) == 1), "reading or its start", n[s, "ABC"], "other", n[s, "other"])
    F = C.defaultdict(set); [F[v["char"]].add(v["audio_md5"]) for v in V if len(v["char"]) == 1]; per = {c: len(F[c]) for c in A}
    print("   videos that say A", n["unnamed", "A"] + n["brill", "A"], "| different sound files by character", per, "sum", sum(per.values()), "| different sounds in all", len({v["audio_md5"] for v in V}))
    print("   status of the transcript", dict(C.Counter(t["status"] for t in T))); both = [t for t in T if len(t["transcript"]) == 1 and len(t["old_transcript"]) == 1 and t["title"] != "♐"]
    print("   one-character videos with an old label", len(both), "right", sum(t["transcript"] == t["old_transcript"] for t in both)); O = C.defaultdict(C.Counter); [O[t["transcript"]].update([t["old_transcript"]]) for t in both]
    print("   labels made by ear:", {c: dict(O[c]) for c in A if set(O[c]) != {c}}, "| always as the place gives:", sum(set(O[c]) == {c} for c in A))
    for se in ("2", "3"): q = [v for v in V if v["series"] == "unnamed" and v["season"] == se and len(v["char"]) == 1]; print("   season", se, len(q), "clips; characters missing:", set(A) - {v["char"] for v in q})
    W = []
    for k in ("el", "ria", "lee", "april-10", "nil", "point"): r = list(csv.DictReader(open(f"transcripts/twitter/{k}.csv", encoding="utf-8"))); r = [q for q in r if len(q["transcript"]) == 1]; W += r; print("  ", k, len(r), "clips, lowest likeness", min(float(q["score"]) for q in r), "highest runner-up", max(float(q["runner_up"].split()[-1]) for q in r))
    b2 = list(csv.DictReader(open("transcripts/brill-second-channel.csv", encoding="utf-8"))); print("   Twitter in all", len(W), "| BRILL 50000 to 50099", len(b2), min(float(q["match_score"]) for q in b2), "| held one-character clips", sum(k for (a, c), k in n.items() if len(c) == 1) + len(W) + len(b2), "with BRILL's ABC", sum(k for (a, c), k in n.items() if len(c) == 1) + len(W) + len(b2) + n["brill", "ABC"])
    print("2. EVERY ONE-CHARACTER SOUND FILE OF THE FIRST CHANNEL, laid along the reading at 22,050 samples a second")
    ex = {}; num = C.Counter(v["audio_md5"] for v in V); [ex.setdefault(v["audio_md5"], v) for v in V if len(v["char"]) == 1]; P = {}; lo, hi, bad = [], [], []
    for h, v in ex.items():
        a = snd("archive-org/first-channel-clips/" + ("original/" if v["series"] == "unnamed" else "brill/") + os.path.basename(v["path"])); i, j = ends(a); q = slide(a[i:j], X); k = int(q.argmax()); best = q[k]; w = q.copy(); w[max(0, k - R // 5):k + R // 5] = 0
        mid = (k + (j - i) / 2) / R; got = min(A, key=lambda c: abs(SEG[c]["start"] + SEG[c]["length"] / 2 - mid)); bad += [h] * (got != v["char"]); lo.append((round(best, 4), v["char"])); hi.append((round(w.max(), 4), v["char"]))
        key = v["char"], v["series"]
        if key not in P or num[h] > P[key][0]: P[key] = num[h], a, k - i, k / R, (k + j - i) / R
    print("   files", len(ex), "in", sum(num[h] for h in ex), "videos; at another character's place:", len(bad), "| lowest", sorted(lo)[:3], "| highest elsewhere", sorted(hi)[-3:])
    print("3. NEIGHBOURING CLIPS THAT OVERLAP: the shared stretch of the two clips compared with each other, not with the reading")
    print("   If the reading had been mixed from separate files whose ends overlap, each clip would resemble the reading but not the other clip. Clips are placed to a whole sample, which spoils hiss, so both are first drawn 8 times finer and moved by up to 3 samples. In brackets: beaten by 1 in 100 comparisons with quiet sound from other places of the reading, moved in the same way")
    for s in ("unnamed", "brill"):
        ok = m = 0
        for c, d in zip(A, A[1:]):
            _, a, la, _, e = P[c, s]; _, b, lb, st, _ = P[d, s]
            if e - st < .055: continue
            i, j = int((st + .01) * R), int((e - .01) * R); u, w = up(a[i - la - 30:j - la + 30]), up(b[i - lb - 30:j - lb + 30]); m += 1
            g = near(u, w); quiet = [t for t in range(100, int(62.5 * R) - (j - i) - 100, 211) if abs(t - i) > R // 2 and X[t:t + j - i].std() < 2 * X[i:j].std()]
            lim = np.percentile([near(u, up(X[t - 30:t + j - i + 30])) for t in quiet], 99); ok += g > lim; print(f"      {s} {c}{d} {e - st:.2f} s  {g:.2f} ({lim:.2f}, {len(quiet)} places)")
        print("     ", ok, "of", m, "pass")
    print("4. THE GAP"); f0 = lambda y, r: (lambda Z: (np.fft.rfftfreq(4096, 1 / r), 10 * np.log10((Z ** 2).mean(0) + 1e-20)))(np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(y, 4096)[::1024] * np.hanning(4096))))
    B = lambda f, d, a, b: 10 * np.log10((10 ** (d[(f >= a) & (f < b)] / 10)).mean())
    for name, g in (("full reading, YouTube", FULL), ("one clip of EL, Twitter", (glob.glob("one-offs/twitter/**/♐EL 1013.mp4", recursive=True) + glob.glob("**/♐EL 1013.mp4", recursive=True))[0])):
        y = snd(g, 44100); f, d = f0(y, 44100); print(f"   {name}: mean level, dB: 1,000-1,600 Hz {B(f, d, 1000, 1600):.0f}; 1,800-4,700 Hz {B(f, d, 1800, 4700):.0f}; 4,900-8,000 Hz {B(f, d, 4900, 8000):.0f}")
        print("     ", " ".join(f"{q}:{d[abs(f - q).argmin()]:.0f}" for q in (1550, 1600, 1640, 1660, 1690, 1710, 1730, 1760, 1800, 4700, 4760, 4780, 4800, 4823, 4845, 4870, 4900)))
    print("5. THE ORDER OF THE SOUND FILES in the generator's list, against the place in the reading (1 to 36). No order is supplied: each number is paired with the sound heard in the clips")
    M = 2147483647; w32 = lambda x: (x + 2 ** 31) % 2 ** 32 - 2 ** 31
    def rnd(seed, n, N):
        a = [0] * 56; mj = w32(161803398 - seed); a[55] = mj; mk = 1
        for i in range(1, 55): j = 21 * i % 55; a[j] = mk; mk = w32(mj - mk); mk = w32(mk + M) if mk < 0 else mk; mj = a[j]
        for _ in range(4):
            for i in range(1, 56): a[i] = w32(a[i] - a[1 + (i + 30) % 55]); a[i] = w32(a[i] + M) if a[i] < 0 else a[i]
        o, p, q = [], 0, 21
        for _ in range(n): p = p % 55 + 1; q = q % 55 + 1; r = w32(a[p] - a[q]); r -= r == M; r = w32(r + M) if r < 0 else r; a[p] = r; o.append(int(r / M * N))
        return o
    for k, seed in (("lee", 260636531), ("nil", 205360484)):
        g = {int(q["number"]): q["transcript"] for q in csv.DictReader(open(f"transcripts/twitter/{k}.csv", encoding="utf-8")) if len(q["transcript"]) == 1}; d = rnd(seed, max(g) + 1, 36); c = C.defaultdict(C.Counter); [c[d[i]].update([A.index(s) + 1]) for i, s in g.items()]
        print("  ", k, "files 0 to 35 hold the sounds at places", [c[i].most_common(1)[0][0] for i in range(36)], "| clips that agree", sum(c[i].most_common(1)[0][1] for i in range(36)), "of", len(g), "| clips of G and Q:", sum(s == "G" for s in g.values()), sum(s == "Q" for s in g.values()))
    print("6. LONGER VIDEOS: each character that the page names, by the most alike of the 36, on the side of the sound named")
    KEY = {c: X[int((SEG[c]["start"] - .05) * R):int((SEG[c]["start"] + SEG[c]["length"] + .05) * R)] for c in A}
    for name, pat, side, L in (("MAX TEND", "*MAX_TEND*", "L", [("F", .99), ("R", 3.76), ("E", 6.37), ("E", 8.56), ("B", 10.73), ("I", 13.04), ("R", 15.08), ("D", 16.81), ("3", 19.57)]), ("nameless", "*vYet7yM9Nc4*", "L", [("1", .53), ("0", 2.3), ("X", 4.2), ("1", 5.66), ("0", 7.54)]), ("LOCK", "*LOCK-P5VLrA8M*", "R", [("L", 27.36), ("O", 29.32), ("C", 31.3), ("K", 33.33)]),
        ("DELOCK", "*DELOCK-NtbGM*", "L", [("I", 14.7), ("A", 20.56), ("M", 22.64), ("N", 27.9), ("O", 29.81), ("T", 31.72), ("H", 36.02)]), ("REDLOC", "*REDLOC-xYmt*", "L", [("R", 27.12), ("E", 29.34), ("D", 31.03), ("L", 33.12), ("O", 35.08), ("C", 37.06), ("K", 39.09)]), ("ZUFCHO", "*ZUFCHO*", "R", [("E", 1.11)])):
        g = [p for p in glob.glob("one-offs/**/" + pat, recursive=True) if p.endswith((".webm", ".mp4", ".mkv"))][0]; y = snd(g, R, "-af pan=mono|c0=" + ("c0" if side == "L" else "c1"), "-t", "45"); out = []
        for c, t in L:
            z = y[max(0, int((t - .7) * R)):int((t + 1.6) * R)]; q = {e: slide(KEY[e], z).max() for e in A}; r = sorted(q, key=q.get)[::-1]; o = r[1] if r[0] == c else r[0]; out.append(f"{c} {q[c]:.2f}/{o} {q[o]:.2f}" + ("" if r[0] == c else " WRONG"))
        print("  ", name, side, os.path.basename(g).rsplit("-", 1)[-1][-6:], "; ".join(out))
