import sys,time,urllib.request,gzip,io,re,os,json
S='/tmp/work'
B='https://data.commoncrawl.org/cc-index/collections/'
ids=sorted((l.strip() for l in open(S+'/colls.txt') if re.match(r'CC-MAIN-20(1[5-9]|2\d)-\d\d$',l.strip())))
ids=[i for i in ids if i>='CC-MAIN-2015-14']
P=['com,unfavorablesemicircle','com,youtube)/channel/uclzgzsnnqkhncrvj6lmnpww','com,youtube)/channel/uclebjyql1kkskkz_abqfpaq','com,reddit)/r/unfavorablesemicircle','com,twitter)/unfavorablesem','com,wikia,ufsc)','com,fandom,ufsc)','se,tomasf)','com,google,plus)/100522957117354193465','com,youtube)/user/unfavorablesemi']
W=48*1024;last=0
def rng(u,a,b):
    global last
    for k in range(6):
        w=last+1.6-time.time()
        if w>0: time.sleep(w)
        try:
            r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-script/1.0','Range':f'bytes={a}-{b}'}),timeout=60)
            d=r.read();last=time.time();cr=r.headers.get('Content-Range','')
            return d,int(cr.split('/')[1]) if '/' in cr else len(d)
        except Exception as e:
            last=time.time();err=e;time.sleep(10*(k+1))
    raise err
hint={}
out=open(S+'/cc2_hits.txt','a');log=open(S+'/cc2.log','a')
done={tuple(l.split()[:2]) for l in open(S+'/cc2.log')}
for c in ids:
    u=B+c+'/indexes/cluster.idx'
    try: _,size=rng(u,0,10)
    except Exception as e: log.write(f'{c} - NOIDX {e}\n');log.flush();continue
    cache=[]
    def win(pos):
        a=max(0,min(pos,size-W))
        for ca,L in cache:
            if ca<=pos<ca+W-4000: return ca,L
        d,_=rng(u,a,a+W-1);ls=d.split(b'\n')
        L=[x.decode('utf8','replace') for x in (ls[1:-1] if a else ls[:-1])];cache.append((a,L));return a,L
    for p in P:
        if (c,p) in done: continue
        try:
            lo,hi=0,size;pos=int(hint.get(p,0.5)*size);n=0;blk=[]
            while n<30:
                a,L=win(pos);n+=1
                ks=[x.split('\t')[0] for x in L]
                if ks[0].split(' ')[0]>=p and a>0: hi=a; pos=max(0,a-W+2000) if hint.get(p) and n<4 else (lo+hi)//2
                elif ks[-1].split(' ')[0]<p and a+W<size: lo=a+W; pos=a+W-3000 if hint.get(p) and n<4 else (lo+hi)//2
                else: break
                if hi-lo<W: pos=max(0,lo-3000);
            hint[p]=pos/size
            # blocks: last with key<p , through those startswith p
            i0=max([i for i,k in enumerate(ks) if k.split(' ')[0]<p] or [0]);blk=[L[i0]]+[L[i] for i,k in enumerate(ks) if i>i0 and k.startswith(p)]
            hits=0
            for b in blk[:12]:
                f=b.split('\t');o,l=int(f[2]),int(f[3])
                d,_=rng(B+c+'/indexes/'+f[1],o,o+l-1)
                for line in gzip.decompress(d).decode('utf8','replace').splitlines():
                    if line.startswith(p): out.write(c+'\t'+line+'\n');hits+=1
            out.flush();log.write(f'{c} {p} {hits} probes={n} blocks={len(blk)}\n');log.flush()
        except Exception as e: log.write(f'{c} {p} ERR {e!r}\n');log.flush()
log.write('ALL DONE\n');log.close()
