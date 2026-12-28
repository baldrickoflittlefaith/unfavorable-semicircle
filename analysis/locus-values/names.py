"""names.py BASE: candidate names scored against the heights at fixed places of LOCUS 2 (utf16 = every second byte). Rivals have the same length."""
import sys, numpy as np; sys.path.insert(0, __file__.rsplit("/", 1)[0]); from tofile import LO, L
X = np.load(sys.argv[1]+".npy", mmap_mode="r"); N = len(X)//2
def score(p, t, w):
    j = p+np.arange(len(t))*w; lo = np.abs(X[2*j][:, None]-L[LO]).argmin(1); bo = LO[lo] > 127; return float(np.sqrt(np.mean((X[2*j+1]-L[(np.frombuffer(t.encode("latin1"), "u1").astype(int)-bo) & 255])**2)))
def scan(cs, w, a, b, own):
    print("\nplaces 0x%x to 0x%x, step %d" % (a, b, w))
    for c in cs: s = np.array([score(p, c, w) for p in range(a, b)]); i = int(s.argmin()); print("  %-46s root error %.2f at 0x%x; next place %.2f" % (c, s[i], a+i, np.sort(s)[1]))
G = ["Command and Conquer 3 Tiberium Wars", "Command and Conquer 3 Tiberian Dawn", "Command and Conquer 4 Tiberium Wars", "Medal of Honor Airborne: Game Setup", "Need for Speed Most Wanted Launcher", "Battlefield 2142 Northern Strike EA"]
F = ["Electronic Arts", "Microsoft Corp.", "Sierra On-Line.", "Activision Inc.", "Ubisoft Company", "Westwood Studio"]
scan(G, 2, 0x36c3a0, 0x36c410, "game"); scan(G, 2, 0x36c500, 0x36c570, "game"); scan(F, 2, 0x36c340, 0x36c388, "firm")
sig = open(sys.argv[1]+".bin", "rb").read(); scan(F, 1, 0x25e000, 0x25ec40, "firm"); scan(["Redwood City", "Santa Monica", "Los Angeles.", "Redmond City", "Salt Lake Ci"], 1, 0x25e000, 0x25ec40, "town")
