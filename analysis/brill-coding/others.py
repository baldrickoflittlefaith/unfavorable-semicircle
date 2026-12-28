"""python3 -I others.py LIST.txt : the coding of the project's other saved YouTube videos, one line a sort, with how many and examples. Needs ffprobe."""
import sys,subprocess,json,collections,os
G=collections.OrderedDict()
for f in open(sys.argv[1]).read().split('\n'):
    if not f: continue
    j=json.loads(subprocess.run(['ffprobe','-v','error','-of','json','-show_entries','format_tags:stream=codec_type,codec_name,profile,level,channels,bit_rate,has_b_frames,refs:stream_tags=handler_name,creation_time,CREATION_TIME,encoder','file:'+f],capture_output=True,text=True).stdout or '{}'); s={x['codec_type']:x for x in j.get('streams',[])}; v=s.get('video',{}); a=s.get('audio',{}); t=(v.get('tags') or {}); ta=(a.get('tags') or {})
    n=' / '.join({x.split(' Created')[0] for x in (t.get('handler_name',t.get('HANDLER_NAME','')),ta.get('handler_name',''))}-{''}); who='YouTube' if 'Google' in str(j) or 'oogle' in n else 'joined with ffmpeg' if 'Lavf' in str(j) else '?'
    k=(v.get('codec_name'),v.get('profile'),'B-frames' if v.get('has_b_frames') else 'no B',a.get('codec_name'),str(a.get('channels'))+'ch',who); year=(str(j).split("reation_time': '")+['?'])[1][:4]; G.setdefault(k,[]).append((os.path.basename(f)[:28],year))
for k,l in sorted(G.items(),key=lambda x:-len(x[1])): print(len(l),*k,'| made',dict(collections.Counter(y for _,y in l)),'|',', '.join(x for x,_ in l[:: max(1,len(l)//5)][:6]))
