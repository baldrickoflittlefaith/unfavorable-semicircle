"""Loudness (root mean square, 40 ms windows, full scale = 1) through the handshake in ZUFCHO. From the project folder: python -B analysis/sound-pages/level.py > analysis/sound-pages/level.txt"""
import subprocess,numpy as np,glob
f=[x for x in glob.glob("**/*ZUFCHO*",recursive=True) if x.lower().endswith((".mp4",".webm",".mkv"))][0]; print(f)
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","2","-ar","44100","-f","f32le","-"],capture_output=True).stdout,np.float32).reshape(-1,2)[:,1]
h=x[int(2.81*44100):int(3.79*44100)]
w=int(.04*44100)
for i in range(0,len(h)-w,w//2): print("%.2f %.3f"%((i+w/2)/44100,np.sqrt((h[i:i+w]**2).mean())),end=" | ")
