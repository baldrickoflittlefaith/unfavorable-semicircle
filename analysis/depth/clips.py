"""Group pictures into clips of four. python3 -I clips.py IN.npz OUT.npz"""
import sys, numpy as np
z = np.load(sys.argv[1]); st = z["start"].tolist(); col = z["colour"]; n = int(z["frames"]); dots = z["dots"]
g = np.diff(st + [n])
# pictures shorter than 5 frames are the coder changing its mind: they belong to the next picture
keep = [i for i in range(len(st)) if g[i] >= 5]
s2 = [st[i] if i == 0 or g[i-1] >= 5 else st[i-1] for i in keep]
g2 = np.diff(s2 + [n]); c2 = col[keep]
clips = []; i = 0; odd = []
while i < len(keep):
    L = g2[i:i+4]
    if len(L) == 4 and all(13 <= v <= 16 for v in L[:3]) and (22 <= L[3] <= 26):
        clips.append((s2[i], i, 0)); i += 4
    elif len(L) == 4 and all(13 <= v <= 16 for v in L):
        if i + 4 < len(keep) and g2[i+4] <= 11:      # the coder cut the last picture in two, 15 + about 10: a normal clip
            clips.append((s2[i], i, 0)); i += 5
        else: clips.append((s2[i], i, 1)); i += 4
    else: odd.append((i, s2[i], L.tolist())); i += 1
print(sys.argv[1], "pictures", len(keep), "clips", len(clips), "short (4 x 15)", sum(c[2] for c in clips), "pictures left over", len(odd)); print(odd[:20])
c = np.array(clips); print("mean clip length, s:", np.diff(c[:, 0])[c[:-1, 2] == 0].mean() / 30)
new = {k: j for j, k in enumerate(keep)}
d = np.array([(new[r[0]], *r[1:]) for r in dots.tolist() if r[0] in new])
np.savez_compressed(sys.argv[2], start=c[:, 0], first=c[:, 1], silent=c[:, 2], colour=np.array([c2[k:k+4] for k in c[:, 1]]), pic_colour=c2, dots=d)
