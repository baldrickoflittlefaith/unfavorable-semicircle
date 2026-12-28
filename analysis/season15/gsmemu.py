# feed ordinary file bytes to libgsm the way libsndfile does (raw GSM 6.10; refused frame -> old buffer played again). usage: gsmemu.py file...
import sys,ctypes,numpy as np
G=ctypes.CDLL('libgsm.so.1');G.gsm_create.restype=ctypes.c_void_p;G.gsm_decode.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_void_p]
for f in sys.argv[1:]:
    b=open(f,'rb').read(170000);g=G.gsm_create();buf=(ctypes.c_int16*160)();o=[];bad=0
    for i in range(0,len(b)-33,33):
        bad+=G.gsm_decode(g,b[i:i+33],buf)!=0;o.append(np.array(buf,float)/32768)
    x=np.array(o);d=np.sqrt(((x[1:]-x[:-1])**2).mean(1));c=np.nonzero(d>.12)[0];r=np.diff(c)
    print(f.split('/')[-1][:30],'refused %.3f'%(bad/len(o)),'changes',len(c),'mean run %.1f'%(r.mean() if len(r) else -1),'peak share %.2f'%(abs(x)>.98).mean())
