"""ROOT against LOCUS 12, place for place.   nice PYTHON -B analysis/turned-shapes/root_check.py > analysis/turned-shapes/root_check.txt"""
import sys; sys.path.insert(0, "analysis/turned-shapes"); from common import *; from search import judge
A, B = raw("series/locus-12"), raw("one-offs/root")
for l in range(-8, 9): m = 700000; f = judge(A[100:100 + m], B[100 + l:100 + l + m]); print(l, {k: (round(f[k], 3) if isinstance(f[k], float) else f[k]) for k in ("kind", "held", "free", "same", "angle", "scale", "sv", "miss")})
