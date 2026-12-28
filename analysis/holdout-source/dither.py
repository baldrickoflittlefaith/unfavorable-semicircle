"""dither.py BYTES.npz LETTERS.npz KEY.npy : test 1 of CHECKS.txt. Do the quiet halves carry the noise that a sound program adds when it saves silence as 16-bit numbers?"""
import sys, numpy as np
B = np.load(sys.argv[1])["b"]; n = np.load(sys.argv[2])["n"]; key = np.load(sys.argv[3], allow_pickle=True).item(); g0 = np.random.default_rng(5); AL = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ "; K = range(1, 11)
SH = {"Audacity (Lipshitz)": [2.033, -2.165, 1.959, -1.590, .6149], "SoX f-weighted": [2.412, -3.370, 3.937, -4.174, 3.353, -2.205, 1.281, -.569, .0847], "SoX modified-e": [1.662, -1.263, .4827, -.2913, .1268, -.1124, .03252, -.01265, -.03524], "SoX improved-e": [2.847, -4.685, 6.214, -7.184, 6.639, -5.032, 3.263, -1.632, .4191],
 "SoX low Shibata": [2.08339, -3.04185, 3.20479, -2.75719, 1.49786, -.34276, -.71734, 1.07371, -1.02258, .5665, -.20969, -.06538, .10322, -.06744, -.00495], "SoX Shibata": [2.67732, -4.83089, 6.57011, -7.4572, 6.72633, -4.84817, 2.04121, .70064, -2.95376, 4.08004, -4.18452, 3.33118, -2.11799, .8793, -.03176, -.42383, .47882, -.35491, .17497, -.06091], "plain triangular": []}
def dither(x, c):
    e = [0.]*max(len(c), 1); o = np.zeros(len(x)); r = g0.random(len(x))+g0.random(len(x))-1
    for i in range(len(x)): xe = x[i]+sum(a*b for a, b in zip(c, e)); y = np.floor(xe+r[i]+.5); o[i] = y; e = [xe-y]+e[:-1]
    return o
flips = lambda s: np.array([np.mean(s[k:] != s[:-k]) for k in K])
if __name__ == "__main__":
    R = []; W = []; tops = []
    for g in sorted(key, key=lambda g: AL.index(key[g])):
        b = B[g][:4996].reshape(-1, 4); s = b > 128
        for a in range(4):
            u = s[:, a] if a < 3 else s[:-1, 3]; w = s[:, a+1] if a < 3 else s[1:, 0]
            if np.mean(u == w) > .985 and key[g] != "v": f = flips(u); tops.append(u.mean()); print("%r pair %d top %.3f changes %s" % (key[g], a, u.mean(), np.round(f, 3)), "" if n[g] >= 24 else "(few copies, not used)"); (R.append(f) if n[g] >= 24 else 0)
    m = np.mean(R, 0); print("\nHOLDOUT, %d halves: top %.3f  changes at 1..10 groups %s" % (len(R), np.mean(tops), np.round(m, 3))); Z = np.zeros(60000)
    for nm, c in SH.items():
        x = Z
        for t in (1, 2, 3):
            x = dither(x, c); f = flips(x < 0); print("%-20s saved %d time(s): top %.3f %s  largest miss at 2..10: %.3f; spread of the numbers %.2f" % (nm, t, np.mean(x < 0), np.round(f, 3), abs(f-m)[1:].max(), x.std()))
            if nm != "Audacity (Lipshitz)": break
    for nm, x in (("high-passed triangular", np.round(np.diff(g0.random(60001)))), ): f = flips(x < 0); print("%-20s top %.3f %s largest miss %.3f" % (nm, np.mean(x < 0), np.round(f, 3), abs(f-m)[1:].max()))
    r1 = np.cos(np.pi*m[0]); w = g0.normal(size=60000); x = w.copy()
    for i in range(1, len(x)): x[i] = r1*x[i-1]+w[i]
    f = flips(x < 0); print("%-20s %s largest miss %.3f" % ("alternating, 1 step", np.round(f, 3), abs(f-m)[1:].max()))
