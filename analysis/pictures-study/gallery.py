"""Collect one cleaned array per picture into OUT/gallery.npz (own reconstructions first, community composites for videos we do not hold).
Usage: gallery.py COMPOSITES_DIR SERIES_DIR WIKI_DOCS TAB.npz OUT"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pic import *
from expand import expand
from unrate import fit, source_index
C, S, D, tab, out = sys.argv[1:6]; O = C + "/one-offs/"; g = {}
png = lambda n: np.asarray(Image.open(f"{D}/{n}").convert("RGB"), np.float32)
one = lambda n: load([O + n + ".rgb"])
g["LOCK"], g["RELOCK"] = expand(one("lock"), 30 / 38, 250, 250)[0], expand(one("relock"), 30 / 38, 250, 250)[0]
g["BRILL49999"] = expand(one("brill-49999-long"), 30 / 38, 1000, 50)[0]
g["BRINE"] = np.concatenate([expand(load([f"{C}/brine/{i}.rgb"]), .5407, 1000, 10)[0] for i in range(16)])
h = one("harvest").reshape(700, 750, 3); g["HARVEST-topleft"], g["HARVEST-topright"], g["HARVEST-bottom"] = h[2:320, :400], h[2:285, 405:], h[326:628]
q = one("golden").reshape(769, 769, 3); g["GOLDEN-tl"], g["GOLDEN-tr"], g["GOLDEN-bl"], g["GOLDEN-br"] = q[:376, :384], q[:360, 385:], q[385:675, :384], q[385:675, 385:]; g["GOLDEN-bottom"] = q[675:]
g["RAPID"], g["RAPID-499"] = wrap(one("rapid"), 500, 0, 500), wrap(one("rapid"), 499, 0, 500)
b = []
for i in range(32):
    p = load([f"{S}/brother-{i}.rgb"]); _, ph, _ = fit(p, 23); b.append(p[np.r_[True, np.diff(source_index(len(p), 23, ph)) > 0]])
g["BROTHER"] = np.concatenate(b)[:512 ** 2].reshape(512, 512, 3)
g["CLEAN"] = np.concatenate([expand(load([f"{S}/clean-{i}.rgb"]), 30 / 31, 512, 64)[0] for i in range(8)])
g["BROAD"] = load([f"{S}/broad-{i}.rgb" for i in range(10)]).reshape(1000, 1000, 3)
g["FEND-3"] = wrap(load([f"{S}/fend-{i}.rgb" for i in range(3)]), 297, 198 * 297 + 4, 99).reshape(99, 99, 3, 3).mean(2)
g["JALVINSACH"] = one("jalvinsach").reshape(500, 500, 3)[8:]
g["REDLOC"] = wrap(one("redloc"), 90, 0, 90); g["DIAGONAL"] = one("diagonal").reshape(210, 210, 3)
g["SLIM"] = np.concatenate([expand(load([f"{S}/slim-{i}.rgb"]), .96, 300, 75)[0] for i in range(4)])
for n, w in (("brother", 100), ("belt", 365), ("rate", 128)):
    c = np.fromfile(f"{C}/columns/{n}.col", np.uint8).reshape(50, -1)[2]; r = len(c) // w; g["SN-" + n] = np.repeat(c[:r * w].reshape(r, w, 1), 3, 2).astype(np.float32)
z = np.load(tab); print({k: z[k].shape for k in z})
for k, n in dict(DEPTH="DEPTH_composite.png", BRILL="BRILL_composite.full.png", NIL="NIL_composite_combined.png", NUMBERED2="Numbered_2016-07-12_composite.full.png", FULLBRILL="june_22_brill_composite.jpg",
                 UNNAMED="og_series_100.full.png", CFO="Cfo_composite.full.png", GEN="GEN_composite_288_width.full.png", NEO="Neosquare.full.png", PORT="PORT_composite_398_width.full.png", RUN="RUNcomposite_539s673.full.png",
                 NODE="Node_composite_width_839.full.png", AZO="AZO_0_composite_RGB_600x327_1x1.full.png", ROOT="ROOT-alpha.full.png", STRAND="Strand_599.full.png", SECOND="SECOND.composite.reduced.jpg", FMI="FMI_93s.full.png",
                 REVI="REVI.full.png", DDRDONE="Ddr_done.full.png", LEE="Lee_combined.png", EL="El_partial_composite.png", MUL="MUL_composite.png", COEF="COEF_unadjusted_composite.full.png", DIFF="DIFF_36.full.png",
                 QUOT="QUOT_composite_enlarged.full.png", LOYAL="Loyal_composite.full.png", BERING="Bering_original_picture.png", ANSWERS="answers.jpg", CAB="cab.n25.full.png", A574016="574016_composite.full.png").items():
    try: g[k] = png(n)
    except Exception as e: print("missing", k, e)
for k, v in g.items(): print(k, v.shape[:2], end="; ")
np.savez_compressed(out + "/gallery.npz", **{k: np.clip(v, 0, 255).astype(np.uint8) for k, v in g.items()})
