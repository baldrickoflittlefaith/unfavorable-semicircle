import sys, os, glob, pickle, subprocess, numpy as np
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..") + "/"; sys.path.insert(0, R + "analysis/season15/jpeg-recovery")
def alaw():
    t = []
    for b in range(256): i = b ^ 0x55; m = (i & 15) << 4; e = (i & 0x70) >> 4; v = m + 8 if e == 0 else (m + 0x108) << (e - 1); t.append(v if i & 0x80 else -v)
    return np.array(t) / 32768
U8 = (np.arange(256) - 128) / 128.
def noises(): return pickle.load(open(R + "analysis/season15/inputs/noise.pkl", "rb"))
def get(d, h): return [v for k, v in d.items() if k.startswith(h)][0]["a"].astype(float)
def seg(tc, cid, ss, se, al): return [255, 0xC4, 0, 20, tc, 1] + [0] * 15 + [0] + [255, 0xDA, 0, 8, 1, cid, tc & 15, ss, se, al]
LAB = []
for a in ((0x10, 1, 1, 5, 2), (0x11, 3, 1, 63, 1), (0x11, 2, 1, 63, 1), (0x10, 1, 6, 63, 2), (0x10, 1, 1, 63, 0x21)): LAB += seg(*a) + [127, 127]
LAB += [255, 0xDA, 0, 12, 3, 1, 0, 2, 0, 3, 0, 0, 0, 0x10]
def ffdec(f, ch=2):
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout; return np.frombuffer(b, np.float32).reshape(-1, ch).astype(float)
def code(x, tmp, rate="126k"):
    """stereo -1..1 through AAC and back"""
    p = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", "44100", "-ac", "2", "-i", "-", "-c:a", "aac", "-b:a", rate, tmp], input=x.astype(np.float32).tobytes()); p.check_returncode(); return ffdec(tmp)
