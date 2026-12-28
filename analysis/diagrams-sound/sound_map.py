"""Draws which videos share a sound (sound-map.png). Run from the project folder: nice python3 -B analysis/diagrams-sound/sound_map.py
Drawn by hand from results, not measured here. Voice: analysis/voice-page/words.txt. Handshake: analysis/handshake-page/spans.txt. The recording under BRINE's hiss: analysis/depth-elsewhere/ and analysis/depth/in_574016.txt.
Numbered videos of July 2016: analysis/numbered-brine/streams.txt. Homesick: the LOCK family page. Text file: analysis/poem/. ROOT: analysis/root-locus-sound/. SQEN: analysis/signals/sqen_pair.py. BELT: analysis/sn-samples/."""
import sys; sys.path.insert(0, "analysis/diagrams-sound")
from look import *; from matplotlib.patches import FancyBboxPatch
plt.rcParams["font.family"] = ["Noto Sans", "DejaVu Sans"]; W, H = 10, 17.2; fig = plt.figure(figsize=(W, H)); ax = bare(fig.add_axes([0, 0, 1, 1])); ax.set_xlim(0, 1000); ax.set_ylim(100 * H, 0)
WHOLE, PIECE, CHANGED = (INK, "-", 5), (BLUE, "-", 5), (ORANGE, (0, (2.2, 1.1)), 5)
def join(a, b, k): ax.plot([a[0], b[0]], [a[1], b[1]], color=k[0], ls=k[1], lw=k[2], zorder=1)
def name(x, y, t, size=23): ax.text(x, y, t, ha="center", va="center", fontsize=size, zorder=3, linespacing=1.25, bbox=dict(boxstyle="round,pad=.28", fc="#1d1d21", ec="#55555a", lw=1.5)); return x, y
def hub(x, y, t): ax.text(x, y, t, ha="center", va="center", fontsize=23, color=BG, weight="bold", zorder=4, linespacing=1.2, bbox=dict(boxstyle="round,pad=.5", fc="#d8d8d5", ec="none")); return x, y
ax.text(20, 38, "Light boxes are sounds. Dark boxes are videos and series.", va="center")
for y, k, t in ((92, WHOLE, "has all of it"), (138, PIECE, "has a piece, or pieces"), (184, CHANGED, "has it at another speed, or treated")): join((24, y), (130, y), k); ax.text(155, y, t, va="center")
V, S, D, M, T = hub(200, 440, "The voice,\nA–Z and 0–9"), hub(760, 560, "The\nhandshake"), hub(690, 970, "Recording under\nBRINE's hiss"), hub(228, 845, "“Homesick”,\n1922"), hub(330, 1130, "Text file\nwith a poem")
for a, (x, y, t), k in ((V, (265, 276, "Numbered videos, BRILL, EL, RIA,\nLEE, NIL, POINT, April 10"), PIECE), (V, (475, 397, "LOCK"), PIECE), (S, (850, 330, "CAB, MUL,\nRUN, LONE,\nDDR DONE"), WHOLE), (S, (915, 730, "RAPID,\nFOLD,\nDUAL"), PIECE), (S, (640, 400, "MOTH"), CHANGED),
    (D, (690, 1100, "BRINE"), PIECE), (T, (100, 1130, "FOND"), WHOLE), (T, (330, 1255, "FEND"), PIECE)): join(a, name(x, y, t), k)
for x, y, t, a, k, b, l in ((460, 480, "ZUFCHO", V, PIECE, S, WHOLE), (460, 590, "HARVEST", V, PIECE, S, PIECE), (80, 660, "DELOCK", V, PIECE, M, CHANGED), (232, 660, "REDLOC", V, PIECE, M, CHANGED), (456, 770, "MAX TEND", V, PIECE, T, WHOLE), (610, 780, "DEPTH", S, PIECE, D, PIECE), (765, 780, "574016", S, PIECE, D, PIECE)): q = name(x, y, t); join(a, q, k); join(b, q, l)
join((80, 660), name(104, 985, "Season 20"), PIECE); b = (690, 1100); join(b, name(690, 1225, "Ten numbered videos\nof July 2016"), WHOLE)
ax.plot([20, 980], [1330, 1330], color=FAINT, lw=2); ax.text(20, 1372, "Pairs with no known link to the rest", va="center")
for y, l, k, r in ((1445, "LOCUS 7 and 12", WHOLE, "ROOT"), (1524, "HOLDOUT", WHOLE, "RESET STRANGE YD"), (1603, "SQEN", CHANGED, "RESQEN"), (1682, "⊕BROTHER", CHANGED, "⊕BELT")): join(name(210, y, l), name(700, y, r), k)
fig.savefig(O + "sound-map.png", dpi=100)
