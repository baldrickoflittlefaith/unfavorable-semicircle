"""Do the dots in five Twitter series return at the same places in other clips (mnat: they do not)?
Settled in advance: up to 400 clips a series, evenly spaced by number. A dot is a pixel more than 40 levels from the frame's middle colour in any colour.
A shared layout predicts many pairs of clips with 4 or more dots in common; chance predicts what 40 random copies give (each clip keeps its number of dots, all places of the frame equally likely).
First result, by single pixels: LEE and MUL far above chance (64 and 731 pairs with 4 or more).  Reason, found by looking at the clips: the video files keep colour once for every 2 x 2 pixels, so one dot can mark four pixels, and one shared block then counts as four shared places.
Therefore a second count, added after seeing the first: by blocks of 2 x 2 pixels, with the same rule (3 or more, 4 or more, against 40 random copies).
  python3 -I twitter_dots.py FOLDER_WITH_THE_TWITTER_CLIPS"""
import sys, re, glob, subprocess, resource, numpy as np
resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
def frame(f):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", "0.5", "-i", f, "-frames:v", "1", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE).stdout
    return np.frombuffer(b, np.uint8)
files = glob.glob(sys.argv[1] + "/**/*.mp4", recursive=True); r = np.random.default_rng(0)
def pairs(m, need):
    c = m.astype(np.int32) @ m.T.astype(np.int32); np.fill_diagonal(c, 0); return int((c >= need).sum() // 2)
for s in "CAB EL LEE MUL RIA".split():
    a = sorted((int(m[1]), f) for f in files if (m := re.search(rf"♐{s} (\d+)", f))); a = [a[i] for i in np.unique(np.linspace(0, len(a) - 1, min(400, len(a))).astype(int))] if a else []
    v = [x for x in (frame(f) for _, f in a)]; size = max(set(map(len, v)), key=list(map(len, v)).count) if v else 0; v = np.array([x for x in v if len(x) == size]).reshape(len([x for x in v if len(x) == size]), -1, 3).astype(int)
    if not len(v): print(s, "no clips found"); continue
    p = np.abs(v - np.median(v, axis=1, keepdims=True)).max(2) > 40; w = int(p.shape[1] ** .5)
    for what, m in (("by pixels", p), ("by 2 x 2 blocks", p.reshape(-1, w // 2, 2, w // 2, 2).any((2, 4)).reshape(len(p), -1))):
        n = m.sum(1); e = np.array([[pairs(q, k) for k in (3, 4)] for q in (np.array([np.isin(np.arange(m.shape[1]), r.choice(m.shape[1], k, False)) for k in n]) for _ in range(40))])
        print(f"{s}, {what}: {len(m)} clips, {m.shape[1]} places; dots a clip: middle {np.median(n):.0f}, 10% {np.percentile(n, 10):.0f}, 90% {np.percentile(n, 90):.0f}; pairs sharing 3 or more: {pairs(m, 3)} (random mean {e[:, 0].mean():.1f}, highest {e[:, 0].max()}); 4 or more: {pairs(m, 4)} (random mean {e[:, 1].mean():.1f}, highest {e[:, 1].max()}); most used place: {m.sum(0).max()} clips")
