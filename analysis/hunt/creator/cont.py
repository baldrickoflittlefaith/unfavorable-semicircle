import subprocess,glob,os,re,collections as C,numpy as np,struct
P='PROJECT_FOLDER/one-offs/'
SIG=[b'PK\x03\x04',b'Rar!\x1a',b'7z\xbc\xaf\x27',b'\x89PNG\r',b'%PDF-',b'\x1f\x8b\x08\x00',b'GIF89a',b'OggS',b'LAME',b'ID3\x03',b'-----BEGIN',b'http://',b'https://']
for f in sorted(glob.glob(P+'*/*')):
    n=os.path.basename(f)[:26]; sz=os.path.getsize(f); d=open(f,'rb').read(); s=[(x[:6],d.count(x),d.find(x),round(sz/256**len(x),3)) for x in SIG if x in d]
    # container walk
    end=''
    if f.endswith('mp4'):
        o=0;at=[]
        while o+8<=sz:
            l,t=struct.unpack('>I4s',d[o:o+8]); l=struct.unpack('>Q',d[o+8:o+16])[0] if l==1 else (l or sz-o); at.append((t.decode('latin1'),l)); o+=l
        end=f'atoms {at[:8]} leftover {sz-o}'
    del d
    big=sz>120e6
    pt='' 
    if not big:
        r=subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','packet=pts_time','-of','csv=p=0',f],capture_output=True,text=True); t=np.array([float(x.strip(',')) for x in r.stdout.split() if x.strip(',') not in('','N/A')]); 
        if len(t)>2: g=np.round(np.diff(np.sort(t))*1000).astype(int); pt=f'frames {len(t)} last {t.max():.2f}s gaps(ms) {C.Counter(g.tolist()).most_common(5)} max {g.max()}'
    print(n,'|',pt,'|',end,'|',s,'|',r.stderr[:100].replace('\n',' ') if not big else '')
