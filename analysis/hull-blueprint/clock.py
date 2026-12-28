"""clock.py HULL.npy : where the lone peaks stand against one clock of 1,829.725 values a second, second by second, and how loud. Is the sound one unbroken piece? Run: python3 clock.py HULL.npy"""
import sys, numpy as np
x = np.load(sys.argv[1])/128.+128; FS = 44100; R = 1829.725; S = FS/R; q = int(3*S); T = []; i = int(.09*FS)
while i < len(x)-q:
    if x[i] > 45 and x[i] < 235 and x[i] == x[i-12:i+13].max():
        w = x[i-q:i+q+1]
        if max(np.abs(w[:q-int(1.6*S)]).max(), np.abs(w[q+int(1.6*S)+1:]).max()) < 25:
            c = np.polyfit(np.arange(-6, 7), w[q-6:q+7], 2); d = -c[1]/2/c[0]
            if abs(d) < 5: T.append(((i+d)/FS, x[i], np.polyval(c, d)))
        i += q//2
    i += 1
T = np.array(T); k = (T[:, 0]-.8)*R-.25
edges = [.8, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 12.13, 12.5, 13, 13.5, 14, 14.5, 15, 15.5, 15.9, 16.2, 16.5, 17, 17.5, 18, 18.5, 19, 19.5, 20.33]
print("seconds | lone peaks | where they stand between two ticks (0 = on the tick), and how well they agree (1 = all alike)")
for a, b in zip(edges, edges[1:]):
    m = (T[:, 0] >= a) & (T[:, 0] < b)
    if m.sum() < 3: continue
    c = np.exp(2j*np.pi*k[m]).mean(); print("%5.2f to %5.2f | %3d | %+.3f | %.3f" % (a, b, m.sum(), np.angle(c)/2/np.pi, abs(c)))
