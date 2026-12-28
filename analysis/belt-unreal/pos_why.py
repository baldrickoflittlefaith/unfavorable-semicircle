"""pos_why.py HEADS WORK : in our own test sounds of 141 rows, where does the third byte of the position, and so the whole position, go wrong? Also table.py's plainest solution on them, with the best range of 256 for the sizes."""
s=open("reach.py").read(); i=s.index("for rows, semi in"); exec(s[:i])
rows, semi = 141, 21.25
for i, t in enumerate(tabs):
    v = w8(t[:rows*68])/506.9; rate = 44100*2**(-semi/12); f = f"{WK}/{i}_{rows}_{semi}"
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f+".m4a", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, 2)[:, 0].astype(float); T = 68/rate; m = rows-2
    r = read(x, 44100, .2+T/2, m, T, None, verbose=0); k = int(round((r["s0"]-.2)/T)); s = t.reshape(-1, 68)[k:k+m]; z = min(len(s), m); s = s[:z]
    tp = s[:, 51]+256*s[:, 52]+65536*s[:, 53]; ts = s[:, 47]+256*s[:, 48]; O = r["O"][:z]; P = r["P"][:z]; S = r["S"][:z-1]
    print("table", i, "true third byte %.1f read %.1f +- %.1f" % (s[:, 53].mean(), np.median(O[:, 4]), O[:, 4].std()), "| read - true, first %d last %d" % (P[0]-tp[0], P[-1]-tp[-1]), "| second byte read - true %.1f" % np.median(w8(O[:, 3]-s[:, 52])), "| sizes %d to %d," % (ts.min(), ts.max()), "right %.2f, right but for 256s %.2f, sum off by %d" % (np.mean(S == ts[:-1]), np.mean(abs(w8(S-ts[:-1])) <= 8), S.sum()-ts[:-1].sum()), flush=True)
    # table.py's way: all sizes in one range of 256, the range by the least cost
    src_ = open("table.py").read(); O = r["O"][:z]; n = z; c = lambda d, s: np.minimum((d/s)**2, 25.); g = {"O": O, "n": n, "c": c, "np": np, "w8": w8}; a_ = src_.index("def solve"); exec(src_[a_:src_.index("np.set_printoptions")], g)
    R = {lo: g["solve"](lo) for lo in (45, 109, 173, 237, 301)}; lo = min(R, key=lambda q: R[q][2]); S, P, b = R[lo]; ex = int(((S < lo) | (S > lo+255)).sum())
    print("   table.py's way: range %d to %d, exceptions %d; whole sizes within 8 of the true ones %.2f, exact %.2f; position off by %d at the first row, %d at the last" % (lo, lo+255, ex, np.mean(abs(S-ts[:-1]) <= 8), np.mean(S == ts[:-1]), P[0]-tp[0], P[-1]-tp[-1]), flush=True)
