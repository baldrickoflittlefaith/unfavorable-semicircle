"""Compares each file in a zip with every file held (by content), without unpacking to disk. python3 -I compare_zip.py ZIP PROJECT"""
import sys,zipfile,hashlib,os,re,collections
z=zipfile.ZipFile(sys.argv[1]); bad=z.testzip(); print('damaged file:',bad)
want=collections.defaultdict(list)
for i in z.infolist():
    if not i.is_dir(): want[i.file_size].append((hashlib.sha256(z.read(i)).hexdigest(),i.filename.encode('cp437','replace').decode('utf8','replace') if not i.flag_bits&0x800 else i.filename))
held={}; heldnum=collections.defaultdict(set)
for d in('archive-org','one-offs','brine','sources','viewer'):
    for p,_,fs in os.walk(os.path.join(sys.argv[2],d)):
        if 'lost-copies' in p: continue
        for f in fs:
            q=os.path.join(p,f)
            m=re.search(r'BRILL (49999|50\d{3})',f)
            if m: heldnum[m.group(1)].add(os.path.splitext(f)[1])
            try: s=os.path.getsize(q)
            except OSError: continue
            if s in want: held[hashlib.sha256(open(q,'rb').read()).hexdigest()]=q
kinds=collections.defaultdict(lambda:[0,0]); nums=collections.defaultdict(set)
for l in want.values():
    for h,n in l:
        k=re.sub(r'.*\((.*)\)(\.\w+)$',r'\1\2',n); kinds[k][0]+=1; kinds[k][1]+=h in held; nums[re.search(r'BRILL (\d+)',n).group(1)].add(k)
for k,v in kinds.items(): print(k,'files',v[0],'held byte for byte',v[1],sep='\t')
print(len(nums),'numbers',min(nums),max(nums),'absent from the zip:',[n for n in range(49999,50100) if str(n) not in nums]); print('not held at all:',[n for n in sorted(nums) if n not in heldnum])
print('kinds held of these numbers:',collections.Counter(e for n in nums for e in heldnum.get(n,())))
