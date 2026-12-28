"""make.py : writes transcripts/generated/, tests DEPTH's list on clips that are held nowhere, and works out the clock of 10 April 2016.
Run in the project folder: python3 -B analysis/generator-page/make.py > analysis/generator-page/make.txt"""
import csv, datetime as dt, json, re
M = 2147483647; w = lambda x: (x + 2**31) % 2**32 - 2**31
def inner(seed, n):                       # n numbers of .NET Framework's Random(seed), as whole numbers from 0 to 2^31-2
    a = [0] * 56; mj = w(161803398 - abs(seed)); a[55] = mj; mk = 1
    for i in range(1, 55):
        j = 21 * i % 55; a[j] = mk; mk = w(mj - mk); mk = w(mk + M) if mk < 0 else mk; mj = a[j]
    for _ in range(4):
        for i in range(1, 56): a[i] = w(a[i] - a[1 + (i + 30) % 55]); a[i] = w(a[i] + M) if a[i] < 0 else a[i]
    p, q, o = 0, 21, []
    for _ in range(n):
        p = p % 55 + 1; q = q % 55 + 1; r = w(a[p] - a[q]); r -= r == M; r = w(r + M) if r < 0 else r; a[p] = r; o.append(r)
    return o
A = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"; A37 = A[:26] + "?" + A[26:]
S = {"nil": (205360484, 36, 30663), "point": (74861000, 36, 5819), "lee": (260636531, 36, 16384), "el": (292334500, 37, 4891), "ria": (194592234, 37, 625)}
if __name__ == "__main__":
    print("Random(1):", inner(1, 3), "published 534011718 237820880 1002897798\n")
    for k, (seed, N, n) in S.items():
        al = A if N == 36 else A37; t = "".join(al[int(r * (1.0 / M) * N)] for r in inner(seed, n)); open(f"transcripts/generated/{k}.txt", "w").write(t + "\n")
        held = {i: c for i, c in enumerate(open(f"analysis/nil-seed/{k.upper()}.txt").read().strip()) if c != "-"}
        clips = {}
        if k == "point": clips = {int(r["position"]): r["ours"] for r in csv.DictReader(open("transcripts/twitter/point-positions.csv")) if r["position"]}
        else: clips = {int(r["number"]): r["transcript"] for r in csv.DictReader(open(f"transcripts/twitter/{k}.csv")) if len(r["transcript"]) == 1}
        print(f"{k}: start {seed}, {N} files, {n} characters written, {n - len(held)} of them not in the transcript; transcript agrees at {sum(t[i] == c for i, c in held.items())} of {len(held)}; saved clips {sum(t[i] == c for i, c in clips.items())} of {len(clips)}; differ (number, clip, generator): {[(i, c, t[i]) for i, c in clips.items() if t[i] != c]}; the extra file at {t.count('?')} numbers")
    # DEPTH
    D = {}
    for x in json.load(open("analysis/tweets/depth.json", encoding="utf-8")):
        m = re.search(r"(\d+)\s+http", x["text"])
        if m: D[int(m[1])] = x["extended_entities"]["media"][0]["video_info"].get("duration_millis")
    f = [int(r * (1.0 / M) * 101) for r in inner(27353390, 30001)]
    for name, lo, hi in (("DEPTH 0 to 6709, also in the joined video", 0, 6709), ("DEPTH after 6709, held nowhere", 6710, 30000)):
        g = [i for i in D if lo <= i <= hi]; a = {i for i in g if D[i] == 2000}; b = {i for i in g if f[i] == 11}
        print(f"\n{name}: {len(g)} saved tweets, {min(g)} to {max(g)}; clips of 2,000 ms {len(a)}; file 11 by the generator {len(b)}; both {len(a & b)}; moved by one place {len(a & {i + 1 for i in b})}")
    # clock
    U = dt.timezone.utc; ms = lambda *a: int(dt.datetime(2016, 4, 10, *a, tzinfo=U).timestamp() * 1000); print()
    for a, what in (((4, 18, 7), "first clip with a NIL character (place 0)"), ((17, 9, 52), "NIL 0")):
        c = (ms(*a) + 148804013) % M; print(f"10 April {a[0]:02d}:{a[1]:02d}:{a[2]:02d} UTC, {what}: count {c} ms = {c / 3.6e6:.2f} h, count was zero at {dt.datetime(2016, 4, 10, *a) - dt.timedelta(milliseconds=c):%d %B %H:%M:%S}; with 2^32 as modulus {((ms(*a) + 148804013) % 2**32) / 3.6e6:.2f} h")
    print(f"NIL's start 205360484 ms = {205360484 / 3.6e6:.2f} h; the count of that session reaches it on {dt.datetime(2016, 4, 10, 4, 18, 7) + dt.timedelta(milliseconds=205360484 - (ms(4, 18, 7) + 148804013) % M):%d %B %H:%M} UTC")
    print(f"CAB to MUL: starts {(306479546 - 223081250) / 3.6e6:.2f} h apart, first clips (26 March 17:23:04, 27 March 16:57:00) {(23 * 3600 + 33 * 60 + 56) / 3600:.2f} h apart")
    r = inner(205360484, 60); print("\nNIL, places 0, 21 and 55:", [(i, r[i], round(r[i] / M, 4), round(r[i] / M * 36, 2), A[int(r[i] / M * 36)]) for i in (0, 21, 55)])
