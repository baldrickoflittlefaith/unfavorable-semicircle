# collect full-length audio of every distinct non-character clip in the original series -> nonchar.pkl (16 kHz)
import csv,pickle,collections,subprocess,numpy as np,sys
sys.path.insert(0,sys.argv[1]); from lib import *
g=collections.defaultdict(list)
for x in csv.DictReader(open(S+"/hunt/videos.csv")):
    if x['series']=='unnamed': g[x['audio_md5']].append(x)
O={}
for h,v in g.items():
    c=v[0]['char']
    if h=='noaudio' or c=='silence' or (len(c)==1 and not(c=='3' and len(v)<5)): continue
    if len(c)==36: continue
    a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",v[0]['path'],"-map","0:a:0","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float)
    O[h[:8]]=(c or "unlabelled",sorted({int(x['season']) for x in v}),len(v),v[0]['title'],a)
h='259570116fb8cfc149b3154212099ae6'; A=pickle.load(open(S+"/clips.pkl","rb"))[0]; O["2595_noname"]=("nameless",[0],1,"♐-",A[h])
pickle.dump(O,open(R+"/nonchar.pkl","wb")); print(len(O)); print([(k,v[0],v[1],v[2],round(len(v[4])/16000,1)) for k,v in O.items() if len(v[4])>16000*4.7])
