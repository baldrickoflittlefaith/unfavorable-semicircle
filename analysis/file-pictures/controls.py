"""controls.py WORK RULE.pkl k1|k2|k3|k4 ARGS : the controls of CHECKS.txt.
 k1 FILE ...           genuine programs in no training: code and tables, clean and as heard in BRINE
 k2 LOCK.f32           LOCK, two sides, 48,000 a second
 k3 FILE ...           planted icons at the rate and with the loss of each video, between the code of FILEs
 k4 FILE ...           the pictures that genuine programs store among their resources"""
import sys, os, pickle, numpy as np
from detect import *; from pictures import *; from losses import *
W, RULE, what = sys.argv[1:4]; G = sys.argv[4:]; rule, LIMS = pickle.load(open(RULE, "rb")); rng = np.random.default_rng(21); LIM = LIMS[1]          # LIMS: clean bytes, sound
def alike(v, b, a, n): return max(np.corrcoef(v[a:a+n], b[a+k:a+k+n])[0, 1] for k in (-1, 0, 1, 2))      # the values heard may begin one place late
def look(v, limit=None): at, X = scan(v); return places(at, judge(rule, X), X, LIM if limit is None else limit), at, X
def line(r, extra=""): return "score %.1f, from value %d, %d values, row %d values = %.1f pixels of %d, window %d; V %.2f H %.2f D %.2f C %.2f planes %.2f steady %d shorter %.2f %s" % (r[0], r[1], r[2], r[3], r[3]/r[4], r[4], r[5], *(r[6][k] for k in (0, 1, 2, 3, 5, 13, 14)), extra)
if what == "k1":
    n = 0; hits = 0; nn = 0; hh = 0
    for f in G:
        b = plain(f); a = int(rng.integers(0, max(1, len(b)-6000000))); b = b[a:a+6000000]; g, _, _ = look(b.astype("f4"), LIMS[0]); n += len(b); hits += len(g); print(os.path.basename(f), len(b), "values, clean: passed", len(g), flush=True); [print("   ", line(r)) for r in g]; pickle.dump((b, g), open(W+"/k1-%s.pkl" % os.path.basename(f), "wb"))
        c = b[:1500000]; x, fs = play(c, 5000.); x = x*.5; s = rng.normal(0, x.std()*.15, len(x)).astype("f4"); y = code(x+s, W)[:, 0]; v = hear(y, 5000.); g, _, _ = look(v); nn += len(v); hh += len(g); print("    as heard in BRINE (likeness %.3f): %d values, passed %d" % (alike(v, c, 1000, 199000), len(v), len(g)), flush=True); [print("   ", line(r)) for r in g]
    print("CLEAN: %d of %.1f million values; HEARD: %d of %.1f million; mark: at most 1 in 2 million" % (hits, n/1e6, hh, nn/1e6))
