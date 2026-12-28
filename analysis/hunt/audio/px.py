exec(open('pf.py').read())
import json,subprocess,glob,os,sys
D=json.load(open('distinct.json'));PP='PROJECT_FOLDER/'
idx={os.path.basename(f):f for f in glob.glob(PP+'**/*',recursive=True)}
os.makedirs('pxs',exist_ok=True)
def rd(m,ss=0,t=2000):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(t),'-i',idx[m['files'][0]],'-map','0:a:0','-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(b,'<f4').reshape(-1,m['ch'])
def pxl(x,P):
    e=(np.arange(int(len(x)/P))*P).round().astype(int);return (np.add.reduceat(x[:e[-1]],e[:-1])/np.diff(e)).astype('f4')
J=[('BRINE',[312.5,625,1250,1250/3]),('BROTHER',[1032.9]),('BRILL 49999-D9',[312.5,625,1200]),('LOCK-P5',[375,300,750]),('RESET',[1250,2500]),('BELT 14',[149.4]),('HARVEST',[625])]
nt=0
for nm,cl in J:
    for k,m in D.items():
        if nm not in m['files'][0]:continue
        X=None if nm=='HARVEST' else rd(m)
        for c in cl:
            for ch in range(1 if nm in('HARVEST','BRINE') else m['ch']):
                v=np.load('harv_px.npy') if nm=='HARVEST' else pxl(X[:,ch],m['sr']/c)
                H=[]
                for W in(6000,40000):
                    for i in range(0,max(1,len(v)-W//2),max(W//2,len(v)//400)):
                        s=score(v[i:i+W],30,1500);nt+=1
                        if s and s[0]>7 and s[4]>.08 and s[2]>.2:H.append((round(float(s[0]),1),W,i,int(s[1]),round(float(s[2]),2),round(float(s[3]),2)))
                H.sort(reverse=True)
                import collections
                cc=collections.Counter(h[3] for h in H)
                print(m['files'][0][:24],c,'LR'[ch],len(v),'hits',len(H),cc.most_common(5),H[:3],flush=True)
print('tests',nt)
