"""lib.py : reads a stretch of the left channel of a CLEAN video. Used by the other programs here."""
import subprocess, glob, os, numpy as np
P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); FS = 44100
def video(n, kind="webm"):
    return glob.glob(P+"/archive-org/unfavorablesemicircle_201912/youtube2/*CLEAN %d-*.webm" % n)[0] if kind == "webm" else P+"/viewer/mp4/series/clean-%d.mp4" % n
def left(f, a, b, side=0):
    """Seconds a to b of one side, in steps of 1/128 of full height."""
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-af", "atrim=%f:%f,pan=mono|c0=c%d" % (a, b, side), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(r, "<f4").astype("f8")*128
