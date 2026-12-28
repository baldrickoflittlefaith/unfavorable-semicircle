"""How alike is each LOCK frame with the one N frames later? The best N is the width of the picture. Prints a few N and the best."""
import numpy as np
a = np.fromfile("viewer/composites/one-offs/lock.rgb", np.uint8).reshape(-1, 3).mean(1)   # one brightness per frame
like = lambda n: np.corrcoef(a[:-n], a[n:])[0, 1]
for n in (50, 100, 150, 190, 197, 198, 205, 250): print(n, round(like(n), 2))
print("best from 60 to 399:", max(range(60, 400), key=like), "| middle score:", round(float(np.median([like(n) for n in range(60, 400)])), 2))
