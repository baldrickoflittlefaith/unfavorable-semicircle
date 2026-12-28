"""decode.py WORK LIST: decodes the sounds of LIST (name, sound in analysis/sound-files/items.tsv, optional @start+length in seconds) into WORK/dec. Run from the project folder."""
import subprocess,sys,csv,os,numpy as np
W=sys.argv[1]; os.makedirs(f"{W}/dec",exist_ok=True)
its={r[0]:r for r in csv.reader(open('analysis/sound-files/items.tsv'),delimiter='\t')}
def dec(name,path,ss=None,t=None):
    c=['ffmpeg','-nostdin','-v','error','-threads','1']
    if ss: c+=['-ss',str(ss)]
    c+=['-i',path,'-map','0:a:0']
    if t: c+=['-t',str(t)]
    r=subprocess.run(['ffprobe','-v','error','-select_streams','a:0','-show_entries','stream=sample_rate,channels','-of','csv=p=0',path],capture_output=True,text=True).stdout.strip().split(',')
    b=subprocess.run(c+['-f','s16le','-'],stdout=subprocess.PIPE,stdin=subprocess.DEVNULL).stdout
    a=np.frombuffer(b,'<i2').reshape(-1,int(r[1])); np.savez(f'{W}/dec/{name}.npz',a=a,fs=int(r[0])); print(name,r,len(a)/int(r[0]),flush=True)
for n,k in (l.split() for l in open(sys.argv[2])):
    k=k.split('@'); it=its[k[0]]; ss,t=(None,None)
    if len(k)>1: ss,t=map(float,k[1].split('+'))
    if it[6].endswith('.s16'):
        a=np.fromfile(it[6],'<i2').reshape(-1,int(it[2])); np.savez(f'{W}/dec/{n}.npz',a=a,fs=int(it[1])); print(n,'s16')
    else: dec(n,it[6],ss,t)
