// .NET Random, one seed per thread, D draws.  Per window of 2048 draws (step 1024), the best count of:
//  m 0..3  letters (EL file order), s = 1..4 draws per video, runs of 5 that may skip one lost video between neighbours (16 patterns)
//  m 4..7  letters, s = 5..8, runs of 5 without loss
//  m 8     titles (Next(1000000), +-1)
//  m 9..16 digits of season 17, s = 1..8, runs of 7 without loss
// usage: deep real.txt FIRST COUNT D tick|raw MARKFILE|calib
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <vector>
typedef uint32_t u32; typedef uint64_t u64;
#define NM 17
#define PF_BITS 19
__constant__ int c_mark[NM];
struct Hit{u32 seed;int m,val,win;};
__device__ __forceinline__ int bit(const u32*b,u32 k){return (__ldg(b+(k>>5))>>(k&31))&1;}
__global__ void run(u64 first,u32 count,int tick,int D,const u32*__restrict__ K5,const u32*__restrict__ PF,const u32*__restrict__ TW,const u32*__restrict__ DG,
                    Hit*hits,u32*nh,u32 maxh,u32*hist,int*best,int*tot){
 extern __shared__ u32 spf[];
 for(int i=threadIdx.x;i<(1<<PF_BITS)/32;i+=blockDim.x)spf[i]=PF[i];
 __syncthreads();
 u64 id=(u64)blockIdx.x*blockDim.x+threadIdx.x; if(id>=count)return;
 u64 q=first+id; u32 seed=tick?(u32)(q*125/8):(u32)q;
 const int MB=2147483647; int a[56]; int s=(int)seed; int sub=s<0?-s:s; if(s==(int)0x80000000)sub=MB;
 int mj=161803398-sub,mk=1; a[55]=mj;
 for(int i=1;i<55;i++){int ii=(21*i)%55;a[ii]=mk;mk=mj-mk;if(mk<0)mk+=MB;mj=a[ii];}
 for(int k=1;k<5;k++)for(int i=1;i<56;i++){a[i]-=a[1+(i+30)%55];if(a[i]<0)a[i]+=MB;}
 int ip=0,iq=21;
 unsigned char L[64],G[64];
 int cur[NM],prev[NM],bst[NM],bw[NM];
 for(int m=0;m<NM;m++){cur[m]=prev[m]=bst[m]=0;bw[m]=0;}
 const u32 P37[5]={1874161,50653,1369,37,1};
 for(int t=0;t<D;t++){
  if(++ip>=56)ip=1; if(++iq>=56)iq=1; int r=a[ip]-a[iq]; if(r==MB)r--; if(r<0)r+=MB; a[ip]=r;
  u32 l=(u32)(((u64)r*37)>>31), dg=(u32)(((u64)r*10)>>31), ti=(u32)(((u64)r*1000000)>>31);
  L[t&63]=l; G[t&63]=dg;
  cur[8]+=bit(TW,ti);
  // letters, with one lost video allowed between neighbours
  for(int st=1;st<=4;st++) if(t>=8*st){
   for(int g=0;g<16;g++){int p3=t-st*(1+(g&1)),p2=p3-st*(1+((g>>1)&1)),p1=p2-st*(1+((g>>2)&1)),p0=p1-st*(1+((g>>3)&1));
    u32 k=L[p0&63]*P37[0]+L[p1&63]*P37[1]+L[p2&63]*P37[2]+L[p3&63]*P37[3]+l;
    u32 h=k&((1u<<PF_BITS)-1); if((spf[h>>5]>>(h&31))&1) cur[st-1]+=bit(K5,k);}}
  for(int st=5;st<=8;st++) if(t>=4*st){
    u32 k=L[(t-4*st)&63]*P37[0]+L[(t-3*st)&63]*P37[1]+L[(t-2*st)&63]*P37[2]+L[(t-st)&63]*P37[3]+l;
    u32 h=k&((1u<<PF_BITS)-1); if((spf[h>>5]>>(h&31))&1) cur[st-1]+=bit(K5,k);}
  for(int st=1;st<=8;st++) if(t>=6*st){u32 k=0;for(int j=6;j>=1;j--)k=k*10+G[(t-j*st)&63];k=k*10+dg;cur[8+st]+=bit(DG,k);}
  if(t==54){for(int m=0;m<NM;m++)cur[m]=0;}
  if(tot){if(t==D-1)for(int m=0;m<NM;m++)tot[id*NM+m]+=cur[m];continue;}
  if((t&1023)==1023){for(int m=0;m<NM;m++){int w=cur[m]+prev[m];if(w>bst[m]){bst[m]=w;bw[m]=t>>10;}prev[m]=cur[m];cur[m]=0;}}
 }
 for(int m=0;m<NM;m++){int v=bst[m]>1023?1023:bst[m]; atomicAdd(hist+m*1024+v,1); atomicMax(best+m,bst[m]);
  if(bst[m]>=c_mark[m]){u32 i=atomicAdd(nh,1); if(i<maxh){hits[i].seed=seed;hits[i].m=m;hits[i].val=bst[m];hits[i].win=bw[m];}}}
}
#define CK(x) do{cudaError_t e=(x);if(e){fprintf(stderr,"cuda %s line %d\n",cudaGetErrorString(e),__LINE__);exit(1);}}while(0)
int main(int c,char**v){
 std::vector<int> se,le,ti; {FILE*f=fopen(v[1],"r");int a,b,d;while(fscanf(f,"%d %d %d",&a,&b,&d)==3){se.push_back(a);le.push_back(b);ti.push_back(d);}fclose(f);}
 int n=se.size(); const u32 P5=69343957;
 if(c>7&&strcmp(v[7],"totals")){const char*EL="0123456789ABCDEFGHIJKLMNOP*QRSTUVWXYZ";int map[37];for(int x=0;x<37;x++){const char*p=strchr(v[7],EL[x]);if(!p||strlen(v[7])!=37){fprintf(stderr,"bad order\n");exit(3);}map[x]=p-v[7];}
  for(auto&x:le)if(x<37)x=map[x];}
 std::vector<u32> K5(P5/32+2,0),PF((1<<PF_BITS)/32,0),TW(1000000/32+2,0),DG(10000000/32+2,0);
 for(int i=0;i+5<=n;i++){u32 k=0;int ok=1,big=0;for(int j=0;j<5;j++){if(le[i+j]>36||se[i+j]!=se[i]){ok=0;break;}k=k*37+le[i+j];big+=le[i+j]>9;}
  if(ok&&big){K5[k>>5]|=1u<<(k&31);u32 h=k&((1u<<PF_BITS)-1);PF[h>>5]|=1u<<(h&31);}}
 for(int i=0;i<n;i++)for(int d=-1;d<=1;d++){int x=ti[i]+d;if(x>=0&&x<1000000)TW[x>>5]|=1u<<(x&31);}
 for(int i=0;i+7<=n;i++){u32 k=0;int ok=1;for(int j=0;j<7;j++){if(se[i+j]!=17||le[i+j]>9){ok=0;break;}k=k*10+le[i+j];}if(ok)DG[k>>5]|=1u<<(k&31);}
 int totals=c>8&&!strcmp(v[7],"totals")?atoi(v[8]):0;
 u64 first=strtoull(v[2],0,0),cnt=strtoull(v[3],0,0);int D=atoi(v[4]),tick=!strcmp(v[5],"tick");
 int mark[NM];for(int m=0;m<NM;m++)mark[m]=1<<30;
 if(strcmp(v[6],"calib")){FILE*f=fopen(v[6],"r");for(int m=0;m<NM;m++)if(fscanf(f,"%d",mark+m)!=1)exit(2);fclose(f);}
 CK(cudaMemcpyToSymbol(c_mark,mark,sizeof mark));
 u32*dK,*dP,*dT,*dD,*dn,*dh;int*db;Hit*dH;u32 maxh=1<<20;
 CK(cudaMalloc(&dK,K5.size()*4));CK(cudaMalloc(&dP,PF.size()*4));CK(cudaMalloc(&dT,TW.size()*4));CK(cudaMalloc(&dD,DG.size()*4));
 CK(cudaMalloc(&dn,4));CK(cudaMalloc(&dh,NM*1024*4));CK(cudaMalloc(&db,NM*4));CK(cudaMalloc(&dH,maxh*sizeof(Hit)));
 int*dt=0; if(totals){CK(cudaMalloc(&dt,(size_t)totals*NM*4));CK(cudaMemset(dt,0,(size_t)totals*NM*4));cnt=totals;}
 CK(cudaMemcpy(dK,K5.data(),K5.size()*4,cudaMemcpyHostToDevice));CK(cudaMemcpy(dP,PF.data(),PF.size()*4,cudaMemcpyHostToDevice));
 CK(cudaMemcpy(dT,TW.data(),TW.size()*4,cudaMemcpyHostToDevice));CK(cudaMemcpy(dD,DG.data(),DG.size()*4,cudaMemcpyHostToDevice));
 CK(cudaMemset(dn,0,4));CK(cudaMemset(dh,0,NM*1024*4));CK(cudaMemset(db,0,NM*4));
 int shm=(1<<PF_BITS)/8; CK(cudaFuncSetAttribute(run,cudaFuncAttributeMaxDynamicSharedMemorySize,shm));
 cudaEvent_t e0,e1;cudaEventCreate(&e0);cudaEventCreate(&e1);cudaEventRecord(e0);
 const u64 CH=1<<24;
 for(u64 o=0;o<cnt;o+=CH){u32 k=(u32)((cnt-o)<CH?(cnt-o):CH);run<<<(k+255)/256,256,shm>>>(first+o,k,tick,D,dK,dP,dT,dD,dH,dn,maxh,dh,db,dt?dt+o*NM:0);CK(cudaGetLastError());}
 CK(cudaDeviceSynchronize());cudaEventRecord(e1);cudaEventSynchronize(e1);float ms;cudaEventElapsedTime(&ms,e0,e1);
 if(totals){std::vector<int> t((size_t)totals*NM);CK(cudaMemcpy(t.data(),dt,t.size()*4,cudaMemcpyDeviceToHost));
  for(int i=0;i<totals;i++){printf("%llu",(unsigned long long)(tick?(u32)((first+i)*125/8):(u32)(first+i)));for(int m=0;m<NM;m++)printf(" %d",t[(size_t)i*NM+m]);puts("");}return 0;}
 u32 nh;std::vector<u32> hist(NM*1024);int best[NM];CK(cudaMemcpy(&nh,dn,4,cudaMemcpyDeviceToHost));CK(cudaMemcpy(hist.data(),dh,NM*1024*4,cudaMemcpyDeviceToHost));CK(cudaMemcpy(best,db,NM*4,cudaMemcpyDeviceToHost));
 std::vector<Hit> H(nh<maxh?nh:maxh);if(H.size())CK(cudaMemcpy(H.data(),dH,H.size()*sizeof(Hit),cudaMemcpyDeviceToHost));
 const char*nm[NM]={"let s1 gap","let s2 gap","let s3 gap","let s4 gap","let s5","let s6","let s7","let s8","titles","dig s1","dig s2","dig s3","dig s4","dig s5","dig s6","dig s7","dig s8"};
 printf("# %s seeds %llu+%llu, %d draws, %.1f s, %u over the marks\n",tick?"clock-step":"raw",(unsigned long long)first,(unsigned long long)cnt,D,ms/1000,nh);
 for(int m=0;m<NM;m++){double s1=0,s2=0,N=0;for(int x=0;x<1024;x++){double h=hist[m*1024+x];N+=h;s1+=h*x;s2+=h*x*x;}double mu=s1/N;
  // value exceeded by 1 seed in 1e6 and 1e7
  double cum=0;int q6=-1,q7=-1;for(int x=1023;x>=0;x--){cum+=hist[m*1024+x];if(q7<0&&cum>=N*1e-7)q7=x;if(q6<0&&cum>=N*1e-6)q6=x;}
  printf("#  %-11s mean %.1f sd %.1f best %d  1e-6: %d 1e-7: %d\n",nm[m],mu,sqrt(s2/N-mu*mu),best[m],q6,q7);}
 for(auto&h:H)printf("HIT seed %u %s %d window %d\n",h.seed,nm[h.m],h.val,h.win);
}
