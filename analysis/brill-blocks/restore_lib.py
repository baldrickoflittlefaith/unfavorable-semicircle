from common import *
def block(x, k, d, n=34544):
    u = (P0 + k * B + ((np.arange(n) + .5) / n * B if d == 0 else B - (np.arange(n) + .5) / n * B)) * R - .5; i = np.floor(u).astype(int); f = u - i; i = np.clip(i, 0, len(x) - 2); return x[i] * (1 - f) + x[i + 1] * f
