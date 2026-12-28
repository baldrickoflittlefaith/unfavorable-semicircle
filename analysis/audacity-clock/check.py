"""Second route for back.py: goes FORWARD, by a jump formula, from every listed state and from the clock values themselves."""
import re
A, C, M, S0 = 214013, 2531011, 1 << 31, 1479098033
def jump(s, n):
    a, c, ra, rc = A, C, 1, 0
    while n:
        if n & 1: ra, rc = ra * a % M, (rc * a + c) % M
        a, c, n = a * a % M, (c * a + c) % M, n >> 1
    return (s * ra + rc) % M
rows = [tuple(map(int, m)) for m in re.findall(r'^ *(\d+)  (\d+)  20', open('back.txt').read(), re.M)]
rows += [(int(n), int(s)) for n, s in re.findall(r'^N=([1-3]) +(\d+)', open('back.txt').read(), re.M)]
print(len(rows), "states jump forward to", S0, ":", all(jump(s, n) == S0 for n, s in rows))
lo, hi = 1478649600, 1479340800
print("clock values of 9 to 16 November 2016 that give the state after exactly one draw:", sum((t * A + C) % M == S0 for t in range(lo, hi)))
