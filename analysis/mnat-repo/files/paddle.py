"""paddle.py VIDEO... : does HULL's sound hold the variable name "LPaddle Speed" near byte 4,034, as mnat reads tentatively?
Set before the run. The name is stored as length, letters, 0. Each candidate (a text of 13 letters between zeros) is turned into the wave it would give, at two readings a byte, and the
error is measured in bytes over the letters. PASS for a word: its error is under that of every other word of the same length in a list of 25,000 English and programming words put in its place
(first word after L, and second word), in both copies. CONTROL: the known text "Kismet Math Library Reference", treated the same way: is "Library" first among all 7-letter words?
Rival: another name with letters of nearly the same heights. The rank among the words says how many there are."""
from common import *
import re
R, SR, T0 = 1829.725, 48000, .124
def heights(x, first, n, q):
    t = (T0 + (first + np.arange(0, n, .5) + q) / R) * SR; i = np.floor(t).astype(int); f = t - i
    return sum(x[i + k] * np.sinc(f - k) * np.cos(np.pi * (f - k) / 16) ** 2 for k in range(-7, 9)) * 128 + 128
def wave(b, w=.955):                                              # the wave of bytes b at every half byte
    n = len(b); K = np.sinc(w * (np.arange(0, n, .5)[:, None] - np.arange(n)[None])) * w; return b @ K.T
words = set()
for f in ("/usr/share/dict/words",): 
    if os.path.exists(f): words |= {w.strip() for w in open(f)}
for f in glob.glob(ROOT + "/wiki/pages/**/*.md", recursive=True) + glob.glob(ROOT + "/sources/**/*.md", recursive=True): words |= set(re.findall(r"[A-Za-z][a-z]+", open(f, errors="ignore").read()))
words = {w for w in words if w.isascii() and w.isalpha()}; words |= {"Paddle", "Speed", "Spece", "Library", "Paddles"}; print(len(words), "words")
LEVEL = [0., 1.]
def lay(text, seg):                                               # error over the letters. LEVEL is the size and middle of the sound, measured on 14 other known words of the engine (added after the first run, which had them at 0 and 1)
    b = np.concatenate([np.zeros(8), np.frombuffer(text.encode(), np.uint8), np.zeros(8)]); m = LEVEL[0] + LEVEL[1] * wave(b)
    return np.sqrt(((m - seg)[16:-16] ** 2).mean())
def rank(before, true, after, seg, note):
    c = {w[0].upper() + w[1:].lower() for w in words if len(w) == len(true)}; r = sorted((lay(before + w + after, seg), w) for w in c)
    p = [w for e, w in r].index(true); print(f"  {note}: {before}[{true}]{after}: error {r[p][0]:.1f}, place {p + 1} of {len(r)} words; first five {[(w, round(float(e), 1)) for e, w in r[:5]]}")
for v in sys.argv[1:]:
    x = sound(v, SR)[:, 0].astype(float); print(os.path.basename(v)[-12:])
    ks = b"Kismet Math Library Reference"; best = (99,)
    for q in np.arange(0, 1, .05):                                # phase and place of the control text
        h = heights(x, 4100, 15000, q); m = wave(np.concatenate([np.zeros(8), np.frombuffer(ks, np.uint8), np.zeros(8)]))[16:-16]
        for s in range(0, len(h) - len(m), 2):
            if abs(h[s] - m[0]) < 30 and abs(h[s + 30] - m[30]) < 40:
                e = np.sqrt(((h[s:s + len(m)] - m) ** 2).mean()); best = min(best, (e, float(q), 4100 + s // 2))
    e, q, at = best; print(f"  control text at byte {at}, phase {q:.2f}, error {e:.1f}")
    obs, mod = [], []                                             # the level, from K2Node joints, which are neither the control nor the name
    LEVEL[:] = [0., 1.]; kn = np.concatenate([[7, 0, 0, 0], np.frombuffer(b"K2Node", np.uint8), [0] * 5]).astype(float); h = heights(x, 4100, 15000, q); m = wave(kn)[2:-8]
    for s in np.argsort(-slide(m, h))[:14]: obs.append(h[s:s + len(m)]); mod.append(m)
    LEVEL[:] = np.polyfit(np.concatenate(mod), np.concatenate(obs), 1)[::-1]; print("  level", np.round(LEVEL, 3))
    rank("Kismet Math ", "Library", " Reference", heights(x, at - 8, len(ks) + 16, q), "control")
    rank("Kismet ", "Math", " Library Reference", heights(x, at - 8, len(ks) + 16, q), "control")
    t = "LPaddle Speed"; c = min((lay(t, heights(x, s - 8, 29, q + d)), s, d) for s in range(3000, 4200) for d in (-.05, 0, .05)); s, d = c[1:]; seg = heights(x, s - 8, 29, q + d)
    print(f"  LPaddle Speed: best at byte {s}, error {c[0]:.1f}; heights {np.round(seg[16:42:2]).astype(int).tolist()} bytes {list(t.encode())}")
    rng = np.random.default_rng(3); print(f"  best of 5,000 other orders of its letters {min(lay(''.join(rng.permutation(list(t))), seg) for _ in range(5000)):.1f}")
    rank("L", "Paddle", " Speed", seg, "name"); rank("LPaddle ", "Speed", "", seg, "name")
    one = sorted((lay(chr(k) + "Paddle Speed", seg), chr(k)) for k in range(65, 91)); print("  first letter, best five:", [(b, round(float(a), 1)) for a, b in one[:5]])
