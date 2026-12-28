"""The made lists.  make(kind, seed) -> sound, number of words, right distance, note.  Kinds A to D as in CHECKS.txt; R words in no order, O one word said again.  Seeds under 1000 are for development and use other voices."""
from lib import *
ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split(); TENS = "x x twenty thirty forty fifty sixty seventy eighty ninety".split()
def number(n): return ("one hundred " if n >= 100 else "")+(number(n-100) if n > 100 else "") if n >= 100 else ONES[n] if n < 20 else TENS[n//10]+(" "+ONES[n % 10] if n % 10 else "")
ABC = [chr(65+i) for i in range(26)]; DEVV = ["en-us+m1", "en-gb+m5", "en-us+f2"]; VOICES = ["en-us+m3", "en-gb-x-rp+m7", "en-gb-scotland+m4", "en-us+f4", "en-gb+adam", "en-029+m2", "en-gb-x-gbclan+m6", "en-us-nyc+m8", "en-us+Andy", "en-gb+f3"]
DEVM = ["s03", "s11"]; MEN = "s10 s13 s15 s19 s22 s23 s24 s28 s34 s36 s38 s40".split()
PLAIN = "table river window garden paper silver mountain yellow doctor winter basket music orange letter market pencil finger summer candle bottle kitchen forest morning dinner button island ladder mirror needle rabbit spider ticket tunnel valley wagon blanket chicken dragon engine flower guitar hammer jacket kettle lemon monkey napkin ocean pepper rocket saddle temple turtle velvet walnut zebra anchor barrel camel desert eagle feather giant harbor ink jungle king lamp moon nest owl plate queen rope ship tree uncle violin water box year zoo apple bridge cloud door egg farm goat house ice jam knife leaf mouse nail oven pig ring sand tail umbrella vase wheel yard arm bell cup drum ear fish glass hat iron jar key lock milk nose oil pin rain salt tent urn vest wall".split()
def make(kind, seed, N=141, shape=None, **k):
    rng = np.random.default_rng([seed, "ABCDRO".index(kind)]); dev = seed < 1000; half = seed % 2; V = DEVV if dev else VOICES; voice = V[seed % len(V)] if dev else V[(seed//2) % len(V)]; M = DEVM if dev else MEN; man = M[(seed//2) % len(M)]; want = None
    if kind == "A": want = 10; tok = [vary(a, rng) for a in speak([number(i+1) for i in range(N)], voice, rng, 175)]; tok = [np.interp(np.linspace(0, len(a)-1, int(1.25*R)), np.arange(len(a)), a) if len(a) > 1.25*R else a for a in tok]; note = voice
    if kind == "B": want = 26; tok = [vary(a, rng) for a in speak([ABC[i % 26] for i in range(N)], voice, rng, 150)]; note = voice
    if kind == "C": c = reading(); s = ABC+([str(i) for i in range(10)] if half else []); want = len(s); tok = [vary(c[s[i % want]], rng) for i in range(N)]; note = "reading"
    if kind == "D" or (kind in "RO" and half): t = talk(man); note = man
    if kind == "D":
        want = 26 if half else 10; need = -(-N//want)
        while sum(len(v) >= need for v in t.values()) < want: need -= 1
        N = min(N, need*want); w = [q for q in t if len(t[q]) >= need]; w = list(rng.choice(sorted(w), want, replace=False)); u = {q: rng.permutation(len(t[q])) for q in w}; tok = [t[w[i % want]][u[w[i % want]][i//want]] for i in range(N)]
    if kind == "R" and half: w = rng.permutation(sorted(t))[:N]; tok = [t[q][rng.integers(len(t[q]))] for q in w]
    if kind == "R" and not half: tok = [vary(a, rng) for a in speak(list(rng.permutation(PLAIN)[:N]), voice, rng, 160)]; N = len(tok); note = voice
    if kind == "O" and half: q = max(t, key=lambda a: len(t[a])); u = rng.permutation(len(t[q])); tok = [t[q][u[i % len(u)]] for i in np.r_[u*0+np.arange(len(u)), rng.integers(0, len(u), N)][:N]]
    if kind == "O" and not half: tok = [vary(a, rng) for a in speak([str(rng.choice(PLAIN))]*N, voice, rng, 160)]; note = voice
    x, t0 = damage(tok, rng, shape or depth_shape(), **k); return x, N, want, note, rng, t0
