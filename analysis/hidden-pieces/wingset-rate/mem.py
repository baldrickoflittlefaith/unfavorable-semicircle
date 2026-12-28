from lib import *; import resource
mb=lambda:resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1000
print("after import",mb()); x=np.random.default_rng(1).normal(size=int(float(sys.argv[1])*SR)); print("sound",mb()); curves(x,SR); print("curves",mb()); r,_=measure(x,SR); print("all",mb(),r["Mr"],r["Wlr"])
