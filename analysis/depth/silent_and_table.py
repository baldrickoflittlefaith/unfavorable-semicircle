"""Check C's cross-check (silent clips), a table of every clip, and check D (HARVEST). python3 -I silent_and_table.py SHORT.npz LONG.npz"""
import sys, json, re, numpy as np
from PIL import Image
t = np.asarray(Image.open('sources/web-finds/tomasf.se/20180926145529_DEPTH_composite.png').convert('RGBA')).astype(int)
w = np.asarray(Image.open('sources/community-wiki/docs/DEPTH_composite.png').convert('RGBA')).astype(int)
f = t.reshape(-1, 4, 4); have = f[..., 3].min(1) > 0; post = np.flatnonzero(have)
tw = {int(re.search(r'DEPTH (\d+)', x['text']).group(1)): x for x in json.load(open('analysis/tweets/depth.json'))}
S = {k for k, x in tw.items() if x['extended_entities']['media'][0]['video_info'].get('duration_millis') == 2000}
z, l = np.load(sys.argv[1]), np.load(sys.argv[2])
num = {"long": post[:len(l["start"])], "short": post[:len(z["start"])][::-1]}
print("composite on tomasf.se: last clip number", post[-1], "| clips in it", len(post), "| never posted, 0 to", post[-1], ":", int((~have[:post[-1]+1]).sum()))
wh = w.reshape(-1, 4, 4)[..., 3].min(1) > 0; wp = np.flatnonzero(wh); print("community wiki copy: last clip", wp[-1], "clips", len(wp), "same pixels where both have one:", (w.reshape(-1,4)[w.reshape(-1,4)[:,3]>0] == t.reshape(-1,4)[:len(w.reshape(-1,4))][w.reshape(-1,4)[:,3]>0]).all(1).mean())
d = np.flatnonzero(((w[:, :, :] != t[:163]).any(2)) & (w[..., 3] > 0)); print("pixels that differ:", len(d), d[:20], "| filled in one only:", int(((w[..., 3] > 0) != (t[:163, :, 3] > 0)).sum()))
rows = ["file\tstart_seconds\tdepth_number\tsilent\tcolour_1\tcolour_2\tcolour_3\tcolour_4"]
for name, q in (("long", l), ("short", z)):
    sil = {int(v) for v in num[name][q["silent"] == 1]}; hi = num[name].max(); want = {s for s in S if s <= hi and s in set(num[name].tolist())}
    print(name, "clips", len(num[name]), "DEPTH", num[name][0], "to", num[name][-1], "| silent by picture length", len(sil), "| 2,000 ms in the tweets", len(want), "| both", len(sil & want), "| only file", sorted(sil - want), "| only tweets", sorted(want - sil))
    if name == "long":
        best = max(len({int(v) for v in post[np.clip(np.flatnonzero(q["silent"] == 1) + k, 0, len(post)-1)]} & S) for k in range(-200, 201) if k); print("   best of 400 wrong slides:", best)
    a = f[num[name]][..., :3]; c = q["colour"].astype(int); e = np.abs(a - c).max(2)
    print("   pixels", e.size, "| off by more than 40:", int((e > 40).sum()), "| more than 10:", int((e > 10).sum()), "| median off among lit", np.median(e[a.max(2) > 40]))
    for s, k, si, cc in zip(q["start"], num[name], q["silent"], c): rows.append(f"{name}\t{s/30:.2f}\t{k}\t{si}\t" + "\t".join("%02x%02x%02x" % tuple(v) for v in np.clip(cc, 0, 255)))
open('analysis/depth/clips.tsv', 'w').write("\n".join(rows) + "\n")
last = num["long"][-1]; print("long file ends at row", last*4//700 + 1, "of 172, column", last*4 % 700 + 4)
# HARVEST
h = np.fromfile("viewer/composites/one-offs/harvest.rgb", np.uint8)[:750*700*3].reshape(700, 750, 3).astype(int)
lit = t[..., :3].max(2) > 40; ok = t[..., 3] > 0; H = h.max(2) > 40
print("HARVEST columns: how DEPTH's 700 come out of 750, by black/not black, over rows 1-172")
for nm, m in (("nearest, floor(x*750/700)", np.arange(700)*750//700), ("centre", ((np.arange(700)+.5)*750/700).astype(int)), ("ends", np.round(np.arange(700)*749/699).astype(int))):
    for dy in (-1, 0, 1):
        r = np.clip(np.arange(172)+dy, 0, 699); g = H[r][:, m]
        e = np.abs(h[r][:, m] - t[..., :3]).max(2)
        print("  %-28s rows %+d  same black/not black %.4f   within 40 %.4f   lit only %.4f" % (nm, dy, (g == lit)[ok].mean(), (e <= 40)[ok].mean(), (e <= 40)[ok & lit].mean()))
