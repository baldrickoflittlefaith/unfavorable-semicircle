"""The known cases, the 24 unrelated phrases and the decoys.   python -B cases.py FOLDER > cases.txt      writes FOLDER/cases.json and one sound file for each case"""
from common import *; import scipy.signal as ss
from clear import ff, SR as R_; assert R_ == SR
W = Path(sys.argv[1])
MADE = """she left the window open|bring the other ladder|we were never alone|turn around and listen|they found a small green box|nobody wants to leave|come back before dinner|the garden is empty|look under the table
my brother told me so|everything is ready now|do not touch the water|he was walking home|the river runs very deep|open the second door|you should have called earlier|there is no more bread|take the money and go
a letter came for him|the old man was right|when does the train arrive|put it on the shelf|our house is far away|follow the yellow line|this will take a minute|her father lost his hat|the music stopped again
no one saw the fire|wait until the morning|they carried heavy stones|give me another reason|the children went to sleep|some of them were broken|winter came too early|I forgot his number|the doctor is waiting
close your eyes and count|we need a bigger boat|the answer was simple|birds sing in the forest""".replace("\n", "|").split("|")
BACK = """the captain sold his ship|please remember the milk|it rained all afternoon|a stranger at the gate|they painted the fence blue|nothing ever changes|the soup is too cold|she bought seven apples|move the chair over there|he never learned to swim
the bridge was closed today|find a better answer|my shoes are full of sand|the clock struck eleven|people began to shout|leave your coat outside|that story is not true|the farmer had two dogs|every morning at six|we lost the game again
a cat sat near the stove|write down the address|the mountain looks high|summer is almost over""".replace("\n", "|").split("|")
VOICES = ["en-us", "en-gb", "en-gb-scotland", "en-gb-x-rp", "en-us-nyc", "en-us+m1", "en-us+m3", "en-gb+m4", "en-gb+m7", "en-us+f2"]
assert len(MADE) == 40 and len(BACK) == 24
def speak(t, voice, pitch):  # the rate that brings it to 2.2 s, then gaps between words
    def go(s, g):
        w = subprocess.run(["espeak-ng", "-v", voice, "-s", str(s), "-g", str(g), "-p", str(pitch), "--stdout", t], capture_output=True).stdout; q = ff(["-i", "-", "-ar", str(SR)], 1, w)[0].astype("f8"); i = np.flatnonzero(np.abs(q) > .02 * np.abs(q).max()); return q[i[0]:i[-1]]
    c = min(((abs(len(go(s, 0)) / SR - 2.2), s) for s in range(80, 201, 10) if len(go(s, 0)) / SR <= 2.28)); s, g = c[1], 0
    if s == 80:
        while len(go(80, g)) / SR < 2.1 and g < 40 and len(go(80, g + 1)) / SR <= 2.28: g += 1
    return go(s, g), s, g
ws = words(); ph = ipa(ws); rank = {w: i for i, w in enumerate(ws)}; n = np.array([syll(p) for p in ph]); key = [" ".join(p) for p in ph]
def pool(w):
    i = rank[w]; c = np.flatnonzero(n == n[i]); c = [j for j in c if key[j] != key[i]]; c.sort(key=lambda j: (abs(j - i), j)); return [ws[j] for j in c[:60]]
def decoys(p, rng):
    w = p.lower().split(); o = set()
    if all(len(x) == 1 for x in w) and len(w) == 6:    # single letters
        L = [c for c in "abcdefghijklmnopqrstuvxyz"]
        while len(o) < 1000: o.add(" ".join(rng.permutation(L)[:6])) if True else 0; o.discard(p.lower())
    else:
        q = [pool(x) for x in w]
        while len(o) < 1000: o.add(" ".join(a[rng.integers(len(a))] for a in q))
    return sorted(o)
def human():
    out = []
    for tag, first in (("speech", "I"), ("reading", "ROSA")):
        l = [r for r in (Path(D) / "passages.txt").read_text().split("\n") if r.startswith(tag)][0].split()[2:]; w = []
        for a, b in zip(l[::2], l[1::2]): s, e = map(float, a.split("-")); w.append((s, e, {"MISTICA": "MYSTICA"}.get(b, b)))
        i = [k for k, x in enumerate(w) if x[2] == first][0]; x = np.load(W / f"human-{tag}.npy").astype("f8")
        while i < len(w):
            c = []
            for j in range(i, len(w)):
                e = w[j + 1][0] - .02 if j + 1 < len(w) else w[j][1]; d = e - w[i][0] + .04; t = [q[2].lower() for q in w[i:j + 1]]
                if 1.7 <= d <= 2.28 and all(q in rank for q in t) and 4 <= sum(n[rank[q]] for q in t) <= 10: c.append((abs(d - 2.18), j, e, " ".join(t)))
            if not c: i += 1; continue
            _, j, e, t = min(c); out.append((t, tag, x[int(max(0, w[i][0] - .04) * SR):int(e * SR)])); i = j + 1
    return out
if __name__ == "__main__":
    print(len(ws), "words in the list; the first:", " ".join(ws[:12]))
    C = []; rng = np.random.default_rng(20261226)
    for kind, L in (("made", MADE), ("back", BACK)):
        for i, t in enumerate(L):
            v = VOICES[i % 10]; q, s, g = speak(t, v, 15 + 10 * (i % 4)); C.append(dict(id=f"{kind}{i:02d}", kind=kind, text=t.lower(), voice=v, rate=s, gap=g, sec=round(len(q) / SR, 2))); np.save(W / (C[-1]["id"] + ".npy"), q.astype("f4"))
    for i, (t, tag, q) in enumerate(human()): C.append(dict(id=f"human{i:02d}", kind="human", text=t, voice=tag, rate=0, gap=0, sec=round(len(q) / SR, 2))); np.save(W / (C[-1]["id"] + ".npy"), q.astype("f4"))
    for c in C:
        c["syll"] = int(sum(n[rank[w]] for w in c["text"].split())); c["decoys"] = [] if c["kind"] == "back" else decoys(c["text"], rng); print(*[c[k] for k in ("id", "syll", "sec", "voice", "rate", "gap", "text")], sep="\t")
    json.dump(C, open(W / "cases.json", "w")); print("example of decoys:", C[0]["text"], "->", "; ".join(C[0]["decoys"][::200]))
