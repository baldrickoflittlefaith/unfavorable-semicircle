"""List the contents of public archives on archive.org (web listings only) and look for files of the four sizes. python3 -I scan_ia.py OUT QUERY ROWS"""
import json,sys,urllib.parse,re,time,html,os
exec(open("arc.py").read().split("if __name__")[0])
T={"A 34":11884496,"B 46":8039696,"C 47":8215600,"D 51":8914800}; out,q,rows=sys.argv[1:4]; seen=set(l.split("\t")[0] for l in open(out)) if os.path.exists(out) else set(); o=open(out,"a"); used=0
d=json.loads(get("https://archive.org/advancedsearch.php?"+urllib.parse.urlencode({"q":q,"fl[]":"identifier","rows":rows,"output":"json"})))["response"]["docs"]; print(len(d),"items",flush=True)
for i in (x["identifier"] for x in d):
    if i in seen: continue
    try: fs=json.loads(get("https://archive.org/metadata/"+i)).get("files",[])
    except Exception as e: print("fail",i,e); continue
    nv=nf=0; hits=[]
    for f in fs:
        n=f["name"]; s=int(f.get("size") or 0)
        for k,v in T.items():
            if 24<=s-v<=600: hits.append((k,n,s))
        if re.search(r"\.(zip|7z|rar|iso|tar|tgz|tar\.gz)$",n,re.I) and 3e6<s<2.5e10:
            try: h=get("https://archive.org/download/%s/%s/"%(i,urllib.parse.quote(n)),90); used=NET[0]; h=h.decode("utf8","replace")
            except Exception as e: print("  no listing",i,n[:50],str(e)[:50],flush=True); continue
            for url,p,z in re.findall(r'<a href="([^"]+)">([^<]*)</a>(?:(?!</tr>).)*?<td id="size">(\d+)',h,re.S):
                z=int(z); p=html.unescape(p); nf+=1;  nv+=p.lower().endswith('.vtf'); p.lower().endswith('.vtf') and z>3e6 and open('big.txt','a').write('%s\t%s\t%s\t%d\t%s\n'%(i,n,p,z,url)); p.lower().endswith('_dir.vpk') and open('vpks.txt','a').write('%s\t%s\t%s\t%d\t%s\n'%(i,n,p,z,url))
                for k,v in T.items():
                    if 24<=z-v<=600: hits.append((k,n+"//"+p,z))
    o.write("%s\t%d\t%d\t%s\n"%(i,nf,nv,json.dumps(hits))); o.flush()
    if hits or nv: print(i,"files",nf,"vtf",nv,hits[:12],flush=True)
    if used>float(sys.argv[4]): print("listing limit"); break
print("bytes of listings",used)
