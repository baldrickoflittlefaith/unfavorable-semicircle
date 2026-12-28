"""clips.py : every different soundtrack (audio_md5 of analysis/videos.csv) of the 77,417 first-channel clips, one after the other with a second of silence, as one float32 file per side; and the list of their places."""
from common import *; import csv
seen = {}; miss = 0; L = []; R = []; o = []; n = 0; diff = 0; RS = 16000
for v in csv.DictReader(open("analysis/videos.csv", encoding="utf-8")):
    m = v["audio_md5"]
    if m in seen: continue
    f = "archive-org/first-channel-clips/"+("brill/" if v["series"] == "brill" else "original/")+os.path.basename(v["path"])
    if not os.path.exists(f): continue
    try: x = dec(f, 2, r=RS).astype("f4")
    except Exception: continue
    seen[m] = f; d = np.abs(x[:, 0]-x[:, 1]).max() > 1e-4; diff += int(d); z = np.zeros(RS, "f4"); L += [x[:, 0], z]; o.append((n/RS, f)); 
    if d: R += [x[:, 1], z]
    n += len(x)+RS
allm = {v["audio_md5"] for v in csv.DictReader(open("analysis/videos.csv", encoding="utf-8"))}
a = np.concatenate(L+R); a.tofile(W+"clips.f32"); json.dump(o, open(W+"clips.json", "w")); print("different soundtracks", len(allm), "read", len(seen), "with two different sides", diff, "seconds", round(len(a)/RS))
