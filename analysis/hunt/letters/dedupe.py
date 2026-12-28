import sys;sys.path.insert(0,sys.argv[1])
from common import *
import subprocess,hashlib,time
from concurrent.futures import ThreadPoolExecutor
def fr(a):
  o=subprocess.run(['ffmpeg','-v','error','-threads','1','-i',U[a]['path'],'-frames:v','1','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
  im=np.frombuffer(o,np.uint8).reshape(50,50).astype(int);d=np.abs(im-np.median(im));y,x=np.unravel_index(d.argmax(),d.shape)
  w=d*(d>d.max()*.4);return a,hashlib.md5(o).hexdigest(),int(d.max()),int(round((w*np.arange(50)).sum()/max(1,w.sum()))),int(round((w*np.arange(50)[:,None]).sum()/max(1,w.sum())))
def run(nm,ix):
  with ThreadPoolExecutor(2) as ex:r=list(ex.map(fr,ix))
  G=collections.defaultdict(list)
  pos=collections.Counter((x,y) for _,_,m,x,y in r if m>20);n=sum(pos.values());coll=sum(v*(v-1)//2 for v in pos.values())
  K=collections.Counter((U[a]['audio_md5'],x,y,tuple(rgb[a])) for a,h,m,x,y in r);H=collections.Counter((U[a]['audio_md5'],h) for a,h,*_ in r)
  xs=[k[0] for k in pos];ys=[k[1] for k in pos]
  # expected same-audio same-pos from the any-audio collision rate
  au=collections.Counter(U[a]['audio_md5'] for a in ix);same=sum(v*(v-1)//2 for v in au.values());allp=len(ix)*(len(ix)-1)//2
  print(nm,'n',len(ix),'visible dots',n,'distinct pos',len(pos),'x',(min(xs),max(xs)) if xs else '','y',(min(ys),max(ys)) if ys else '','position collisions any audio',coll,'| identical (audio,pos,colour) pairs',sum(v*(v-1)//2 for v in K.values()),'identical (audio,frame) pairs',sum(v*(v-1)//2 for v in H.values()),'expected if no filter',round(coll*same/allp,1),flush=True)
def rg(s,c):return np.where((us==s)&(rgb==c).all(1))[0]
run('s9 white',rg(9,(255,255,255)))
run('s12 black',rg(12,(0,0,0)));run('s12 135,132,67',rg(12,(135,132,67)));run('s12 1,1,1',rg(12,(1,1,1)))
run('s11 white',rg(11,(255,255,255)));run('s11 red',rg(11,(236,27,34)));run('s14 red',rg(14,(253,0,0)))
