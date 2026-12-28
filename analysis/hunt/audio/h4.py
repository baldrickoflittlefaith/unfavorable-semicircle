# whole HARVEST -> one value per 625 Hz pixel, plus carrier phase components
import subprocess,numpy as np,sys
f=sys.argv[1];P=float(sys.argv[2]);out=sys.argv[3];ch=int(sys.argv[4]) if len(sys.argv)>4 else 0;nc=int(sys.argv[5]) if len(sys.argv)>5 else 1
p=subprocess.Popen(['ffmpeg','-v','error','-threads','1','-i',f,'-map','0:a:0','-f','f32le','-'],stdout=subprocess.PIPE)
buf=np.zeros(0,'f4');pos=0;o=[];k=0
while True:
    b=p.stdout.read(4*nc*(1<<21))
    if not b:break
    y=np.frombuffer(b,'<f4').reshape(-1,nc)[:,ch];buf=np.concatenate([buf,y])
    n=int((pos+len(buf))/P)-1-k
    if n<2:continue
    e=((k+np.arange(n+1))*P).round().astype(np.int64)-pos
    o.append((np.add.reduceat(buf[:e[-1]],e[:-1])/np.diff(e)).astype('f4'));k+=n;buf=buf[e[-1]:];pos+=e[-1]
v=np.concatenate(o);np.save(out,v);print(len(v))
