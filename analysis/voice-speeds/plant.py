"""Words of the usual voice laid by us into real soundtracks, damaged and looked for.  plant.py SEED CASES LEVELS OUT.jsonl [offset step]
The word is looked for at the steps of the search within 1% of its speed; the limit does not depend on the other steps."""
import random
from voice import *
torch.set_num_threads(1)
LIST = [l.split("\t") for l in (ROOT / "analysis/side-difference/list.tsv").read_text().splitlines()]
FEW = ("♐LOCUS ", "♐ROOT")      # soundtracks of few, steady pitches, with a limit of their own
LIST = [(l[0], float(l[1]), int(l[2]), l[4]) for l in LIST if float(l[1]) >= 20]


def save(z, r, tag):
    """Saved again: Opus at 64 kbit/s as YouTube does; every second case AAC at 128 kbit/s before it."""
    z = (z / max(1e-9, np.abs(z).max()) * .9).astype(np.float32); f = ROOT / "work/voice-speeds" / tag
    run = lambda i, o, inp=None: subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", *i, *o], input=inp, check=True)
    src = ["-f", "f32le", "-ar", "44100", "-ac", "1", "-i", "pipe:0"]; raw = z.tobytes()
    if r: run(src, ["-c:a", "aac", "-b:a", "128k", f"{f}.m4a"], raw); src, raw = ["-i", f"{f}.m4a"], None
    run(src, ["-c:a", "libopus", "-b:a", "64k", f"{f}.opus"], raw); return decode(f"{f}.opus", REAL)


def passage(r, seconds):
    while True:
        i, d, _, f = LIST[int(r.integers(len(LIST)))]; s = r.uniform(0, max(0, d - seconds)); b = decode(ROOT / f, 44100, 1, s, seconds).astype(float)
        if len(b) > 18 * 44100 and b.std() > 1e-3: return f, s, b


def both(M, x, a, speed, backward):
    """One window: characters of the asked direction that reach 0.15 (if two reach 0.2 and the mark can reach 0.15), and the best value of each of the 36 in either direction."""
    ev = M.even(M.windows(x, [a], speed)[0]); own, other = M.peaks(ev, backward), M.peaks(ev, not backward)[0][0].max(1).values; s = own[0][0].max(1).values; two = float(s.topk(2).values[1])
    f = lambda q: [round(e, 3) for e in q.sort(descending=True).values.tolist()]
    return (M.judge(x, a, speed, backward, .15, [q[0] for q in own], raw=True) if two >= .2 and two ** 2 / max(float(other.topk(2).values[1]), .05) >= .15 else []), f(s), f(other)


def main():
    seed, cases, levels, out = int(sys.argv[1]), int(sys.argv[2]), [float(x) for x in sys.argv[3].split(",")], sys.argv[4]
    first, step = (int(sys.argv[5]), int(sys.argv[6])) if len(sys.argv) > 5 else (0, 1); M = Matcher(); V = reading(44100)
    for j in range(first, cases, step):
        r = np.random.default_rng([seed, j]); v = float(np.exp(r.uniform(np.log(.25), np.log(2)))); f, s, b = passage(r, 46 / v)
        chars = [str(c) for c in r.choice(list(V), 4, replace=False)]; p = p0 = r.uniform(.2, max(.3, len(b) / 44100 - 3.6 / v)); m = np.zeros(len(b)); put = 0
        for c in chars:
            x = V[c]; y = np.interp(np.arange(0, len(x) - 1, v), np.arange(len(x)), x); i = int(p * 44100)
            if i + len(y) > len(b): break
            m[i:i + len(y)] += y; p += len(y) / 44100 + r.uniform(.05, .4) / v; put += 1
        act = m != 0
        for db in levels:
            z = b + m * (max(b[act].std(), 1e-4) / m[act].std() * 10 ** (db / 20)); over = j % 2
            if over: z = np.clip(z * 3 / np.abs(z).max(), -1, 1)
            x = torch.tensor(save(z, j // 2 % 2, f"p{seed}-{first}").copy()); got = []
            for k in [k for k, u in enumerate(SPEEDS) if abs(math.log(u / v)) < .01]:
                hop = round(REAL * HOP / (RATE * SPEEDS[k]))
                for a in range(0, max(1, len(x) - 4 * REAL), hop):
                    if a / REAL < p and (a / REAL + N / RATE / SPEEDS[k]) > p0: got.append([k, a, *both(M, x, a, SPEEDS[k], False)])
            open(out, "a").write(json.dumps(dict(case=j, speed=v, word="".join(chars), put=put, at=p0, file=f, start=s, level=db, overloaded=over, aac=j // 2 % 2, got=got)) + "\n")


if __name__ == "__main__": main()
