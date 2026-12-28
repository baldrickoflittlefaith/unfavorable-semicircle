"""Step Microsoft's rand() state back from the one before value 0 of LOCUS's WAV file and list
the earlier states that read as times from 9 to 16 November 2016 (UTC). Marks: CHECKS.txt."""
from datetime import datetime, timezone
A, C, M = 214013, 2531011, 1 << 31          # bits 0-30 decide every later output
S0, NMAX = 1479098033, 200_000
AI = pow(A, -1, M)
lo = int(datetime(2016, 11, 9, tzinfo=timezone.utc).timestamp())
hi = int(datetime(2016, 11, 17, tzinfo=timezone.utc).timestamp())   # exclusive
utc = lambda s: datetime.fromtimestamp(s, timezone.utc).strftime('%Y-%m-%d %H:%M:%S')
# self-test: known first outputs after srand(1), and back undoes forward
s, out = 1, []
for _ in range(5):
    s = (s * A + C) % M; out.append(s >> 16 & 0x7fff)
assert out == [41, 18467, 6334, 26500, 19169]
for _ in range(5): s = (s - C) * AI % M
assert s == 1
print(f"N=0      {S0}  {utc(S0)}")
s, hits = S0, []
for n in range(1, NMAX + 1):
    s = (s - C) * AI % M
    if n <= 3: print(f"N={n}      {s}  {utc(s)}")
    if lo <= s < hi: hits.append((n, s))
print(f"hits for N = 1 to {NMAX}: {len(hits)}; expected by luck {NMAX * (hi - lo) / M:.1f}")
# same count for other windows of eight days, as a check of the luck level
def count(a):
    s, k = S0, 0
    for _ in range(NMAX):
        s = (s - C) * AI % M
        k += a <= s < a + hi - lo
    return k
print("same count, windows shifted by -40, -30, -20, -10, +10, +20, +30, +40 days:",
      [count(lo + d * 86400) for d in (-40, -30, -20, -10, 10, 20, 30, 40)])
for n, s in hits: print(f"{n:7d}  {s}  {utc(s)}")
