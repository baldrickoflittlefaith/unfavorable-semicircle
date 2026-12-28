"""Were the numbers in the titles drawn by .NET's Random, started anew from the millisecond clock for each clip?
Settled in advance: Random(seed).Next(0,1000000) takes one of about 1,000 values if the time is known to a second, so chance explains 1 title in 1,000;
a true rule explains nearly all.  The clock's zero is unknown (one number), found on the first half of the titles and tested on the second.
  python3 -I clock_titles.py PROJECT"""
import re, sys, datetime as dt, numpy as np
M = 2147483647
def out(seed, k=0):                       # k-th InternalSample of .NET's System.Random, written from the published algorithm
    mj = (161803398 - abs(seed)) % 2**64; mj = 161803398 - abs(seed); s = [0] * 56; s[55] = mj; mk = 1
    for i in range(1, 55):
        ii = 21 * i % 55; s[ii] = mk; mk = mj - mk; mk += M * (mk < 0); mj = s[ii]
    for _ in range(4):
        for i in range(1, 56):
            s[i] -= s[1 + (i + 30) % 55]; s[i] += M * (s[i] < 0)
    a, b = 0, 21
    for _ in range(k + 1):
        a = a % 55 + 1; b = b % 55 + 1; r = s[a] - s[b]; r -= r == M; r += M * (r < 0); s[a] = r
    return r
def linear(k):
    B = out(0, k); A = (out(1, k) - B) % M
    bad = sum((A * x + B - out(x, k)) % M not in (0, 1, M - 1) for x in (5, 99999, 123456789, 2000000000))
    return A, B, bad
def rows(P):
    t = open(P + "/sources/community-wiki/docs/April_10_twitter_series.md", encoding="utf-8").read().replace("04:3 0:44", "04:30:44")
    r = re.findall(r"\| Twitter\s+\| (\S+ \S+)\s+\| \S*?(\d+)\s+\| (\d+)", t)
    return sorted((dt.datetime.fromisoformat(w).replace(tzinfo=dt.timezone.utc).timestamp(), int(n), int(i)) for w, n, i in r)
def offsets(R, k, scale):                  # every start value that gives each title, minus the posting time in ms
    A, B, bad = linear(k); inv = pow(A, -1, M); o, w = [], []
    for j, (t, n, *_) in enumerate(R):
        r = np.arange(-(-n * M // scale), -(-(n + 1) * M // scale)); s = np.array([(int(x) - B) % M * inv % M for x in r]); o.append((s - int(t * 1000)) % M); w.append(np.full(len(s), j))
    return np.concatenate(o), np.concatenate(w), bad
def best(o, w, width):                     # the window of offsets that holds the most different titles
    i = np.argsort(o); o, w = o[i], w[i]; e = np.searchsorted(o, o + width); c = e - np.arange(len(o)); j = int(np.argmax(c)); return int(o[j]), len(set(w[j:e[j]].tolist()))
if __name__ == "__main__":
    R = rows(sys.argv[1]); R = [r for i, r in enumerate(R) if r[1] not in {x[1] for x in R[:i]}]; a, b = R[::2], R[1::2]; W = 4000
    print(len(R), "titles; random(1) gives", [out(1, k) for k in range(3)], "as published" if out(1) == 534011718 else "WRONG")
    rng = np.random.default_rng(0)
    for scale in (1000000, 999999):
        for k in range(4):
            o, w, bad = offsets(a, k, scale); z, n = best(o, w, W); o2, w2, _ = offsets(b, k, scale); hit = len(set(w2[(o2 - z) % M < W].tolist()))
            sh = [r[1] for r in b]; rng.shuffle(sh); o3, w3, _ = offsets([(r[0], x) for r, x in zip(b, sh)], k, scale)
            print(f"range {scale}, draw {k + 1} (not linear at {bad} of 4): offset {z}, {n} of {len(a)} titles used to find it; the other half: {hit} of {len(b)}; the same titles shuffled {len(set(w3[(o3 - z) % M < W].tolist()))}", flush=True)
