"""Lead's check of "HOLDOUT is a text, one second of noise per character, and the text is the poem". Shares no code with the other programs. Used from the claim: the piece length, 44,106.129 samples, and the idea itself.   python3 lead_check.py VIDEO
1. GROUPS. Each second is compared with one example of every kind met so far (highest correlation within 80 samples); under 0.8 with all of them it starts a new kind. No text is used. A text of one alphabet gives few kinds; plain noise gives thousands.
2. KEY. The kinds of seconds 1 to 100 are laid on every place of the poem (letters and spaces only, capitals kept, runs of space as one). Fit = share of the 100 that a one-to-one key explains. The same for 200 poems with the words in random order.
3. READING. The key from the best place is used on ALL seconds, unchanged. Kinds not met in the first 100 are printed as "?". Nothing of the poem enters here.
CHANGED after the first run, which gave 34 kinds up to second 5,495 (after it the sound is another one) but a fit of only 0.33: the poem file marks supplied letters with square brackets, which had become spaces, and line ends had been written as spaces. Brackets are now dropped, and line ends give nothing, as in the sound ("man" runs into "the"). Marks unchanged.
PASS, fixed before running: under 60 kinds; fit of the true place 0.95 or more and at least 0.3 above the best shuffled poem; the reading of seconds 101 onwards agrees with the poem over runs the key was not fitted on."""
import sys, re, subprocess, numpy as np
x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", sys.argv[1], "-map", "0:a:0", "-ac", "1", "-ar", "44100", "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4")
L = 44106.129; n = int(len(x) // L); M = 40000; N = 1 << 16; reps, F, seq, top, sec = [], [], [], [], []
for k in range(n):
    s = int(round(k * L)) + 2000; p = x[s:s + M].astype(float); p = (p - p.mean()); p /= np.linalg.norm(p) + 1e-9
    if F:
        c = np.fft.irfft(np.array(F).conj() * np.fft.rfft(p, N)[None], N); c = np.maximum(c[:, :81].max(1), c[:, -80:].max(1)); o = np.argsort(-c); top.append(c[o[0]]); sec.append(c[o[1]] if len(o) > 1 else 0)
    if not F or c[o[0]] < .8: F.append(np.fft.rfft(p, N)); reps.append(k); seq.append(len(F) - 1)
    else: seq.append(int(o[0]))
seq = np.array(seq); print(n, "whole seconds,", len(F), "kinds; likeness to the own kind: median %.3f, lowest %.3f; to the next kind: highest %.3f" % (np.median(top), min(t for t in top if t >= .8), max(s for s, t in zip(sec, top) if t >= .8))); print("   seconds up to 5,494 at which a new kind appears:", [r for r in reps if r < 5495], "; kinds among them:", sum(r < 5495 for r in reps))
clean = lambda t: "".join(re.sub(r" +", " ", re.sub(r"[^A-Za-z ]", "", l)).strip() for l in t.split("\n"))
poem = clean(open("analysis/poem/poem.txt").read()); print("poem:", len(poem), "characters")
def fit(seq, t):
    best = (0, 0, {})
    for o in range(len(t)):
        w = [t[(o + i) % len(t)] for i in range(len(seq))]; pair = {}
        for a, b in zip(seq, w): pair[a, b] = pair.get((a, b), 0) + 1
        key, used, s = {}, set(), 0
        for (a, b), c in sorted(pair.items(), key=lambda v: -v[1]):
            if a not in key and b not in used: key[a] = b; used.add(b); s += c
        if s > best[0]: best = (s, o, key)
    return best[0] / len(seq), best[1], best[2]
seq = seq[:5495]; t2 = poem; f, o, key = fit(seq[1:101], t2); rng = np.random.default_rng(1); W = re.findall(r"[A-Za-z]+", open("analysis/poem/poem.txt").read().replace("[", "").replace("]", "")); sh = [fit(seq[1:101], " ".join(rng.permutation(W)) + " ")[0] for _ in range(200)]
print(f"key from seconds 1 to 100: fit {f:.2f} at character {o} of the poem; 200 poems with shuffled words: highest {max(sh):.2f}, middle {np.median(sh):.2f}")
text = "".join(key.get(int(a), "?") for a in seq); print("READING with that key only, first 1,500 seconds:\n" + "\n".join(text[i:i + 100] for i in range(0, 1500, 100)))
print("   ... seconds 4,900 to 5,494:\n" + "\n".join(text[i:i + 100] for i in range(4900, 5495, 100)))
low = set(w for w in W if len(w) > 3); q = lambda w: re.escape(w)
have = lambda w: any(all(c == "?" or c == d for c, d in zip(text[i:i + len(w)], w)) and text[i:i + len(w)].count("?") < len(w) / 2 for i in range(200, len(text) - len(w)))
print("read:", round(1 - text.count("?") / len(text), 3), "of the seconds; words of 4 letters or more of the poem found after second 200:", sum(have(w) for w in low), "of", len(low), "; spelled backwards:", sum(have(w[::-1]) for w in low))
