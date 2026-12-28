"""figure.py OUT.png : the two proofs for VOX in SLIM's right side. Every curve called 'calculated' comes from the published VOX rules and the bytes named, with no fitted height; only the time is lined up."""
import sys; OUT = sys.argv.pop(1); import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from edge import raw; from cycle import run, C as PAT, VOX, IMA
plt.rcParams.update({"figure.facecolor": "#0c0c0c", "axes.facecolor": "#0c0c0c", "savefig.facecolor": "#0c0c0c", "text.color": "#e8e8e8", "axes.labelcolor": "#c8c8c8", "xtick.color": "#a8a8a8", "ytick.color": "#a8a8a8", "axes.edgecolor": "#444", "font.size": 12})
W, B, O = "#e8e8e8", "#3fa7ff", "#ff9d3c"; sr = 4410; x = raw("SLIM 0")
def joined(T, top, pat):
    h = run(T, top)[int(pat, 16), :4]; t = np.arange(0, 12, .02); m = h.mean(); c = 2*(h*np.exp(-1j*np.pi/2*np.arange(4))).mean(); return t, np.clip(m+(c*np.exp(1j*np.pi/2*t)).real, -128, 128)
fig, ax = plt.subplots(1, 2, figsize=(14, 5.2))
t, v = joined(VOX, 2047, "FF7F"); _, i = joined(IMA, 32767, "FF7F"); a = int((285-285 % 4+.94-2)/285*sr); s = x[a:a+int(12/285*sr)]
ax[0].plot(t, i/1.28, color=O, lw=2, ls="--", label="calculated, IMA (a similar code)"); ax[0].plot(t, v/1.28, color=B, lw=6, alpha=.75, label="calculated, VOX"); ax[0].plot(np.arange(len(s))*285/sr, s/1.283, color=W, lw=1.6, label="measured, SLIM 0"); ax[0].set(title="The steady tone: bytes FF 7F, the highest 16-bit number", xlabel="half bytes (285 a second)", ylabel="height, % of full height", ylim=(-108, 75)); ax[0].legend(frameon=False, loc="upper right", fontsize=10)
P = sr/71.25; L = int(20*P); acc = []
for nm, ph in (("SLIM 0", 84.6), ("SLIM 1", -11.2)):
    y = raw(nm); g = np.zeros(48); n = np.zeros(48)
    for k in range(0, len(y)-L, L):
        s = y[k:k+L]
        if s.max() > 118 or s.min() < -118: continue
        q = np.arange(L); r = s-np.polyval(np.polyfit(q, s, 2), q)
        if np.abs(r).max() > 2.5: continue
        j = (((np.arange(k, k+L)/sr*71.25-ph/360) % 1)*48).astype(int); np.add.at(g, j, r); np.add.at(n, j, 1)
    acc.append(g/n)
def rip(inc): d = np.array(inc)-np.mean(inc); l = np.cumsum(d); l = l-l.mean(); c = 2*(l*np.exp(-1j*np.pi/2*(np.arange(4)-2))).mean(); T = np.arange(0, 1, 1/48)*4; return (c*np.exp(1j*np.pi/2*T)).real/16
T = (np.arange(48)+.5)/12; ax[1].plot(T, rip([2, 2, -2, 2])/1.28, color=O, lw=2, ls="--", label="calculated, 00 80 (-32,768)"); ax[1].plot(T, rip([2, 6, -2, 2])/1.28, color=B, lw=5, alpha=.75, label="calculated, 01 80 (-32,767)"); ax[1].axhline(0, color="#888", lw=1.5, ls=":", label="calculated, 00 00 (silence)"); ax[1].plot(T, acc[0]/1.28, color=W, lw=1.8, label="measured, SLIM 0"); ax[1].plot(T, acc[1]/1.28, color="#b0b0b0", lw=1.8, ls="-.", label="measured, SLIM 1")
ax[1].set(title="The ripple on the rising stretches: the lowest numbers", xlabel="half bytes after the place of the tone's peak", ylabel="height, % of full height", ylim=(-.13, .24)); ax[1].legend(frameon=False, loc="upper center", fontsize=10, ncol=2)
for A in ax: [A.spines[q].set_visible(False) for q in ("top", "right")]
plt.tight_layout(); plt.savefig(OUT, dpi=110)
