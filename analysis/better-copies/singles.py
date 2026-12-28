"""python3 singles.py > singles.tsv: 200 short clips of which one copy is held, drawn with seed 1: what ffprobe says."""
import json, random, subprocess
from pathlib import Path
P = Path(__file__).resolve().parents[2]
F = sorted(f for f in P.joinpath("archive-org").rglob("*.mp4") if "Twitter" in f.parts or "First Youtube" in f.parts or "original" in str(f)); print("# clips to draw from:", len(F)); print("file\tvideo\tsize\trate\tsound\tchannels\tHz\tkbit/s\tseconds")
for f in random.Random(1).sample(F, min(200, len(F))):
    j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", "file:" + str(f)], capture_output=True, text=True).stdout or "{}"); s = {q["codec_type"]: q for q in j.get("streams", [])}; v, a = s.get("video", {}), s.get("audio", {})
    print(f.relative_to(P), v.get("codec_name"), f"{v.get('width')}x{v.get('height')}", v.get("avg_frame_rate"), a.get("codec_name"), a.get("channels"), a.get("sample_rate"), round(int(a.get("bit_rate", 0)) / 1000), j.get("format", {}).get("duration"), sep="\t")
