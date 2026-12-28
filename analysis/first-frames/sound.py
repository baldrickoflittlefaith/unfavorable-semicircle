"""C of CHECKS.txt: how many samples (44,100 a second) stand before the first value above -80 dB, and before the first value that is not 0, in the first 20 seconds of each soundtrack; the soundtrack's own start time in the file.
Run from the project folder:  OMP_NUM_THREADS=1 nice PYTHON -B analysis/first-frames/sound.py SCRATCH WORK > analysis/first-frames/sound.tsv     (WORK/sound/*.npy: the first 20 seconds, scratch)"""
import sys, os, subprocess, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from files import files
S, W = sys.argv[1:3]; os.makedirs(W + "/sound", exist_ok=True); print("title", "copy", "codec", "rate", "start in file", "first not 0", "first above -80 dB", "loudest", sep="\t")
for t, ch, cp, p in files(S):
    j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=codec_name,sample_rate,start_time,channels", "-of", "json", p], capture_output=True, text=True).stdout)["streams"]
    if not j: print(t, ch + " " + cp, "none", *["-"] * 5, sep="\t"); continue
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-t", "20", "-i", p, "-vn", "-ar", "44100", "-ac", "2", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, 2); m = np.abs(x).max(1); np.save(f"{W}/sound/{t} {cp}.npy", x)
    first = lambda k: int(np.argmax(m > k)) if (m > k).any() else -1; print(t, ch + " " + cp, j[0]["codec_name"], j[0]["sample_rate"], j[0].get("start_time"), first(0), first(1e-4), round(float(m.max()), 4), sep="\t", flush=True)
