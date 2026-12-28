# repos.py : zips of public repositories, streamed, one folder each; only the bytes of .uasset/.umap are read
import json,urllib.request,os,zipfile,re,time,sys,struct
W=sys.argv[1];have=set(l.strip().lower() for l in open(sys.argv[2]));s={}
for f in('gh1','gh2'):
    for r in json.load(open(W+'/web/'+f+'.json'))['items']:s[r['full_name']]=(r['created_at'][:10],r['size'],r['default_branch'])
pat=re.compile(rb'(?i)[ -~]{0,10}paddle[ _]?speed[ -~]{0,3}');tot=0;out=open(W+'/repos.tsv','a')
for n,(d,k,br) in sorted(s.items(),key=lambda z:z[1]):
    if n.lower() in have or d>'2023' or k>90000 or k==0:continue
    p=W+'/repos/'+n.replace('/','__')
    if os.path.exists(p):continue
    os.makedirs(p);z=p+'/a.zip'
    try:
        q=urllib.request.Request('https://codeload.github.com/%s/zip/refs/heads/%s'%(n,br),headers={'User-Agent':'generic-client'});r=urllib.request.urlopen(q,timeout=60);m=0
        with open(z,'wb') as o:
            while (b:=r.read(1<<20)):
                m+=len(b);tot+=len(b)
                if m>150e6 or tot>1.5e9:raise OSError('too large')
                o.write(b)
        a=zipfile.ZipFile(z);c=0;hit=set();ver=set();res=[]
        for i in a.infolist():
            if i.filename.lower().endswith(('.uasset','.umap')) and i.file_size<20e6:
                b=a.read(i);c+=1
                if b[:4]==b'\xc1\x83\x2a\x9e':ver.add(struct.unpack_from('<i',b,12)[0])
                for t in (b,b.replace(b'\0',b'')):
                    for x in pat.findall(t):hit.add(x.strip().decode('latin1'))
        out.write('%s\t%s\t%d\t%d\t%s\t%s\n'%(n,d,m,c,min(ver) if ver else '',' | '.join(sorted(hit))[:200]))
    except Exception as e:out.write('%s\t%s\t%s\n'%(n,d,'FAILED '+type(e).__name__+' '+str(e)[:60]))
    out.flush();time.sleep(1)
