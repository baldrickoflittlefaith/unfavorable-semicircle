"""copies8.py : are the clips with the noise of 61460 and of 8338 the same sound bit for bit?"""
import subprocess, hashlib, glob, pickle, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..") + "/"; d = pickle.load(open(R + "analysis/season15/inputs/noise.pkl", "rb"))
for h, t in (("2f4171f0", "61460"), ("06c77a84", "8338")):
    v = [v for k, v in d.items() if k.startswith(h)][0]; S = {}; F = {}
    for _, n in v["ids"]:
        for f in glob.glob(R + "archive-org/first-channel-clips/original/♐%s-*.mp4" % n):
            b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout; m = hashlib.md5(b).hexdigest()[:8]
            S.setdefault((m, len(b) // 4), []).append(n)
    print("noise of", t, ":", len(v["ids"]), "clips listed;", {k: (len(q), t in q, q[:3]) for k, q in S.items()})
