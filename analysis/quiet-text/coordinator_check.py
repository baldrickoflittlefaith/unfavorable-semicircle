"""coordinator_check.py GEN_VIDEO : written apart. GEN's right side from 1,913 s gave the "words" of four letters at 346.7 letters a second. Does the wave itself repeat every 5 letters, so that any reading at a fifth of the period gives such words?
Likeness of the wave with itself (15 to 400 Hz, 1 s) at the shift that fits best between 2 and 40 ms, at 1,913 s and at 12 other places; and the spread of that shift."""
import subprocess, sys, numpy as np; from scipy.signal import butter, sosfiltfilt
def part(t): 
    x = np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-ss",str(t),"-t","2","-i",sys.argv[1],"-ac","2","-ar","16000","-f","f32le","-"],capture_output=True).stdout,"<f4").reshape(-1,2)[:,1]; return sosfiltfilt(butter(3,(15,400),"band",fs=16000,output="sos"),x)
for t in [1913]+list(range(100,2150,170)):
    x = part(t); a = x[4000:20000]; c = [np.corrcoef(a, x[4000+k:20000+k])[0,1] for k in range(32, 640)]; k = int(np.argmax(np.array(c) > max(c)-.03))+32; print("%5d s: repeats every %.2f ms, likeness %.2f, five letters to a repeat = %.1f letters a second" % (t, k/16, c[k-32], 5*16000/k))
