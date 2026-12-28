"""blocks.py : change 7 of CHECKS.txt. LOCK's own right side, block by block: does any pulse come again at the snapped gaps heard beneath the voice?"""
from common import *
D = 24; r = SR/D; y = bp(dec(LOCK, 2)[:, 1], 15, 330)[::D]; n = int(OWN/D); N = int((len(y)-3000)/(OWN/D)); G = np.arange(11000, 12701, D)/D; from scipy.ndimage import map_coordinates
Y = np.array([y[int(round(k*OWN/D)):int(round(k*OWN/D))+n+300*0+1800] for k in range(N-4)]); t = np.arange(len(Y))*OWN/SR; own = (t < 25.6) | (t > 34.3); lag = np.arange(int(G[0]), int(G[-1])+1); Q = np.zeros((len(Y), len(lag)))
for w0 in (0,):
    a = Y[:, :n]; ea = np.sqrt((a**2).sum(1))
    for j, l in enumerate(lag):
        b = np.array([y[int(round(k*OWN/D))+l:int(round(k*OWN/D))+l+n] for k in range(len(Y))]); Q[:, j] = (a*b).sum(1)/(ea*np.sqrt((b**2).sum(1))+1e-12)
loud = ea > .1*np.median(ea); own &= loud; near = lambda g: np.abs(lag*D-g) <= 40; rep = Q[:, near(OWN)].max(1) > .98
print("blocks outside the break", int(own.sum()), "| followed by the same block at 11,815", int((own & rep).sum()), "| followed by another", int((own & ~rep).sum()))
for g in (11563, 12389, 11150, 11976, 11815.4): z = Q[:, near(g)].max(1); print(f"gap {g}: likeness 0.94 or more in {int((z[own] >= .94).sum())} blocks, of those followed by another block {int((z[own & ~rep] >= .94).sum())}; middle {np.median(z[own]):.2f}")
u = own & ~rep; print("two different neighbours, likeness at 11,815: middle", round(float(np.median(Q[u][:, near(OWN)].max(1))), 2), "| at the best gap: middle", round(float(np.median(Q[u].max(1))), 2)); b = lag[Q[u].argmax(1)]*D; k = Q[u].max(1) >= .94; print("best gaps of those with 0.94 or more:", sorted(b[k].tolist())[:60])
z = (t > 26.4) & (t < 32.8); print("in the break, pauses only: best gaps", [(round(float(a), 1), int(lag[q.argmax()]*D), round(float(q.max()), 2)) for a, q in zip(t[z], Q[z]) if any(p/SR < a and a+.5 < q_/SR for p, q_ in PAUSES)])
print("chance: throb with 2.5 to 3.5 pulses in 35,514 samples, of throbs from 2 to 8 Hz:", round(float(np.log(3.5/2.5)/np.log(4)), 3), "| within 11,810.7 to 11,820.8:", round(float(np.log(11820.8/11810.7)/np.log(4)), 5), "| length within 0.2% of a whole number (1 to 8) of blocks, lengths 0.25 to 2 s:", round(float(8*.004/np.log(8)), 4))
