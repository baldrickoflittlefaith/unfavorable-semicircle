"""Draws how one video was made, from picture to post, with a real BRILL video (making.png). Run from the project folder:
nice python3 -B analysis/diagrams-words/making.py
Needs the unpacked clips (tools/unpack_clips.sh). Titles and times: analysis/videos.csv. Letters: transcripts/retranscribed.csv. The picture is the one posted in 2022."""
import csv, datetime, glob, sys; sys.path.insert(0, "analysis/diagrams-words")
from style import *
from PIL import Image
A = Image.open("sources/community-wiki/docs/june_22_brill_composite.jpg").convert("RGB"); G = np.asarray(A).astype(int); assert G.shape[:2] == (1000, 1000)
R = {int(r["number"]): r for r in csv.DictReader(open("analysis/videos.csv", encoding="utf-8")) if r["series"] == "brill"}; T = {r["youtube_id"]: r["transcript"] for r in csv.DictReader(open("transcripts/retranscribed.csv", encoding="utf-8"))}
N = 6; ok = lambda n: all(n + i in R and len(T[R[n + i]["youtube_id"]]) == 1 for i in range(N)) and all(15 <= int(R[n + i + 1]["time_utc_epoch"]) - int(R[n + i]["time_utc_epoch"]) <= 30 for i in range(N - 1))
V = np.fromfile("viewer/composites/clips/brill.rgb", np.uint8).reshape(-1, 3).astype(int); K = {n: V[i] for i, n in enumerate(sorted(R))}      # one colour for each video we have, in number order
def rate(n): v, g = np.array([K[n + i] for i in range(N)]), G[n // 1000, n % 1000:n % 1000 + N]; return np.minimum(np.abs(np.diff(v, axis=0)).sum(1), 330).sum() + np.minimum(np.ptp(v, axis=1), 120).sum() - 4 * np.abs(v - g).sum()     # a lively stretch where the 2022 copy, a JPEG, has kept its colours
n0 = max((n for n in range(29200) if n % 1000 < 990 and ok(n)), key=rate); ids = list(range(n0, n0 + N)); r0, c0 = divmod(n0, 1000)
path = lambda n: glob.glob(f"archive-org/first-channel-clips/brill/*{glob.escape(R[n]['youtube_id'])}.mp4")[0]; F = {n: frames(path(n), 1, 30)[0] for n in ids}
P = max(ids[1:-1], key=lambda n: np.ptp(np.median(F[n].reshape(-1, 3), 0))); when = lambda n: datetime.datetime.fromtimestamp(int(R[n]["time_utc_epoch"]), datetime.timezone.utc); say = lambda n: T[R[n]["youtube_id"]]
for n in ids: print(n, "picture", G[r0, n % 1000].tolist(), "video", np.median(F[n].reshape(-1, 3), 0).astype(int).tolist(), say(n), when(n))
f, a = canvas(14.4); s = 300
a.text(20, 34, "Start with a picture", va="center", fontsize=28); a.imshow(A, extent=(20, 20 + s, 66 + s, 66), aspect="auto"); px, py = 20 + (c0 + 3) / 1000 * s, 66 + (r0 + .5) / 1000 * s
a.add_patch(plt.Rectangle((px - 9, py - 9), 18, 18, fill=False, ec=ORANGE, lw=3))
for i, l in enumerate(("BRILL's picture, 1,000 × 1,000", "pixels, as posted in 2022.", "Orange: the part we follow")): a.text(350, 110 + 40 * i, l, va="center", fontsize=24, color=INK if i < 2 else ORANGE)
y = 430; a.text(20, y, "Take it apart, one pixel at a time", va="center", fontsize=28); u = 960 / N; J = ids.index(P)
for i, n in enumerate(ids): box(a, 20 + i * u, y + 32, u - 6, 84, tuple(G[r0, n % 1000] / 255)); a.text(20 + (i + .5) * u - 3, y + 140, f"{n:,}", ha="center", va="center", fontsize=23, color=ORANGE if n == P else DIM)
a.add_patch(plt.Rectangle((20 + J * u, y + 32), u - 6, 84, fill=False, ec=ORANGE, lw=5)); a.text(20, y + 180, f"Six pixels from row {r0 + 1}, with their places, counted from 0", va="center", fontsize=23, color=DIM)
y = 670; a.text(20, y, f"Make a video of pixel {P:,}", va="center", fontsize=28); a.imshow(F[P], extent=(20, 270, y + 282, y + 32), interpolation="nearest", aspect="auto")
a.text(300, y + 56, "Its color fills the screen for", va="center", fontsize=24); a.text(300, y + 92, "five seconds, with ten tiny dots", va="center", fontsize=24)
r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", path(P), "-ac", "1", "-ar", "8000", "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout; w = np.frombuffer(r, np.float32); w = w[:len(w) // 40 * 40].reshape(-1, 40); X = np.linspace(300, 980, len(w)); q = 70 / np.abs(w).max()
a.vlines(X, y + 184 - w.max(1) * q, y + 184 - w.min(1) * q, color=BLUE, lw=1.6); a.text(300, y + 262, f"Its sound: a voice says “{say(P)}”", va="center", fontsize=24)
y = 1020; a.text(20, y, "Name it by its place, post it, and do the next", va="center", fontsize=28)
for i, n in enumerate(ids[J - 1:J + 2] if 0 < J < N - 1 else ids[:3]):
    x = 20 + i * 325; hot = n == P; a.imshow(F[n], extent=(x, x + 160, y + 194, y + 34), interpolation="nearest", aspect="auto"); a.add_patch(plt.Rectangle((x, y + 34), 160, 160, fill=False, ec=ORANGE if hot else DIM, lw=5 if hot else 2))
    a.text(x + 172, y + 62, f"“{say(n)}”", va="center", fontsize=30); a.text(x, y + 228, f"BRILL {n}", va="center", fontsize=25, color=INK); a.text(x, y + 264, when(n).strftime("%H:%M:%S"), va="center", fontsize=24, color=DIM)
a.text(20, y + 312, f"{when(P).day} {when(P):%B %Y}, UTC time. Usually about 21 seconds apart", va="center", fontsize=23, color=DIM)
a.text(20, y + 366, "To undo it: one pixel for each video, in order, 1,000 to a row", va="center", fontsize=24); a.set_xlim(0, 1000); a.set_ylim(1425, 0); f.set_size_inches(10, 14.25)
save(f, "making.png")
