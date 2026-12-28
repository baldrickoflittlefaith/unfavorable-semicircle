"""Draws STEM's rounds as they are in the video, and the shape once the turns are undone (stem-turns.png). Also saves the 49,032 cleaned points, blown up 6 times about their middle, for the 3D viewer (stem-one-round.rgb).
nice python3 -B analysis/stem-size/draw_turns.py FOLDER_WITH_points.npy    (made by solid.py)"""
import sys, numpy as np; sys.path[:0] = ["analysis/diagrams-sound", "analysis/stem-size"]
from look import *; from widths import *
G = np.load(sys.argv[1] + "/points.npy"); Q = unrepeat(load("stem")).astype(float); V = Q[:len(Q) // 5 * 5].reshape(-1, 5, 3)[:, 2:].mean(1); R = 49032
m = np.nanmedian(G, 0); print("points", len(G), "furthest from the middle, levels", np.nanpercentile(np.abs(G - m), [50, 99, 100]).round(1)); ((G - m) * 6 + 128).round().clip(0, 255).astype(np.uint8).tofile("analysis/stem-size/stem-one-round.rgb")
S = dict(A=(11230, 13260), B=(13440, 15540), C=(15600, 16880), D=(17060, 19110), E=(19200, 21380), F=(23600, 25680)); C = dict(A=BLUE, B=ORANGE, C="#2fbf8a", D="#a78bfa", E="#f06a8a", F="#e0b13c")
def show(ax, P, title):
    ax.scatter(*P.T, s=1, lw=0, c="#77777c")
    for k, (a, b) in S.items(): ax.scatter(*P[a:b].T, s=4, lw=0, c=C[k])
    ax.set_aspect("equal"); bare(ax); ax.set_title(title, fontsize=24, color=INK, loc="left")
f = plt.figure(figsize=(10, 14.4)); f.text(.03, .975, "The same points in three rounds of the video", fontsize=26, va="center"); f.text(.03, .948, "across: red   up: green", fontsize=21, color=DIM, va="center")
for i in range(3): P = V[7 + i * R:(i + 1) * R][:, :2]; ax = f.add_axes([.01 + i * .33, .69, .32, .215]); show(ax, P, f"Round {i + 1}"); c = np.median(P, 0); ax.set_xlim(c[0] - 32, c[0] + 32); ax.set_ylim(c[1] - 32, c[1] + 32)
f.text(.03, .655, "Turned back and averaged: one shape", fontsize=26, va="center"); g = G - np.nanmean(G, 0); g = g @ np.linalg.svd(g, full_matrices=False)[2].T; show(f.add_axes([.02, .01, .96, .62]), g[:, :2], "")
f.savefig("analysis/stem-size/stem-turns.png", dpi=100)
