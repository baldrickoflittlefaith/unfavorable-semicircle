"""Test 14 of CHECKS.txt: how much of ZUFCHO's phrase was cut off? nice PY -B analysis/mnat-round13/zufcho_clip.py ZUFCHO.mp4 > analysis/mnat-round13/zufcho_clip.txt   (from the project folder)"""
import sys, subprocess, numpy as np; from scipy.signal import butter, sosfiltfilt
SR = 44100; TH = (.99, .95, .9, .8, .7, .5)
def dec(f, a, t, c="c0"): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(a), "-t", str(t), "-i", f, "-map", "0:a:0", "-af", f"pan=mono|c0={c}", "-ar", "44100", "-f", "f32le", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout, "<f4").astype(float)
def store(x, how):
    c, fm = (["-c:a", "aac", "-b:a", "128k"], "adts") if how == "aac" else (["-c:a", "libvorbis", "-b:a", "128k"], "ogg"); b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "f32le", "-ar", "44100", "-ac", "1", "-i", "pipe:0", "-ac", "2", "-af", "pan=stereo|c0=c0|c1=c0"] + c + ["-f", fm, "pipe:1"], input=x.astype("<f4").tobytes(), capture_output=True).stdout; return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", "pipe:0", "-af", "pan=mono|c0=c0", "-f", "f32le", "pipe:1"], input=b, capture_output=True).stdout, "<f4").astype(float)
sh = lambda x: np.array([(np.abs(x) >= t).mean() for t in TH])
R = {"MP4": (sys.argv[1], "aac"), "WebM": ("one-offs/second-channel/ZUFCHO-VVUJIxHRHUU.webm", "vorbis")}
v = dec("one-offs/second-channel/CREM-XCDr5WjuMbw.webm", 2, 40, "0.5*c0+0.5*c1"); low = sosfiltfilt(butter(3, [40, 200], "band", fs=SR, output="sos"), v); mid = sosfiltfilt(butter(4, 600, fs=SR, output="sos"), v)
for lab, (f, how) in R.items():
    pr = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=codec_name,channels,bit_rate", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip(); x = dec(f, .44, 2.18); s = sh(x); print(lab, pr, "| shares of samples over", TH, ":", np.round(s, 3), "highest %.3f" % np.abs(x).max())
    for nm, base in (("voice below 200 Hz", low), ("voice below 600 Hz", mid)):
        res = []
        for q in range(10, 96, 5):
            g = np.quantile(np.abs(base), 1 - q / 100); y = np.clip(base / g, -1, 1); true = (np.abs(y) >= .9999).mean(); z = sh(store(y, how)); res.append((np.abs(z - s).sum(), q, true, z))
        res.sort(key=lambda r: r[0]); b = res[0]; print(f"   plants, {nm}: nearest has {100*b[2]:.0f}% cut off (sum of misses {b[0]:.2f}, shares {np.round(b[3], 2)}); next {[int(r[1]) for r in res[1:4]]}; 75% cut off gives {np.round([r[3] for r in res if r[1] == 75][0], 2)}")
