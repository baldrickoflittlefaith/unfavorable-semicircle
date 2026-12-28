"""Ways of making a picture tile. A mask says how much of the copy moved by half (256, 256) is seen at each pixel."""
import numpy as np
from PIL import Image
N, H = 512, 256
roll = lambda I: np.roll(I, (H, H), (0, 1)); k = np.arange(N) + .5; near = np.minimum(k, N - k); V, U = near[:, None], near[None]
mix = lambda I, C, w: I * (1 - w[..., None]) + C * w[..., None]


def corner_mask(r, style="linear", fade=0., side="inside"):
    "1 at the corners, 0 beyond the border; fade = share of r over which it falls"
    d = V + U if style == "linear" else np.hypot(V, U); f = max(fade * r, 1e-6); start = r - f if side == "inside" else r - f / 2; return np.clip((start + f - d) / f, 0, 1)


corner = lambda I, *a, state=None: mix(I, roll(I if state is None else state), corner_mask(*a))
edge = lambda I, band: mix(I, roll(I), np.clip((band - np.minimum(V, U)) / band, 0, 1) if band else np.zeros((N, N)))
offset = roll


def mirror(I): q = I[:H, :H]; t = np.concatenate([q, q[:, ::-1]], 1); return np.concatenate([t, t[::-1]])


def mirror_strips(I, band=64):
    "each edge is mixed with the opposite edge, mirrored, half and half at the rim"
    w = np.clip((band - U) / band, 0, 1) / 2; J = mix(I, I[:, ::-1], np.broadcast_to(w, (N, N))); w = np.clip((band - V) / band, 0, 1) / 2; return mix(J, J[::-1], np.broadcast_to(w, (N, N)))


def turned(I):
    "a level picture turned by 45 degrees on its own canvas; the empty corners are filled from the middle"
    J = np.asarray(Image.fromarray(I.astype(np.uint8)).rotate(45, Image.NEAREST), float); return mix(J, roll(J), corner_mask(N * (1 - .5 ** .5)))
