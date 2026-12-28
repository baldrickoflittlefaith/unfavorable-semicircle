"""python export.py PROJECTDIR OUT.tsv DIR ... : one line per scanned file: group, seconds, seconds with sound, hits, leads, and the file (in the project, or its bare name if it is not kept there)"""
import sys,json,glob,os,collections
root=os.path.abspath(sys.argv[1])+"/";o=open(sys.argv[2],"w");o.write("group\tseconds\twith sound\thits\tleads\tfile\n")
for d in sys.argv[3:]:
    for j in sorted((json.load(open(f)) for f in glob.glob(d+"/*.json")),key=lambda j:j["file"]):
        n={"HIT":collections.Counter(),"lead":collections.Counter()}
        for k,v in j["count"].items():c,s,kd,h=k.split("|");n[h][f"{kd} x{s}"]+=v
        p=j["file"];p=p[len(root):] if p.startswith(root) else p if not p.startswith("/") else "not kept: "+"/".join(p.split("/")[-2:])
        o.write("\t".join([os.path.basename(d.rstrip("/")),f"{j['seconds']:.0f}",f"{j['sound']:.0f}"]+["; ".join(f"{a} {b}" for a,b in sorted(n[h].items())) or "-" for h in("HIT","lead")]+[p])+"\n")
