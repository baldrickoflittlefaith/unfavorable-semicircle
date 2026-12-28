import numpy as np
RGB = "viewer/composites/one-offs/cullet.rgb"
def load(read):
    """Video faces and text faces, N x 6 x 3, and which lines of the text are well read (within 4 of the video's own frame)"""
    v = np.fromfile(RGB, "u1").reshape(-1, 3).astype(int); n = len(v) // 6
    q = np.full_like(v, -99); L = open(read, "rb").read().decode().split("\r\n")
    for i, s in enumerate(L):
        p = s.split(",")
        if len(p) == 3 and all(p): q[i] = [int(k) for k in p]
    ok = np.abs(q - v).max(1) <= 4
    return v[:n * 6].reshape(n, 6, 3), q[:n * 6].reshape(n, 6, 3), ok[:n * 6].reshape(n, 6)
C4 = [0, 1, 2, 4]          # the places of corners 1 to 4
XY = [(0, 0), (0, 1), (1, 1), (1, 0)]          # corner k of a face sits at (column + dx, row + dy) of its block
def blocks(V, Q, ok):
    """Best 5 x 5 corners of each block of 16 faces: the commonest well-read text value of all uses of a corner, else the video's middle value. Returns values, votes, uses, and a mark for "from text"."""
    n = len(V) // 16; B = np.zeros((n, 5, 5, 3)); votes = np.zeros((n, 5, 5), int); uses = np.zeros((n, 5, 5), int); vid = np.zeros((n, 5, 5, 3))
    slot = {}                                    # (row, column) of a corner -> the frames that hold it, counted in the block
    for f in range(16):
        r, c = divmod(f, 4)
        for k, fr in ((0, (0, 5)), (1, (1,)), (2, (2, 3)), (3, (4,))): slot.setdefault((r + XY[k][1], c + XY[k][0]), []).extend(f * 6 + q for q in fr)
    v = V[:n * 16].reshape(n, 96, 3); q = Q[:n * 16].reshape(n, 96, 3); o = ok[:n * 16].reshape(n, 96)
    for (r, c), fr in slot.items():
        vid[:, r, c] = np.median(v[:, fr], 1); key = q[:, fr] @ [1 << 16, 1 << 8, 1]; g = o[:, fr]
        same = ((key[:, :, None] == key[:, None]) & g[:, :, None] & g[:, None]).sum(2); best = same.argmax(1); votes[:, r, c] = same[np.arange(n), best]; uses[:, r, c] = g.sum(1)
        B[:, r, c] = np.where(votes[:, r, c, None] > 0, q[np.arange(n), np.array(fr)[best]], vid[:, r, c])
    return B, votes, uses, vid
def rings(B, most=64):
    """Cuts the blocks into rings: top side of each = left side of the next, last to first. Least total misfit (median gap of the 5 corners, capped at 12, plus 0.8 for a ring that is not of 4, so that rings with one middle and corners too close to tell apart are read as fours). Returns the start of each ring."""
    n = len(B); g = lambda a, b: np.minimum(np.median(np.abs(B[a, 0] - B[b, :, 0]).max(-1), -1), 12.)
    nxt = g(np.arange(n - 1), np.arange(1, n)); cum = np.r_[0, np.cumsum(nxt)]; best = np.full(n + 1, 1e18); best[0] = 0; frm = np.zeros(n + 1, int)
    for e in range(3, n + 1):
        s = np.arange(max(0, e - most), e - 2); c = best[s] + cum[e - 1] - cum[s] + g(np.full(len(s), e - 1), s) + np.where(e - s == 4, 0, .8); k = c.argmin(); best[e], frm[e] = c[k], s[k]
    cut = [n]
    while cut[-1] > 0: cut.append(frm[cut[-1]])
    return np.array(cut[::-1])
