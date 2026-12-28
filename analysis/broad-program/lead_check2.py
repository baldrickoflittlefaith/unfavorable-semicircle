"""lead_check2.py VIDEO FOLDER : added AFTER lead_check.py missed its mark (25 of 30; all five misses in System.Windows.dll, whose rows resemble one another).
1. Rows of cover.tsv from System.Windows.dll and System.Runtime.Serialization.dll of 5 s or more, whole length up to 12 s; controls: 400 other places of the same file, 100 of the file reversed, same freedom of 6 ms.
2. The end: the last file of BROAD laid once, with one shift, on 53:17.955 to 53:18.34; then the 20 bytes of its digest alone (SHA-1 of the file, at the start of its signature) against the same 20 bytes in 20,000 random orders and against 5,000 random sets of bytes."""
import sys; exec(open("analysis/broad-program/lead_check.py").read().split("for i in np.sort(")[0])
for r in L:
    if r[3] not in ("System.WindowsDLL",) and "Serial" not in r[3]: continue
    t = float(r[0])+.2; n = int(min(float(r[1])-t-.2, 12)*sr); b = F.setdefault(r[3], np.fromfile(f"{sys.argv[2]}/{r[3]}", "u1").astype(float)-128); p = float(r[4])+(t-float(r[0]))*R; a = x[int(t*sr):int(t*sr)+n]; v = like(lay(b, p, n), a)
    e = len(b)-n*R/sr-2000; C = [abs(like(lay(c, q, n), a)) for c, k in ((b, 400), (b[::-1], 100)) for q in g.uniform(2000, e, k)]; print(f"{int(t//60)}:{t%60:05.2f} {n/sr:4.1f} s {r[3]:32s} byte {p:8.0f} | {v:.3f} | best of {len(C)} {max(C):.3f}")
raw = np.fromfile(f"{sys.argv[2]}/silverlightconfigurationuiDLL", "u1"); by = raw.tobytes(); b = raw.astype(float)-128
SR = 44100; y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", "3190", "-i", sys.argv[1], "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, "<f4").astype(float)
h = butter(4, [40, 1900], "band", fs=SR, output="sos"); y = sosfiltfilt(h, y); s = int((3197.955-3190+.03)*SR); a = y[s:s+int(.33*SR)]; best = (0,)
lin = np.arange(-400, len(a)+400)*R/SR
for q in np.arange(843000, 851000-1500, .25):
    c = np.interp(q+lin[400:-400:8], np.arange(len(b)), b); c = c-c.mean(); z = a[::8]-a[::8].mean(); v = float(c@z/np.linalg.norm(c)/np.linalg.norm(z)); best = max(best, (v, q))
v, q = best; print("end of BROAD, 0.33 s from 53:17.985: best place of 6,500 byte", q, "likeness %.3f" % v, "file has", len(b))
i = by.find(bytes.fromhex("2b0e03021a05000414"), 843864)-4+9; d = i+4;   # corrected: first run took messageDigest, which lies 1.4 s further on, after the sound has ended; this is the digest of the file itself, SHA-1, 04 14 before it
dg = b[d:d+20]; print("digest header", by[d-2:d].hex(), "at byte", d)      # 04 14 : OCTET STRING, 20
def at(D): c = b.copy(); c[d:d+20] = D; w = sosfiltfilt(h, np.interp((np.arange(-2000, 2200))*R/SR+d+10, np.arange(len(c)), c)); return w[1900:2100]
best = max(((float(np.corrcoef(y[k:k+200], at(dg))[0, 1]), k) for k in range(0, len(y)-200, 4)), key=lambda u: u[0]) if 0 else None
z = s/SR+(d+10-q)/R;   # corrected: the MP4 runs 3 ms apart from the WebM timed in end2.txt, more than the shift allowed; the place is now taken from the line above
print("expected at %.3f s" % (z+3190)); K = int(z*SR)-100; T = max(range(-60, 61), key=lambda u: np.corrcoef(y[K+u:K+u+200], at(dg))[0, 1]); A = y[K+T:K+T+200]; print("digest and its neighbours: %.3f at shift %.2f ms" % (np.corrcoef(A, at(dg))[0, 1], T/44.1))
M = np.array([at(np.eye(20)[j]*100)-at(np.zeros(20)) for j in range(20)])/100; B0 = at(np.zeros(20)); sc = lambda D: np.corrcoef(A, B0+D@M)[0, 1]; print("best of 20,000 orders %.3f, of 5,000 random sets %.3f" % (max(sc(g.permutation(dg)) for _ in range(20000)), max(sc(g.integers(-128, 128, 20)) for _ in range(5000))))
