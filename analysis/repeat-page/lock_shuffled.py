"""LOCK with its frames in random order, through the steps of composite.py: the highest likeness at any row length from 30 on."""
import sys
import numpy as np
source = open(sys.argv[1]).read().split("\nfor wanted in")[0]
exec(source)
colours, rate = frame_colours(sys.argv[2])
for seed in range(3):
    mixed = np.random.default_rng(seed).permutation(colours)
    bright = mixed.mean(axis=1) - mixed.mean()
    like = [np.dot(bright[n:], bright[:-n]) / np.sqrt(np.dot(bright[n:], bright[n:]) * np.dot(bright[:-n], bright[:-n])) for n in range(30, len(bright) // 4)]
    print(f"order {seed}: highest likeness {max(like):.3f} at {30 + int(np.argmax(like))} frames")