if what == "k2":
    x = np.fromfile(G[0], "<f4").reshape(-1, 2)[:, 0]; at0 = []; a = 1.218
    for s in (256, 192, 128, 96, 64, 48, 32, 24, 16): at0.append(s)
    for name, y in (("as held", x), ("coded again, Vorbis 96 kbit/s", code(x, W, "libvorbis", "96k", 48000)[:, 0])):
        v = hear(y, 1500., 48000, .5); g, at, X = look(v[:900000]); z = judge(rule, X); t = 58480//32; print(name, "| passed:", len(g), "in the first 10 minutes read at 1,500 a second"); [print("   %.1f s: " % (r[1]/1500), line(r)) for r in sorted(g, key=lambda r: r[1])]
        ok = 0
        for s in at0:
            a, l = t, 4*s*s; j = [z[i] for i, r in enumerate(at) if r[2] == 4*s and r[3] == 4 and min(r[0]+r[1], a+l)-max(r[0], a) > .5*min(l, r[1])]; ok += bool(j and max(j) > LIM); print("   icon of %d pixels, %.1f to %.1f s: best score at rows of %d values %s, limit %.1f: %s" % (s, a/1500, (a+l)/1500, 4*s, round(max(j), 1) if j else "none", LIM, "NAMED" if j and max(j) > LIM else "missed")); t += l+40+sum(((q+31)//32*4*q for q in at0[at0.index(s)+1:][:1]))      # played backwards: after a picture its header, then the mask of the next smaller one
        print("   named %d of 9" % ok); r = 48000/32.698; v = hear(y, r, 48000); g, _, _ = look(v[:880000]); print("   read at the rate of Doom 3's program, %.1f a second: passed %d" % (r, len(g))); [print("   %.1f s: " % (q[1]/r), line(q)) for q in sorted(g, key=lambda q: q[1])]
if what == "k3":
    C = [plain(f) for f in G]; VID = [("BRINE", 5000., "hiss", (.986,), 1., "libvorbis", "112k"), ("HULL", 1829.725, None, (1.,), 1., "libvorbis", "112k"), ("HULL, loud end", 1829.725, None, (1.,), 2.85, "libvorbis", "112k"), ("BROAD", 4419.19, "layer", (.85, .7, .5), 1.6, "libvorbis", "98k"),
        ("BROAD above 520 Hz", 4419.19, "layer", (.85, .7, .5), 1.6, "libvorbis", "98k"), ("BRILL 49999 at 5,000", 5000., "file", (.7, .5, .35), 1., "libvorbis", "112k"), ("BRILL 49999 at 2,400", 2400., "file", (.7, .5, .35), 1., "libvorbis", "112k"), ("BELT at 13,104", 13104.5, None, (1.,), 1., "aac", "96k"), ("BELT at 18,408", 18408., None, (1.,), 1., "aac", "96k")]
    J = [(s, 4) for s in (16, 24, 32, 48, 64, 128, 256)]+[(s, p) for p in (3, 2, 1) for s in (32, 64, 128)]; pool = {s: icons(s) for s in (16, 24, 32, 48, 64, 128, 256)}
    only = os.environ.get("ONLY", "")          # ONLY="name" or "name:likeness", several with a semicolon: these settings alone
    for name, R, kind, L, gain, codec, br in VID:
        for lk in L:
            if only and not any(o == name or o == "%s:%s" % (name, lk) for o in only.split(";")): continue
            res = []
            for s, p in J:
                hit = 0; other = 0; m = 0; real = []
                for k in rng.permutation(len(pool[s]))[:12]:
                    q, w = stored(pool[s][k], p); c = C[int(rng.integers(len(C)))]; a = int(rng.integers(0, len(c)-700000)); pad = 9000+len(q)//3+int(rng.integers(500)); b = np.r_[c[a:a+pad], q, c[a+pad:a+2*pad]]; x, fs = play(b, R)
                    if kind == "layer": h = np.fft.rfft(rng.normal(size=len(x))); h[int(480/(44100/2)*len(h)):] = 0; z = np.fft.irfft(h, len(x))
                    elif kind == "hiss": z = rng.normal(size=len(x))
                    elif kind == "file": r2 = 2400. if R == 5000. else 5000.; o = C[int(rng.integers(len(C)))]; e = int(rng.integers(0, len(o)-600000)); z = play(o[e:e+int(len(x)/44100*r2)+50], r2)[0]; z = np.r_[z, np.zeros(len(x))][:len(x)]
                    else: z = np.zeros(len(x))
                    e = 1.
                    if kind: x = x-x.mean(); z = (z-z.mean())/z.std(); e = x.std()*np.sqrt(1/lk**2-1)*(1. if kind != "hiss" else 3.)
                    y = np.clip((x+(e*z if kind else 0))*gain*.6, -.98, .98).astype("f4"); v = hear(code(y, W, codec, br)[:, 0], R); v = above(v, R) if "above" in name else v; real.append(alike(v, b, 1000, len(v)-2000))
                    g, _, _ = look(v); on = [r for r in g if min(r[1]+r[2], pad+len(q))-max(r[1], pad) > .3*min(len(q), r[2])]; hit += any(r[3] == w and r[4] == p for r in on); other += bool(on) and not any(r[3] == w and r[4] == p for r in on); m += 1
                res.append("%dx%d: %d/%d (+%d otherwise)" % (s, p, hit, m, other))
            print("%s, likeness set %.3f, heard %.2f in the middle | pixels x values: %s" % (name, lk, np.median(real), "; ".join(res)), flush=True)
if what == "k4":
    for f in G:
        b = open(f, "rb").read(); r = [x for x in resources(b) if "bits" in x[3] and int(x[3].split()[0]) >= 16]; v = np.frombuffer(b, "u1"); s = [q for q in sections(b) if q[0] == ".rsrc"][0]; v = v[s[4]:s[4]+s[3]].astype("f4"); g, at, X = look(v, LIMS[0]); z = judge(rule, X); tab = {}
        for k, a, l, form in r:
            wd, ht, bits = [int(t) for t in form.replace(" x ", " ").replace(",", "").replace("bits", "").split()]; w = (wd*bits+31)//32*4; p = max(1, bits//8); a = a-s[4]+40+(4 << bits if bits <= 8 else 0); n = w*ht; ok = any(q[3] == w and min(q[1]+q[2], a+n)-max(q[1], a) > .3*min(n, q[2]) for q in g); t = tab.setdefault((bits, "under 32" if min(wd, ht) < 32 else "32 to 63" if min(wd, ht) < 64 else "64 and more"), [0, 0]); t[0] += ok; t[1] += 1
        print(os.path.basename(f), "resources:", len(v), "bytes; passed", len(g), "| bits, size: named of listed:", dict(sorted(tab.items())))
