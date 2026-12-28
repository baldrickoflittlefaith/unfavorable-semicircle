"""lib.py : reads the seven soundtracks that rest at the lowest value, and CLEAN as the control. Used by the other programs here."""
import subprocess, glob, os, json, numpy as np
P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); FS = 44100
A = P+"/archive-org/unfavorablesemicircle_201912/youtube2/"; O = P+"/one-offs/"
SRC = {"DIAGONAL": (O+"second-channel/*DIAGONAL-*.webm", 0), "LOYAL": (O+"ot-channel/LOYAL.webm", 0), "CRIMP": (O+"second-channel/*CRIMP-*.webm", 0), "CRIMP-R": (O+"second-channel/*CRIMP-*.webm", 1), "HULL": (O+"second-channel/*HULL-*.webm", 0), "HULL-R": (O+"second-channel/*HULL-*.webm", 1), "BROAD": (A+"*BROAD 0-*.webm", 0), "GOLDEN": (O+"second-channel/*GOLDEN-*.webm", 0), "FOLD": (O+"second-channel/*FOLD-*.webm", 0), "CLEAN": (A+"*CLEAN 1-*.webm", 0)}
def path(n): return glob.glob(SRC[n][0])[0]
def read(n, a=0, d=None):
    """Seconds a to a+d of one side at the file's own rate (44,100), as heights from -1 to 1."""
    c = ["ffmpeg", "-nostdin", "-v", "error", "-ss", "%f" % a]+(["-t", "%f" % d] if d else [])+["-i", path(n), "-map", "0:a:0", "-af", "pan=mono|c0=c%d" % SRC[n][1], "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(c, capture_output=True, check=True).stdout, "<f4").astype("f8")
