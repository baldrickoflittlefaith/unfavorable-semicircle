"""loyal_edge.py : LOYAL is divided into quarters of 128 x 128, the top left one much more coloured. Does the border stand at the edge of column 128 only when the first frame, the repeat, is left out?
Per row 0 to 127: number of clearly coloured pixels in columns 0, 127, 128 and 255."""
import numpy as np
c = np.fromfile("viewer/composites/one-offs/loyal.rgb", np.uint8).reshape(-1, 3).astype(int); print(len(c), "frames")
col = (c.max(1)-c.min(1)) > 60
for s in (0, 1, 2):
    b = col[s:s+65535].copy(); b.resize(65536); b = b.reshape(256, 256)[:127]; print("frames left out at the start:", s, "| coloured of 127 rows, columns 0, 1, 126, 127, 128, 129, 254, 255:", b[:, [0, 1, 126, 127, 128, 129, 254, 255]].sum(0))
