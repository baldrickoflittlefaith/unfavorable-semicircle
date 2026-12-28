# decode every distinct non-letter clip of the original series at native rate
import csv,subprocess,collections,numpy as np,pickle,json
r=list(csv.DictReader(open('../videos.csv')))
c={}
cnt=collections.Counter(); seas=collections.defaultdict(set); ids=collections.defaultdict(list)
for x in r:
    if x['series']!='unnamed': continue
    ch=x['char']
    if len(ch)==1 or len(ch)==36: continue
    m=x['audio_md5']; cnt[m]+=1; seas[m].add(int(x['season'])); ids[m].append((int(x['order']),x['number'])); c.setdefault(m,(ch,x['path']))
out={}
for m,(ch,p) in c.items():
    j=json.loads(subprocess.run(['ffprobe','-v','error','-select_streams','a','-show_entries','stream=sample_rate,channels,codec_name,bit_rate','-of','json',p],capture_output=True).stdout)['streams']
    if not j: print(m,ch,'no audio');continue
    s=j[0];sr=int(s['sample_rate']);n=int(s['channels'])
    b=subprocess.run(['ffmpeg','-v','error','-i',p,'-map','0:a:0','-f','f32le','-'],capture_output=True).stdout
    a=np.frombuffer(b,'<f4').reshape(-1,n)
    out[m]=dict(sr=sr,a=a,label=ch,count=cnt[m],seasons=sorted(seas[m]),ids=ids[m],path=p)
pickle.dump(out,open('noise.pkl','wb'))
import hashlib
for m,o in sorted(out.items(),key=lambda t:(t[1]['seasons'],t[1]['label'])):
    a=o['a'];mono=a.shape[1]==1 or np.abs(a[:,0]-a[:,-1]).max()<1e-4
    print(m[:8],o['seasons'],o['label'][:24],'n=%d'%o['count'],o['sr'],a.shape[1],'mono' if mono else 'STEREO','%.2fs'%(len(a)/o['sr']),'rms %.3f dc %.4f peak %.2f'%(a.std(),a.mean(),np.abs(a).max()),'first',o['ids'][0][1])
