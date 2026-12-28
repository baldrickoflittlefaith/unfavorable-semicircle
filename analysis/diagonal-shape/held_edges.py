"""Check 7: our held videos through check 2d."""
from common import *; from corners import test
for v in ("held1", "helddots1", "helddots2"): n, o, s, *_ = test(rgb(video(v)[:44100]).reshape(-1, 3, 3), 1.5); print(f"OURS {v}: {n} wide threes, opposite {o}, same-way {s}")
