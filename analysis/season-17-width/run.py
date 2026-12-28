"""run.py WORKER [NAME:W ...] : places lists at widths; without names, the whole queue: all lists at all 26 widths, then the season at every width within 3 of its best. Several workers may share the queue; begun again, it goes on. From the project folder, S2_TMP: scratch folder with pics/"""
from lists import *; import fcntl,glob
def read():
    d={}
    for f in glob.glob(H17+'/runs-2*.tsv'):
        for l in open(f):
            v=l.rstrip('\n').split('\t')
            if v[0]!='list' and len(v)==6: d[v[0],int(v[1])]=(float(v[2]),float(v[3]),int(v[4]),float(v[5]))
    return d
def go(nm,W):
    if (nm,W) in read(): return
    os.makedirs(T2+'/lock',exist_ok=True); L=open(f'{T2}/lock/{nm}-{W}','w')
    try: fcntl.flock(L,fcntl.LOCK_EX|fcntl.LOCK_NB)
    except OSError: return
    if (nm,W) in read(): return
    b,_,sd=nm.partition('@'); x,_,c=make(b); hid=folds(NX,c)==0; s=time.time(); p,A,d=everything(net,x,W,hid=hid,seed=int(sd or 10*c+1)); i,u,v=pairs(x,p,W,hid); s=time.time()-s
    os.makedirs(T2+'/all',exist_ok=True); np.savez_compressed(f'{T2}/all/{nm}-{W}.npz',pos=p,x=x,hid=hid,cer=certainty(p,A,W))
    if not os.path.exists(TAB17): open(TAB17,'w').write('list\twidth\tscore\tshapes\tempty\tseconds\n')
    open(TAB17,'a').write(f'{nm}\t{W}\t{1-u.sum()/v.sum():.4f}\t{shape(x,p,W,hid):.4f}\t{p[-1]+1-NX}\t{s:.0f}\n')
def queue():
    """names and widths in order of need: S2_TMP/queue.txt (NAME:W a line, read again before every run), then everything"""
    f=T2+'/queue.txt'; q=[l.strip() for l in open(f) if l.strip()] if os.path.exists(f) else []; seen=set(q)
    return q      # from the change of plan on, December 26: the file alone. NAME@SEED: another random start
def version(): return open(T2+'/version.txt').read().strip()
if __name__=='__main__':
    import fast; fast.install(); torch.cuda.set_per_process_memory_fraction(3.*2**30/torch.cuda.get_device_properties(0).total_memory)      # time only: see CHECKS.txt
    V=version(); TAB17=f'{H17}/runs-{V}-{A17[1]}.tsv'; net=getnet('analysis/straighten2/weights/net.pt')
    if V[0]!='1': import engine; engine.install(net)      # from version 2 on: the compiled model
    print('begins',V,time.strftime('%F %H:%M'),flush=True); bad=set()
    while True:
        if version()!=V: print('new version, stops',flush=True); sys.exit(3)
        d=read(); L=[q for q in queue() if (q.split(':')[0],int(q.split(':')[1])) not in d and q not in bad]
        if not L: break
        for q in L:
            n=len(d); go(*(lambda a:(a[0],int(a[1])))(q.split(':'))); d2=read()
            if len(d2)>n: break
        else: time.sleep(5); continue
    print('ended',time.strftime('%F %H:%M'),flush=True)
