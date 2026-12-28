"""The figure of entry 1.   PY -B figures.py"""
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
J = np.concatenate([np.fromfile("../../viewer/composites/one-offs/form-%d.rgb" % i, np.uint8).reshape(-1, 3) for i in range(3)]); im = J[:205 * 1664].reshape(205, 1664, 3); a = im[:90, 1604:]; b = np.where((a.sum(2) < 40)[..., None], np.uint8([232, 232, 232]), np.uint8([28, 28, 28]))
f, x = plt.subplots(1, 2, figsize=(10, 7.4), facecolor="#0c0c0c")
for q, z, t in zip(x, (a, b), ("As posted", "The black dots alone, drawn light")):
    q.imshow(z, extent=(1604, 1664, 90, 0), interpolation="nearest"); q.set_title(t, color="#e8e8e8", fontsize=13); q.tick_params(colors="#c8c8c8"); q.set_xlabel("column of the picture", color="#c8c8c8"); q.set_ylabel("row of the picture", color="#c8c8c8"); q.set_facecolor("#0c0c0c"); [s.set_color("#555") for s in q.spines.values()]
plt.tight_layout(); plt.savefig("form-black-dots.png", dpi=90, facecolor="#0c0c0c")
