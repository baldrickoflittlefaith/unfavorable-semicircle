"""polite Wayback queue: lines 'dir ts url name'; plain curl, honours Retry-After"""
import sys,os,time,re,subprocess
B=sys.argv[1]
for l in open(sys.argv[2]):
    d,ts,u,n=l.split()[:4]; os.makedirs(f'{B}/{d}',exist_ok=True); p=f'{B}/{d}/{n}'
    if os.path.exists(p): continue
    for k in range(6):
        subprocess.run(['curl','-sL','--compressed','-m','300','-D','/tmp/work/wf/hdr','-o',p+'.part',f'https://web.archive.org/web/{ts}id_/{u}'])
        h=open('/tmp/work/wf/hdr',errors='replace').read(); c=re.findall(r'^HTTP/\S+ (\d+)',h,re.M); c=c[-1] if c else '0'
        ra=re.findall(r'(?im)^retry-after: *(\d+)',h)
        if c=='200' and os.path.exists(p+'.part') and b'Temporarily Offline' not in open(p+'.part','rb').read(400):
            os.rename(p+'.part',p); print('ok',d,n,os.path.getsize(p)); break
        print('http',c,ra,n)
        if c in('404','403'): break
        time.sleep(int(ra[-1]) if ra else 30)
    if os.path.exists(p+'.part'): os.remove(p+'.part')
    time.sleep(2.5)
print('QUEUE DONE')
