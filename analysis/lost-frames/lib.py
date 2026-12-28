"""Shared by the scripts of this folder. Reads frames in pieces, and gives for each frame its middle colour and its ten strongest dots.
Usage: import lib. Python: a virtual environment with numpy and scipy."""
import glob, os, re, subprocess, sys, warnings
import numpy as np
from scipy.ndimage import maximum_filter
warnings.filterwarnings("ignore", "All-NaN")
WORK = os.environ.get("WORK", "/tmp/lost-frames") + "/"      # big work files, not part of the project; the folder has to exist
TW = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/"
Y2 = "archive-org/unfavorablesemicircle_201912/youtube2/"

def pieces(f, ss=None, n=None, size=50, vf=None, fmt="yuv444p", step=4000):
    """yields arrays (frames, 3, size, size) of Y, U, V as stored, colour points doubled"""
    c = ["ffmpeg", "-nostdin", "-v", "error", "-threads", "1"] + (["-ss", str(ss)] if ss else []) + ["-i", f, "-fps_mode", "passthrough"] + (["-frames:v", str(n)] if n else [])
    c += (["-vf", vf] if vf else []) + ["-sws_flags", "neighbor", "-f", "rawvideo", "-pix_fmt", fmt, "-"]
    p = subprocess.Popen(c, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    b = 3 * size * size
    while True:
        r = p.stdout.read(b * step)
        if len(r) < b: break
        yield np.frombuffer(r[:len(r) // b * b], np.uint8).reshape(-1, 3, size, size)
    p.wait()

def grey(v):
    """Y as stored, 16 to 235, stretched to 0 to 255"""
    return (v[:, 0].astype(np.float32) - 16) * (255 / 219)

def reduce(v, top=10, low=10):
    """middle Y U V; places (row * 50 + column) and levels of the strongest local extremes, 0 where there is none"""
    g = grey(v); d = g - np.median(g, axis=(1, 2), keepdims=True); a = np.abs(d)
    a = np.where((a >= low) & (a == maximum_filter(a, size=(1, 3, 3))), a, 0).reshape(len(v), -1)
    i = np.argpartition(-a, top, axis=1)[:, :top]; lev = np.take_along_axis(d.reshape(len(v), -1), i, 1) * (np.take_along_axis(a, i, 1) > 0)
    return np.median(v.reshape(len(v), 3, -1), axis=2).astype(np.uint8), i.astype(np.uint16), np.round(lev).astype(np.int16)

def pattern(v):
    g = grey(v); d = g - np.median(g, axis=(1, 2), keepdims=True); d = np.clip(d, -60, 60).reshape(len(v), -1); d = d - d.mean(1, keepdims=True)
    return (d / (np.linalg.norm(d, axis=1, keepdims=True) + 1e-6)).astype(np.float32)

def brill():
    """number -> file of the saved BRILL videos of the first channel"""
    D = "archive-org/first-channel-clips/brill/"
    return {int(f[:-16].replace("♐", "").replace("BRILL", "").strip()): D + f for f in os.listdir(D) if f.endswith(".mp4") and "37067" not in f}     # 37067 is somebody's recording of another size

def rgb(c):
    """middle Y U V (uint8) to red, green, blue, BT.601"""
    y, u, v = [c[..., i].astype(np.float32) for i in range(3)]; y = (y - 16) * 255 / 219; u = (u - 128) * 255 / 224; v = (v - 128) * 255 / 224
    return np.clip(np.stack([y + 1.402 * v, y - .344136 * u - .714136 * v, y + 1.772 * u], -1).round(), 0, 255).astype(np.int16)
