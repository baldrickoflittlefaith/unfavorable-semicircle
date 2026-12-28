"""Save address, size and hash of every downloaded comparison file. usage: save_lists.py workdir firstsearchdir bigdir outdir
videos.tsv: group, id, address, upload date, size asked for, bytes, sha256, title     frames.tsv: frame, seconds, bytes, sha256
stills.tsv: folder/number, address (page or NASA id), date given, bytes, sha256       codec-photos.tsv: file, bytes, sha256"""
import sys,hashlib,pathlib
W,S,B,O=map(pathlib.Path,sys.argv[1:5]); O.mkdir(exist_ok=True)
hs=lambda p:(str(p.stat().st_size),hashlib.sha256(p.read_bytes()).hexdigest())
def out(n,head,rows): (O/n).write_text('\n'.join(['\t'.join(head)]+['\t'.join(r) for r in rows])+'\n'); print(n,len(rows))
info={l.split('|')[1]:l.rstrip('\n').split('|',4) for l in (W/'vidlist.txt').read_text().splitlines() if l.count('|')>=4}
r=[]
for g in sorted((W/'vid').iterdir()):
    for v in sorted(g.iterdir()):
        if v.suffix in('.mp4','.webm'):
            i=info.get(v.stem,[g.name,v.stem,'','','']); r.append([g.name,v.stem,'https://www.youtube.com/watch?v='+v.stem,i[2],i[3],*hs(v),i[4]])
out('videos.tsv',['group','id','address','uploaded','size','bytes','sha256','title'],r)
t={}
for f in W.glob('frm/frames.tsv'): t.update({l.split('\t')[0]:l.split('\t')[2] for l in f.read_text().splitlines()})
out('frames.tsv',['frame','seconds','bytes','sha256'],[[str(p.relative_to(W/'frm')),t.get(str(p.relative_to(W/'frm')),'?'),*hs(p)] for p in sorted((W/'frm').glob('*/*.png'))])
r=[]
for d in sorted(S.iterdir())+sorted((W/'st').iterdir()):
    if not (d/'sources.tsv').is_file(): 
        continue
    for l in (d/'sources.tsv').read_text().splitlines():
        c=l.split('\t'); p=d/c[0]
        if p.is_file():
            addr=next((x for x in c if x.startswith('http')),None) or ('https://images.nasa.gov/details/'+c[2] if d.name[:2]=='n-' else ' '.join(c[1:])); date=c[1] if d.name[:2]=='n-' else (c[2] if len(c)>3 else '')
            r.append([d.name+'/'+c[0],addr,date,*hs(p)])
out('stills.tsv',['image','address','date','bytes','sha256'],r)
out('codec-photos.tsv',['file','bytes','sha256'],[[p.name,*hs(p)] for p in sorted(B.glob('*.jpg'))])
