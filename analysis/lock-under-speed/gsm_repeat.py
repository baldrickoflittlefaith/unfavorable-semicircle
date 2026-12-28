"""gsm_repeat.py : change 7 of CHECKS.txt. What does a valid GSM frame sound like that is repeated for ever? 3,000 random frames, 80 times each, decoded by ffmpeg."""
import subprocess, numpy as np
rng = np.random.default_rng(3); M, K = 3000, 80; fr = rng.integers(0, 256, (M, 33), dtype=np.uint8); fr[:, 0] = 0xD0 | (fr[:, 0] & 15)
x = np.frombuffer(subprocess.run(["nice", "ffmpeg", "-nostdin", "-v", "error", "-f", "gsm", "-i", "-", "-f", "s16le", "-"], input=np.repeat(fr, K, 0).tobytes(), capture_output=True, check=True).stdout, "<i2").astype(float); print("samples", len(x), "expected", M*K*160)
x = x[:M*K*160].reshape(M, -1); exact = same = snapped = quiet = other = 0; ex = []
for m in range(M):
    v = x[m]; v = v-v[40*160:].mean(); 
    if np.sqrt((v[40*160:]**2).mean()) < 50: quiet += 1; continue
    pos = 45*160; T = [pos]; ok = True; L = []; at160 = []
    for i in range(20):
        a = v[pos:pos+110]; c = []; 
        for g in range(110, 215): b = v[pos+g:pos+g+110]; c.append((a@b)/np.sqrt((a@a)*(b@b)+1e-9))
        c = np.array(c); at160.append(c[50]); 
        g = 110+int(c.argmax()); L.append((g, c.max())); pos += g
    g = np.array([l[0] for l in L]); q = np.array([l[1] for l in L]); a160 = np.array(at160)
    if (a160 > .995).all(): exact += 1
    elif (q >= .94).all() and len(set(g.tolist())) >= 2 and 160 not in g and abs(g.mean()/160-1) < .003: snapped += 1; ex.append((m, sorted(set(g.tolist())), round(float(q.min()), 3)))
    elif (q >= .94).all(): same += 1
    else: other += 1
print("quiet", quiet, "| exact repeats of 160", exact, "| snapped as beneath the voice", snapped, "| same pulse at other gaps", same, "| neither", other); print(ex[:20])
