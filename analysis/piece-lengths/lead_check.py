"""lead_check.py SOUNDFILE START LENGTH : check by the lead, own code, sharing nothing with joins.py. LENGTH seconds of sound from START, 11,025 samples a second.
A strongly stretched sound repeats itself: what follows a join was heard a little less than one piece before. For each 20 ms the distance (700 to 1,480 samples) at which the sound repeats what came before is found; it stays the same within a piece and changes at a join. The moments of change are then tested for a steady beat, by the sum of their phases, from 8.5440 to 8.5500 a second.
Said beforehand: NEO gives 8.547009 (48,000 samples a second: 6,000 - 384 = 5,616 to a piece), FORM 8.546512 (44,100: 5,512 - 352 = 5,160); each within 0.0001, where the other is 0.0005 away. Control: the same with the moments shuffled in time gives no peak as high."""
import sys, subprocess, numpy as np, torch
sr = 11025; S = int(sys.argv[3]); x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", sys.argv[2], "-t", str(S), "-i", sys.argv[1], "-map", "0:a:0", "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").copy()
X = torch.tensor(x); w, hop = 220, 55; n = (len(x)-1480-w)//hop; lags = torch.arange(700, 1481); B = np.empty(n, int); Q = np.empty(n)
for a in range(0, n, 4000):
    b = min(n, a+4000); s = X[a*hop: (b-1)*hop+w+1480]; q = s[1480:].unfold(0, w, hop); past = s.unfold(0, w, 1); i = (torch.arange(b-a)*hop+1480)[:, None]-lags[None]
    q = q-q.mean(1, True); best = torch.full((b-a,), -9.); at = torch.zeros(b-a, dtype=torch.long)
    for c in range(0, len(lags), 50):
        p = past[i[:, c:c+50]]; p = p-p.mean(2, True); r = (p*q[:, None]).sum(2)/((p**2).sum(2)*(q**2).sum(1)[:, None]).clamp_min(1e-9).sqrt(); m, k = r.max(1); u = m > best; best[u] = m[u]; at[u] = lags[c+k[u]]
    B[a:b] = at.numpy(); Q[a:b] = best.numpy()
good = Q > .8; j = np.flatnonzero(good[1:] & good[:-1] & (abs(np.diff(B)) > 3)); t = (j*hop+1480+w/2)/sr; f = np.arange(8.5440, 8.5500, .00001)
P = lambda t: np.array([abs(np.exp(-2j*np.pi*g*t).mean()) for g in f]); z = P(t); k = z.argmax(); rng = np.random.default_rng(3); c = P(np.sort(rng.uniform(0, S, len(t)))).max()
at = lambda g: z[abs(f-g).argmin()]; print(f"{sys.argv[1].split('/')[-1]} from {sys.argv[2]} s: windows that repeat {good.mean():.2f}, changes {len(t)} | strongest beat {f[k]:.5f} a second, strength {z[k]:.3f} | at 8.54701 (48,000): {at(8.547009):.3f} | at 8.54651 (44,100): {at(8.546512):.3f} | times scattered at random: {c:.3f}")
