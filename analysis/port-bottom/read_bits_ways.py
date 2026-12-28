"""The six ways of making 0 and 1 (CHECKS.txt, 2 and A), shared by the programs here."""
import numpy as np
from scipy import ndimage as nd
def ways(p):
    med = np.stack([nd.median_filter(p[..., i], 5, mode="nearest") for i in range(3)], -1)
    row = np.stack([nd.median_filter(p[..., i], (1, 15), mode="nearest") for i in range(3)], -1)
    L = p.sum(-1)
    return [p.max(-1) >= 55, p.min(-1) > 200, L > np.median(L, 1)[:, None], np.abs(p - med).max(-1) > 40,
            np.abs(p - row).max(-1) > 40, (p.max(-1) - p.min(-1) <= 24) & (p.max(-1) >= 55)]
