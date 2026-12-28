"""Second look at the matches of samples: a run of overlapping pieces round the hit, any place in the whole other soundtrack, any speed 0.9 to 1.6 (steps 0.05%).  python -B all_second.py > second.txt"""
from all_wave import *
C=[("RATE.webm","L",211.05,211.55,"BELT 12.mp4","L",.15),("RATE.webm","L",283.8,284.3,"BELT 12.mp4","L",.15),("RATE.webm","L",405.2,405.7,"BELT 12.mp4","L",.15),("BELT 12.mp4","R",300.7,301.2,"BROTHER 16-9I","R",.15),("BROTHER 12-zT","L",62,74,"BROTHER 48-T5","R",.4),("BROTHER 19-Y","R",72,82,"BROTHER 18-tq","R",.4),("BROTHER 32-jK","L",1.05,1.35,"BELT 12.mp4","L",.15),("BELT 15.mp4","R",206.05,206.45,"BELT 14.mp4","R",.15),("BELT 19.mp4","R",18.55,18.95,"BELT 12.mp4","R",.15),("BELT 1.mp4","R",234.1,234.5,"BELT 10.mp4","R",.15)]
for a,c,t0,t1,b,d,W in C:
    st=.05 if W<.3 else 1.
    try: ql,qh=(.6,.8) if "32-jK" in a else (.9,1.6); r=run(a,c,b,d,t0,t1,W*1.2,st,ql,qh,.0005) if "32-jK" not in a else run("BELT 12.mp4","L",a,c,305.0,305.5,.2,.05,1.3,1.6,.0005)
    except Exception as e: print(a,b,repr(e)); torch.cuda.empty_cache(); continue
    lim=1.5*r[:,5].max(); print("== %s %s %.2f-%.2f s -> %s %s: %d of %d pieces over 1.5 x highest backwards (%.2f)"%(a,c,t0,t1,b,d,(r[:,1]>lim).sum(),len(r),r[:,5].max()),flush=True)
    for x in r: print("   %.2f s  like %.2f  speed %.4f (%.2f semitones)  at %.3f s  backwards %.2f  other speeds %.2f"%(x[0],x[1],x[2],12*np.log2(x[2]),x[3],x[5],x[6]))
