"""Our own videos: 50 x 50 frames of one colour with grain, VP8 like YouTube's, read back as frame averages (Y, U, V as decode.py)."""
import subprocess, os, numpy as np
from decode import yuv, rgb
def send(f, fr, kbit, grain=2.5, seed=5):
    """fr: frames x 3, whole levels are made here (an 8-bit picture has no others)"""
    rng=np.random.default_rng(seed); p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","50x50","-r","30","-i","-","-c:v","libvpx","-b:v",f"{kbit}k","-g","128","-auto-alt-ref","1","-lag-in-frames","16","-threads","1","-pix_fmt","yuv420p",f],stdin=subprocess.PIPE)
    for a in range(0,len(fr),2000): x=np.clip(np.rint(fr[a:a+2000]),0,255)[:,None]; p.stdin.write(np.clip(np.rint(x+rng.normal(0,grain,(len(x),2500,1))),0,255).astype(np.uint8).tobytes())
    p.stdin.close(); assert p.wait()==0; q=yuv(f); s=os.path.getsize(f)*8/(len(fr)/30)/1000; os.remove(f); return q,s
