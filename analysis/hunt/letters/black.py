import sys;sys.path.insert(0,sys.argv[1])
from common import *
import subprocess,os
b=np.where((rgb.sum(1)==0)&(uc>=0))[0]
allb=np.where(rgb.sum(1)==0)[0];print('all pure black by season',collections.Counter(us[allb].tolist()))
for a in b:
  r=U[a];o=subprocess.run(['ffmpeg','-v','error','-i',r['path'],'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
  p=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height,nb_frames,duration','-of','csv=p=0',r['path']],capture_output=True,text=True).stdout.strip()
  w,h=map(int,p.split(',')[:2]);im=np.frombuffer(o,np.uint8).reshape(h,w,3).astype(int);med=np.median(im.reshape(-1,3),0)
  d=np.abs(im-med).sum(2);yy,xx=np.where(d>30)
  print(us[a],a,r['number'],(AL+'_')[uc[a]],r['time_utc_epoch'],p,'med',med.astype(int),'mean',im.mean().round(2),'dot',len(xx),(xx.mean().round(1),yy.mean().round(1)) if len(xx) else None,os.path.getsize(r['path']),r['audio_md5'][:6])
