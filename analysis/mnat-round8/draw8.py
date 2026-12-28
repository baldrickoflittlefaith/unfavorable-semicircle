"""draw8.py WORKDIR : the rows of 61460 as grey values (from rows8.py), without any cleaning"""
import sys, os, numpy as np
from PIL import Image
S = np.load(sys.argv[1] + "/rows61460.npy"); Z = S.reshape(144, 384, 2); g = lambda a: np.clip((a - a.mean()) / a.std() * 50 + 128, 0, 255).astype("u1")
J = np.vstack([np.hstack([g(Z[..., 0]), np.full((144, 8), 255, "u1"), g(Z[..., 1])]), np.full((8, 776), 255, "u1"), np.pad(g(Z.reshape(144, 768)), ((0, 0), (0, 8)), constant_values=255)])
Image.fromarray(J).resize((776 * 2, J.shape[0] * 2), 0).save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rows-61460.png"))
