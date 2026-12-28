"T4: the creation time in the header (mvhd) of every first-channel clip. python3 -B clock_read.py OUT.tsv; run from the project folder."
import os,struct,sys
o=open(sys.argv[1],"w");o.write("youtube_id\tkind\tnumber\tfile_time\theader_time\n")
for k in("original","brill"):
    d="archive-org/first-channel-clips/"+k
    for f in sorted(os.listdir(d)):
        if not f.endswith(".mp4"):continue
        p=d+"/"+f;b=open(p,"rb").read();i=b.find(b"mvhd");t=0
        if i>0:v=b[i+4];t=struct.unpack(">Q" if v else ">I",b[i+8:i+(16 if v else 12)])[0]-2082844800
        o.write("%s\t%s\t%s\t%d\t%d\n"%(f[:-4][-11:],k,f[:-16].lstrip("♐").replace("BRILL","").strip(),os.path.getmtime(p),t))
