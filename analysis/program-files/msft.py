"""msft.py BROAD.npy : who signed the program at the end of BROAD, how long is the block, and when does the first certificate run? Places of the fields: those of any Microsoft signature with a time stamp certificate first (d3dcompiler_47.dll was the pattern).
Reads only the public words, the length fields and the two dates; digest, serial number, machine label and keys are skipped."""
import sys, itertools, numpy as np
sys.argv = [sys.argv[0], sys.argv[1], "/dev/null"]; src = open(__file__.replace("msft.py", "signed.py")).read().split("v = [q for q in SIG")[0]; exec(src); g = np.random.default_rng(4); O = 424.125+8       # DER begins 8 bytes into the block
def fit(b, at, pad=3):
    """misfit of bytes b at DER place at, neighbours solved freely"""
    n = len(b); pos = np.arange(0, n-.9, .25); y = rd(O+at+pos); K = kern(pos[:, None]-np.arange(-12, n+12)[None]); fr = np.r_[np.ones(12, bool), np.zeros(n, bool), np.ones(12, bool)]; r = y-K[:, ~fr]@np.asarray(b, float); A = K[:, fr]; s = np.linalg.solve(A.T@A+.05*np.eye(24), A.T@(r-90*A.sum(1)))+90; return float(np.sqrt(np.mean((np.clip(K[:, ~fr]@np.asarray(b, float)+A@s, 0, 255)-y)**2)))
sh = -2                                    # serial number of 10 bytes would move all later places; found below
W = {"Redmond": 217, "Microsoft Corporation": 235, "Microsoft Time-Stamp PCA": 267}
for s0 in range(-14, 15):
    if fit(list(b"Microsoft Corporation"), 235+s0) < 10: sh = s0; print("place of the words against the pattern:", s0)
for w, at in W.items():
    e = [(fit(list(w.encode()), at+sh+d), d) for d in (-1, 0, 1)]; o = min(fit(g.permutation(list(w.encode())), at+sh) for _ in range(1000)); print(f"'{w}': misfit {min(e)[0]:.1f} (shift {min(e)[1]}), 1,000 orders of its letters {o:.1f}")
for w in ("Thawte Timestamping CA  ", "VeriSign Time Stamping CA", "GlobalSign Timestamping C", "Symantec Time Stamping Se", "DigiCert Assured ID CA-1 ", "UTN-USERFirst-Object    ", "StartCom Certification Au", "Entrust Timestamping CA -"): print(f"   rival '{w.strip()}': {min(fit(list(w[:24].encode()), 267+sh+d) for d in (-1, 0, 1)):.1f}")
# the length of the block is read by cert.py; a first form here had its fields one place wrong
# dates
D0 = 291+sh; Hd = [0x30, 0x1e, 0x17, 0x0d]
def date(a, b): return Hd+[ord(c) for c in a+"Z"]+[0x17, 0x0d]+[ord(c) for c in b+"Z"]+[0x30, 0x81]
def model(t): return fit(date(*t), D0)
# the rule seen in the pattern and in other public certificates of this kind: valid for 15 months (or 5 or 3 years), same day of the month, same time of day
n = 34; pos = np.arange(0, n-.9, .25); y = rd(O+D0+pos); K = kern(pos[:, None]-np.arange(-12, n+12)[None]); kn = K[:, 12:12+n]; A = np.c_[K[:, :12], K[:, 12+n:]]; H = np.eye(len(y))-A@np.linalg.solve(A.T@A+.05*np.eye(24), A.T)
def scan(times, days=range(1, 32)):
    r = []
    for mo in (15, 36, 60):
        B_ = []; T_ = []
        for y1 in range(5, 17):
            for m1 in range(1, 13):
                k = m1-1+mo; y2, m2 = y1+k//12, k % 12+1
                for d in days:
                    for t in times: a, b = f"{y1:02d}{m1:02d}{d:02d}{t}", f"{y2:02d}{m2:02d}{d:02d}{t}"; T_.append((a, b)); B_.append(date(a, b))
        M = np.array(B_, float)[:, :n]
        for i in range(0, len(M), 20000): e = np.sqrt((((y-M[i:i+20000]@kn.T)@H.T)**2).mean(1)); r += [(float(q), mo, *T_[i+j]) for j, q in enumerate(e)]
    return sorted(r)[:300]
r = scan([f"{h_:02d}{mi:02d}30" for h_ in range(24) for mi in range(0, 60, 6)], range(1, 32, 2)); hh = sorted({q[2][6:10] for q in r[:60]}); r = scan(sorted({f"{int(q[:2]):02d}{mi:02d}{s_:02d}" for q in hh for mi in range(max(0, int(q[2:])-5), min(60, int(q[2:])+6)) for s_ in range(0, 60, 5)})[:900])
print("dates by the rule, misfit | months | from | to  (year month day hour minute second)"); [print("   %.2f %d %s %s" % q) for q in r[:12]]
for yy in range(5, 17): print("   best with first year 20%02d: %.2f %d %s %s" % (yy, *next((q for q in r if q[2][:2] == "%02d" % yy), (99, 0, "-", "-"))))
print("the pattern's own dates: %.2f" % float(np.sqrt((((y-np.array(date("130327200825", "140627200825"), float)[:n]@kn.T)@H.T)**2).mean())))
