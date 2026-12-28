"""Reads Y, U, V and the encoder's step sizes of every shown frame from the four videos.  PYTHON -B analysis/slim-mesh/yuv.py SCRATCH
VP8 frame header after RFC 6386, sections 9 and 19.2. Saves yuv.npy (86400 x 3, mean of the middle), steps.npy (step of Y, U, V in levels), kind.npy (key frame, shown)."""
import glob,subprocess,sys,json,numpy as np
o=sys.argv[1]
DC=[4,5,6,7,8,9,10,10,11,12,13,14,15,16,17,17,18,19,20,20,21,21,22,22,23,23,24,25,25,26,27,28,29,30,31,32,33,34,35,36,37,37,38,39,40,41,42,43,44,45,46,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,76,77,78,79,80,81,82,83,84,85,86,87,88,89,91,93,95,96,98,100,101,102,104,106,108,110,112,114,116,118,122,124,126,128,130,132,134,136,138,140,143,145,148,151,154,157]
class Bool:
    def __init__(s,b): s.b=b; s.i=2; s.v=(b[0]<<8)|b[1]; s.r=255; s.n=0
    def bit(s,p=128):
        sp=1+(((s.r-1)*p)>>8); S=sp<<8
        if s.v>=S: r=1; s.r-=sp; s.v-=S
        else: r=0; s.r=sp
        while s.r<128:
            s.v<<=1; s.r<<=1; s.n+=1
            if s.n==8: s.n=0; s.v|=s.b[s.i] if s.i<len(s.b) else 0; s.i+=1
        return r
    def lit(s,n):
        x=0
        for _ in range(n): x=x*2+s.bit()
        return x
    def sig(s,n): x=s.lit(n); return -x if s.bit() else x
    def opt(s,n): return s.sig(n) if s.bit() else 0
seg={"on":0,"abs":0,"q":[0]*4}
def head(p):
    t=p[0]|p[1]<<8|p[2]<<16; key=not t&1; shown=t>>4&1; b=Bool(p[10:] if key else p[3:])
    if key: b.lit(2); seg.update(on=0,abs=0,q=[0]*4)
    seg["on"]=b.bit()
    if seg["on"]:
        um,ud=b.bit(),b.bit()
        if ud: seg["abs"]=b.bit(); seg["q"]=[b.opt(7) for _ in range(4)]; [b.opt(6) for _ in range(4)]
        if um: [b.lit(8) if b.bit() else 255 for _ in range(3)]
    b.lit(1); b.lit(6); b.lit(3)
    if b.bit():
        if b.bit(): [b.opt(6) for _ in range(8)]
    b.lit(2); q=b.lit(7); d=[b.opt(4) for _ in range(5)]
    return key,shown,q,d,seg["on"],seg["abs"],list(seg["q"])
c=lambda x:min(127,max(0,x)); Y=[];Q=[];K=[];odd=0
for i in range(4):
    f=glob.glob(f"archive-org/unfavorablesemicircle_201912/youtube2/*SLIM {i}-*.webm")[0]
    raw=subprocess.run(["ffmpeg","-nostdin","-v","error","-i",f,"-fps_mode","passthrough","-pix_fmt","yuv420p","-f","rawvideo","-"],capture_output=True,check=True).stdout
    a=np.frombuffer(raw,np.uint8).reshape(-1,3750); y=a[:,:2500].reshape(-1,50,50)[:,5:45,5:45].reshape(len(a),-1); u=a[:,2500:3125].reshape(-1,25,25)[:,3:22,3:22].reshape(len(a),-1); v=a[:,3125:].reshape(-1,25,25)[:,3:22,3:22].reshape(len(a),-1)
    med=lambda z:(lambda m:np.array([zz[abs(zz.astype(int)-mm)<=3].mean() for zz,mm in zip(z,m)]))(np.median(z,1)); Y.append(np.stack([med(y),med(u),med(v)],1)[:21600])
    j=json.loads(subprocess.run(["ffprobe","-v","error","-select_streams","v","-show_packets","-show_data","-of","json",f],capture_output=True,check=True).stdout)["packets"]; qq=[];kk=[];hid=0
    for p in j:
        b=bytes.fromhex("".join(l[10:49].replace(" ","") for l in p["data"].strip().split("\n"))); k,s,q,d,on,ab,sq=head(b)
        odd+=on
        if s: qq.append([2*DC[c(q+d[1])]/64,min(DC[c(q+d[3])],132)/8,min(DC[c(q+d[3])],132)/8,q]); kk.append([k,hid]); hid=0
        else: hid+=1
    print("SLIM",i,"decoded",len(a),"shown packets",len(qq),"of",len(j),"key frames",sum(k for k,_ in kk)); Q.append(np.array(qq)[:21600]); K.append(np.array(kk)[:21600])
Y=np.concatenate(Y);Q=np.concatenate(Q);K=np.concatenate(K); np.save(o+"/yuv.npy",Y);np.save(o+"/steps.npy",Q);np.save(o+"/kind.npy",K)
print("frames with segments",odd); print("quantiser index quantiles 0 5 25 50 75 95 100",np.quantile(Q[:,3],[0,.05,.25,.5,.75,.95,1])); print("steps of Y and of U,V: medians",np.median(Q,0)[:3]); print("spread of Y U V",Y.std(0).round(1))
