# decode the middle keyframe-ish frame of each video as native YUV420 50x50 via concat demuxer
import csv,subprocess,sys,numpy as np,os
part=int(sys.argv[1]);np_=int(sys.argv[2])
D='/tmp/work/hunt/pictures/'
P=[r['path'] for r in csv.DictReader(open(D+'../videos.csv'))]
idx=list(range(len(P)))[part::np_]
FS=50*50+2*25*25
out=np.lib.format.open_memmap(D+f'yuv{part}.npy',mode='w+',dtype=np.uint8,shape=(len(idx),FS))
ok=np.zeros(len(idx),bool)
def run(ii):
    B=60
    for s in range(0,len(ii),B):
        b=ii[s:s+B]
        cmd=['ffmpeg','-v','error','-nostdin','-threads','1']
        for k in b: cmd+=['-an','-threads','1','-i','file:'+P[idx[k]]]
        # one raw output per input to distinct pipes is messy: use concat filter on first frames
        fl=''.join(f'[{j}:v]select=eq(n\\,30),scale=50:50,setsar=1,format=yuv420p,setpts=0[v{j}];' for j in range(len(b)))
        fl=''.join(f'[{j}:v]trim=start_frame=30:end_frame=31,setpts=PTS-STARTPTS,setsar=1,format=yuv420p[v{j}];' for j in range(len(b)))
        fl+=''.join(f'[v{j}]' for j in range(len(b)))+f'concat=n={len(b)}:v=1:a=0[o]'
        r=subprocess.run(cmd+['-filter_complex',fl,'-map','[o]','-fps_mode','passthrough','-f','rawvideo','-'],capture_output=True)
        if len(r.stdout)==FS*len(b):
            out[b]=np.frombuffer(r.stdout,np.uint8).reshape(len(b),FS);ok[b]=1
        elif len(b)>1:
            for k in b: one(k)
        else: one(b[0])
def one(k):
    r=subprocess.run(['ffmpeg','-v','error','-nostdin','-threads','1','-i','file:'+P[idx[k]],'-map','0:v:0','-pix_fmt','yuv420p','-vf','scale=50:50','-frames:v','31','-f','rawvideo','-'],capture_output=True)
    n=len(r.stdout)//FS
    if n: out[k]=np.frombuffer(r.stdout[(n-1)*FS:n*FS],np.uint8);ok[k]=1
    else: print('FAIL',idx[k],P[idx[k]],r.stderr[-200:],flush=True)
lim=int(sys.argv[3]) if len(sys.argv)>3 else len(idx)
run(list(range(lim)))
np.save(D+f'ok{part}.npy',ok);print('done',part,ok.sum(),flush=True)
