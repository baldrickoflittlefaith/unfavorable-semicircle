"""The read layer from 165 to 215 s (sped up) as an MP3: the end of the first tone recording, then the middle. Only the average level and everything over 4,000 Hz are taken away. Run in WORK: listen.py OUT.mp3"""
import numpy as np,subprocess,sys; from scipy.signal import butter,sosfiltfilt
r=np.load("read.npy").astype(float)[165*44100:215*44100]; y=sosfiltfilt(butter(4,[60,4000],"band",fs=44100,output="sos"),r); y=np.clip(y/np.percentile(abs(y),99.8),-1,1)*.7
subprocess.run(["ffmpeg","-v","error","-y","-f","s16le","-ar","44100","-ac","1","-i","-","-b:a","64k",sys.argv[1]],input=(y*32767).astype("<i2").tobytes(),check=True)
