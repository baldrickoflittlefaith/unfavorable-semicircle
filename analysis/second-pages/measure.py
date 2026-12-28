"""Facts about the single videos of the second channel, for their pages: file, picture and sound.
Run from the project folder: nice python3 -I analysis/second-pages/measure.py > analysis/second-pages/measure.txt
file    ffprobe on the saved file. "decoded" counts the frames ffmpeg gives when it repeats or drops none.
colour  viewer/composites/*.rgb, one average colour per saved frame. "changes": some channel moves by more than 6 of 255.
        "held": how many frames in a row stay the same, and how often.
sound   the whole soundtrack at its own rate, in pieces. Levels: loudest possible sound = 1. "sound ends": last sample above 0.001."""
import glob, json, subprocess, collections
import numpy as np
D = "one-offs/second-channel/"
V = ["ZUFCHO", "LONE", "WINGSET", "SQEN", "RESQEN", "JALVINSACH", "RECOVER", "RAPID", "FOLD", "UPRIGHT", "DIAGONAL",
     "GOLDEN", "HULL", "LANYARD", "BRING", "HOLDOUT", "RESET_STRANGE_YD"]
for v in V:
    fs = sorted(f for f in glob.glob(D + "*") if f.split("/")[-1].lstrip("♐").split(".")[0].split("-")[0] == v)
    print("\n==", v)
    for f in fs:
        j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", f], capture_output=True).stdout)
        for s in j["streams"]:
            if s["codec_type"] == "video":
                print("file ", f.split(".")[-1], s["codec_name"], f'{s["width"]}x{s["height"]}', s["r_frame_rate"], "fps, whole file", round(float(j["format"]["duration"]), 3), "s")
            else: print("     ", s["codec_name"], s["sample_rate"], "Hz", s["channels"], "channel(s)")
    slug = v.lower().replace("_", "-")
    x = np.fromfile(f"viewer/composites/one-offs/{slug}.rgb", np.uint8).reshape(-1, 3).astype(int)
    d = np.abs(np.diff(x, axis=0)).max(1) > 6
    runs = np.diff(np.r_[-1, np.flatnonzero(d), len(d)])
    print("colour", len(x), "frames;", int(d.sum()), "changes;", "exactly equal neighbours", int((np.diff(x, axis=0) == 0).all(1).sum()),
          "; mean", x.mean(0).round(1), "min", x.min(0), "max", x.max(0))
    print("       held:", collections.Counter(runs.tolist()).most_common(6))
    f = fs[-1]; a = next(s for s in j["streams"] if s["codec_type"] == "audio"); r, c = int(a["sample_rate"]), a["channels"]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f, "-map", "0:a:0", "-f", "f32le", "-"], stdout=subprocess.PIPE)
    n = 0; S = np.zeros(c); Q = np.zeros(c); P = np.zeros(c); xy = 0; last = 0; full = 0
    while b := p.stdout.read(4 * c * r * 20):
        y = np.frombuffer(b, np.float32).reshape(-1, c).astype(float)
        S += y.sum(0); Q += (y ** 2).sum(0); P = np.maximum(P, np.abs(y).max(0)); full += (np.abs(y) > .99).any(1).sum()
        if c == 2: xy += (y[:, 0] * y[:, 1]).sum()
        w = np.flatnonzero(np.abs(y).max(1) > .001)
        if len(w): last = n + w[-1]
        n += len(y)
    m = S / n; sd = (Q / n - m ** 2) ** .5
    print("sound", f.split(".")[-1], "length %.3f s; sound ends %.3f s; average" % (n / r, last / r), m.round(4), "swing", sd.round(4), "peak", P.round(3), "over 0.99: %.2f%%" % (100 * full / n),
          "" if c == 1 else "left-right likeness %.4f" % ((xy / n - m[0] * m[1]) / sd.prod()), flush=True)
