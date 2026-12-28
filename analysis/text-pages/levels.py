"""levels.py: how far each off-centre soundtrack lies from the middle.   nice python3 -B analysis/text-pages/levels.py > analysis/text-pages/levels.txt     (from the project folder; numpy and ffmpeg)
For each channel, over the tenths of a second that hold sound (highest value above 0.001): the average, the middle value (median), and the shares of samples below, at and above zero.
Read in pieces of 10 seconds, so that no long soundtrack is held in memory; a histogram of 4,001 steps from -2 to 2 gives the middle value and the level at which the wave rests most often."""
import glob, subprocess, numpy as np
V = "archive-org/unfavorablesemicircle_201912/youtube2/"; O = "one-offs/"
def one(p): h = sorted(glob.glob(p, recursive=True)); return h[0] if h else None
LONG = next((l.split('\t')[-1].strip() for l in open('analysis/sound-files/items.tsv', encoding='utf-8') if '49999' in l and float(l.split('\t')[3]) > 100), 'none')
L = [("FEND 2 (alphabet)", V + "*FEND 2-*"), ("FEND 12 (poem)", V + "*FEND 12-*"), ("FOND 0", V + "*FOND 0-*"), ("MAX TEND", O + "**/*MAX_TEND*"), ("CLEAN 0", V + "*CLEAN 0-*"), ("CLEAN 1", V + "*CLEAN 1-*"), ("CLEAN 2", V + "*CLEAN 2-*"), ("CULLET", O + "**/*CULLET*.mp4"), ("GOLDEN", O + "**/*GOLDEN*.*"), ("LOYAL", O + "**/*LOYAL*.webm"), ("BROAD 0", V + "*BROAD 0-*"), ("HULL", O + "**/*HULL*.webm"), ("CRIMP", O + "**/*CRIMP*.webm"), ("FOLD", O + "**/*FOLD*.webm"), ("DUAL 0", V + "*DUAL 0-*"), ("RECOVER", O + "**/*RECOVER*.webm"), ("BRILL 49999, long", LONG), ("DIAGONAL", O + "**/*DIAGONAL*.webm")]
KEEP = {}
for name, pat in L:
    f = one(pat)
    if not f: print("%-20s no file for %s" % (name, pat)); continue
    q = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=sample_rate,channels", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip().split(","); sr, ch = int(q[0]), int(q[1]); T = sr // 10
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", f, "-map", "0:a:0", "-f", "f32le", "-"], stdout=subprocess.PIPE); H = np.zeros((ch, 4001)); S = np.zeros(ch); N = np.zeros(ch); B = np.zeros(ch); Z = np.zeros(ch); mv = [[] for _ in range(ch)]
    while True:
        b = p.stdout.read(sr * 40 * ch)
        if not b: break
        a = np.frombuffer(b[:len(b) // (4 * ch) * 4 * ch], "<f4").reshape(-1, ch); a = a[:len(a) // T * T]
        for c in range(ch):
            y = a[:, c].reshape(-1, T); y = y[np.abs(y).max(1) > .001]
            if len(y): H[c] += np.histogram(y.clip(-2, 2), 4001, (-2.0005, 2.0005))[0]; S[c] += y.sum(dtype=float); N[c] += y.size; B[c] += (y < 0).sum(); Z[c] += (y == 0).sum(); mv[c].append(y.mean())
    KEEP.update({name + "|" + ("LR"[c] if ch > 1 else ""): H[c] for c in range(ch)}); p.wait(); print("%-20s %s" % (name, f.split("/")[-1]))
    for c in range(ch):
        if N[c]: print("      %s: sound for %8.1f s | average %+.3f, middle value %+.3f | most often within 0.01 of %+.3f (%.0f%%) | below zero %.1f%%, above %.1f%% | average of each 10 s from %+.3f to %+.3f" % ("LR"[c] if ch > 1 else "one channel", N[c] / sr, S[c] / N[c], -2 + .001 * np.searchsorted(H[c].cumsum(), N[c] / 2), -2 + .001 * np.convolve(H[c], np.ones(21), "same").argmax(), 100 * np.convolve(H[c], np.ones(21), "same").max() / N[c], 100 * B[c] / N[c], 100 * (1 - (B[c] + Z[c]) / N[c]), min(mv[c]), max(mv[c])), flush=True)
np.savez_compressed("analysis/text-pages/levels.npz", **{k: v.astype("f4") for k, v in KEEP.items()})      # for figures.py
