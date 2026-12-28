# decode.py VIDEO (GOLDEN): writes g.i16, the whole soundtrack as byte value*64 (byte = sample*128+128); 1.8 GB, delete after use
import sys,subprocess,numpy as np
f=sys.argv[1]
p=subprocess.Popen(["ffmpeg","-v","error","-threads","1","-i",f,"-map","0:a:0","-f","f32le","-"],stdout=subprocess.PIPE)
out=open("g.i16","wb")
while True:
    b=p.stdout.read(1<<22)
    if not b: break
    np.round((np.frombuffer(b,"<f4")*128+128)*64).astype("<i2").tofile(out)
