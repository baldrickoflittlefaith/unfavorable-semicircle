"""Is the repeated colour in CULLET part of the original list?   python triangles.py TEXT_READ_FROM_THE_SOUND
The text in the sound is one line for each frame. Which lines of a group of six are equal, by place?
Then the same for the video's own colours, and for LOCUS 0 (its held colours, typical difference in levels)."""
import re, sys, numpy as np
t = re.split(rb"\r\n", open(sys.argv[1], "rb").read()); q = np.array([[int(x) for x in l.split(b",")] if re.fullmatch(rb"\d{1,3},\d{1,3},\d{1,3}", l) else [-1] * 3 for l in t])
print("lines", len(q)); C = np.fromfile("viewer/composites/one-offs/cullet.rgb", np.uint8).reshape(-1, 3).astype(int); A = np.fromfile("viewer/composites/one-offs/../series/locus-0.rgb", np.uint8).reshape(-1, 3).astype(int)
def table(x, name, exact):
    print(name, "| difference between place a and place b of six:" if not exact else "| share of groups with place a and place b exactly equal:")
    for p in range(6):
        y = x[p:p + (len(x) - p) // 6 * 6].reshape(-1, 6, 3); y = y[(y.min((1, 2)) >= 0)]
        f = (lambda a, b: (y[:, a] == y[:, b]).all(1).mean()) if exact else (lambda a, b: np.abs(y[:, a] - y[:, b]).sum(1).mean())
        print("  start", p, " 3=4: %.3f   1=6: %.3f   1=2: %.3f  2=3: %.3f  4=5: %.3f  5=6: %.3f  1=4: %.3f  1=5: %.3f" % (f(2, 3), f(0, 5), f(0, 1), f(1, 2), f(3, 4), f(4, 5), f(0, 3), f(0, 4)))
table(q, "CULLET, text in the sound", True); table(C, "CULLET, video", False); table(A, "LOCUS 0, video", False)
