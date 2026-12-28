"""crimp_right.py : the levels of the pulses in CRIMP's right side. Run: PYTHON -B crimp_right.py"""
from lib import *
x = read("CRIMP-R")*128+128; b = (x > 50).astype(int)
for a, z in ((0, 15), (23, 34), (42, 47), (49, 56), (59, 67), (75, 85)):
    y = x[a*FS:z*FS]; q = y[np.abs(y-128) > 3]; mid = 45; e = np.flatnonzero(np.diff((y > mid).astype(int))); up = [i for i in e if y[i+1] > mid and i+882 < len(y) and y[i+400] > mid and i > 0 and y[i-200] < mid]; H = []; Lo = []; W = []; T = []
    for i in up:
        k = [j for j in e if j > i]; 
        if not k or not 700 < k[0]-i < 1000 or k[0]+1764 > len(y): continue
        H.append(np.mean(y[i+100:k[0]-100])); Lo.append(np.mean(y[k[0]+150:k[0]+1600])); W.append((k[0]-i)/FS*1e4); T.append(i)
    H, Lo = np.array(H), np.array(Lo); d = np.diff(T)/FS*1e4
    if len(H) < 3: print(a, z, "few pulses"); continue
    f = lambda v: np.sqrt((((2*v+.5) % 1-.5)**2).mean())/2
    print("%2d to %2d s: %3d pulses, high for %.1f, one every %.2f values of 1/10,000 s; low level %.2f (spread %.2f); high levels off whole or half bytes by %.3f (luck 0.144)" % (a, z, len(H), np.median(W), np.median(d), np.median(Lo), Lo.std(), f(H))); print("    high:", " ".join("%.1f" % v for v in H[:60]))
