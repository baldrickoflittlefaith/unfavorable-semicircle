"""figure.py BYTES SHOTCUT_WEBKIT OUT.png"""
import sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
u = np.load(sys.argv[1]+"/12.npy").astype(float); f = np.fromfile(sys.argv[2], np.uint8); L = 6243861; bg, W, G, Q, C = "#0c0c0c", "#e8e8e8", "#9a9a9a", "#f0a23c", "#4a90d9"
plt.rcParams.update({"font.size": 23, "text.color": W, "axes.labelcolor": W, "xtick.color": W, "ytick.color": W, "axes.edgecolor": "#555", "figure.facecolor": bg, "axes.facecolor": bg}); fig = plt.figure(figsize=(14, 17.5), dpi=100)
ax = fig.add_axes([.11, .53, .85, .40]); cut = {0: [(0, 355.6, C), (355.6, 900, Q)], 4: [(0, 900, Q)], 9: [(0, 564.8, Q), (564.8, 900, "#24486c")], 10: [(0, 350, C), (350, 900, Q)], 12: [(0, 532.1, Q), (532.1, 900, C)], 15: [(0, 236.9, Q), (236.9, 900, C)]}
ns = [n for n in range(16)]
for i, n in enumerate(ns):
    for a, b, c in cut.get(n, [(0, 900, C)]): ax.barh(i, (b-a)/5-.4, left=a/5, height=.7, color=c)
ax.set_yticks(range(16), [str(n) for n in ns]); ax.invert_yaxis(); ax.set_xlim(0, 180); ax.set_xticks(range(0, 181, 30)); ax.set_xlabel("seconds of the video"); ax.set_ylabel("BRINE"); [ax.spines[k].set_visible(False) for k in ("top", "right", "left")]; ax.tick_params(length=0)
fig.text(.04, .97, "Two libraries in the sound of BRINE", fontsize=31); fig.text(.11, .942, "■", color=Q, fontsize=26); fig.text(.14, .942, "Qt5WebKit.dll of Shotcut"); fig.text(.52, .942, "■", color=C, fontsize=26); fig.text(.55, .942, "libcef.dll (dark: likely)")
fig.text(.04, .465, "The rows of BRINE 12: 24 of 79, first 144 of 432 bytes", fontsize=27); s = 9919+432*20
for k, (t, d) in enumerate((("from the sound", u[s:s+24*432]), ("in Shotcut's file", f[s+L:s+L+24*432].astype(float)))):
    a = fig.add_axes([.04, .255-.215*k, .92, .165]); a.imshow(d.reshape(24, 432)[:, :144], cmap="gray", vmin=0, vmax=255, aspect="auto", interpolation="nearest"); a.set_axis_off(); fig.text(.04, .428-.215*k, t, color=G)
fig.savefig(sys.argv[3], facecolor=bg)
