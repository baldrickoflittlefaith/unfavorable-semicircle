// Faster rewrite of deep.cu.  The generator's state cycles every 55 draws, so the time loop runs 55 draws per turn: every index is a
// constant, and the state, the recent letters and digits stay in registers.  Windows are 2 x 1045 draws (19 turns), moved by 1045.
// Counting starts at draw 55.  usage as deep.cu; extra mode "totals N": per-seed totals over all draws >= 55 for N seeds (for checking).
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <cmath>
#include <vector>
typedef uint32_t u32; typedef uint64_t u64;
#define NM 17
#ifndef PF_BITS
#define PF_BITS 19
#endif
#ifndef P4_BITS
#define P4_BITS 0
#endif
#define P4W (P4_BITS?(1<<P4_BITS)/32:0)
#define HALF 19            /* turns of 55 draws in half a window */
__constant__ int c_mark[NM];
struct Hit{u32 seed;int m,val,win;};
__device__ __forceinline__ u32 inpf(const u32*spf,u32 k){u32 h1=k&((1u<<PF_BITS)-1),h2=(k*0x85EBCA77u)>>(32-PF_BITS);return (spf[h1>>5]>>(h1&31))&(spf[h2>>5]>>(h2&31))&1u;}
__device__ __forceinline__ int gbit(const u32*b,u32 k){return (__ldg(b+(k>>5))>>(k&31))&1;}
#define GETB(arr,slot) ((arr[(slot)>>2]>>(8*((slot)&3)))&0xFFu)
#define SETB(arr,slot,val) arr[(slot)>>2]=(arr[(slot)>>2]&~(0xFFu<<(8*((slot)&3))))|((u32)(val)<<(8*((slot)&3)))
#define MOD55(x) (((x)%55+55)%55)
template<int W> __global__ void __launch_bounds__(128) run(u64 first,u32 count,int tick,int D,const u32*__restrict__ K5,const u32*__restrict__ PF,
   const u32*__restrict__ TW,const u32*__restrict__ DG,Hit*hits,u32*nh,u32 maxh,u32*hist,int*best,int*tot){
 extern __shared__ u32 spf[]; u32*sdg=spf;
 if(W==0)for(int i=threadIdx.x;i<(1<<PF_BITS)/32+P4W;i+=blockDim.x)spf[i]=PF[i];
 const u32*sp4=spf+(1<<PF_BITS)/32;
 if(W==1)for(int i=threadIdx.x;i<2048;i+=blockDim.x)sdg[i]=PF[(1<<PF_BITS)/32+P4W+i];
 __syncthreads();
 u64 id=(u64)blockIdx.x*blockDim.x+threadIdx.x; if(id>=count)return;
 u64 q=first+id; u32 seed=tick?(u32)(q*125/8):(u32)q;
 const int MB=2147483647; int a[56]; {int s=(int)seed; int sub=s<0?-s:s; if(s==(int)0x80000000)sub=MB;
 int mj=161803398-sub,mk=1; a[55]=mj;
 #pragma unroll
 for(int i=1;i<55;i++){int ii=(21*i)%55;a[ii]=mk;mk=mj-mk;if(mk<0)mk+=MB;mj=a[ii];}
 #pragma unroll
 for(int k=1;k<5;k++){
  #pragma unroll
  for(int i=1;i<56;i++){a[i]-=a[1+(i+30)%55];if(a[i]<0)a[i]+=MB;}}}
 u32 Lp[14],Gp[14];
 #pragma unroll
 for(int i=0;i<14;i++){Lp[i]=0;Gp[i]=0;}
 int cur[NM],prev[NM],bst[NM],bw[9];
 #pragma unroll
 for(int m=0;m<NM;m++){cur[m]=prev[m]=bst[m]=0;} 
 #pragma unroll
 for(int m=0;m<9;m++)bw[m]=0;
 const u32 MASK=(1u<<PF_BITS)-1;
 int turns=D/55;
 for(int T=0;T<turns;T++){
  const bool on=T>0;
  #pragma unroll
  for(int j=0;j<55;j++){
   const int ip=j+1, iq=(j+21)%55+1;            // draw t = 55T+j uses a[ip]-a[iq]
   int r=a[ip]-a[iq]; if(r==MB)r--; if(r<0)r+=MB; a[ip]=r;
   u32 l=(u32)(((u64)r*37)>>31), dg=(u32)(((u64)r*10)>>31), ti=(u32)(((u64)r*1000000)>>31);
   SETB(Lp,j,l); SETB(Gp,j,dg);
   if(on){
    if(W==1)cur[8]+=gbit(TW,ti);
    if(W==0){
    // letters, one lost video allowed between neighbours: a tree from the newest draw backwards
    #pragma unroll
    for(int st=1;st<=4;st++){
     #pragma unroll
     for(int g3=1;g3<=2;g3++){const int p3=MOD55(j-st*g3); u32 k3=l+GETB(Lp,p3)*37u;
      #pragma unroll
      for(int g2=1;g2<=2;g2++){const int p2=MOD55(p3-st*g2); u32 k2=k3+GETB(Lp,p2)*1369u;
       #pragma unroll
       for(int g1=1;g1<=2;g1++){const int p1=MOD55(p2-st*g1); u32 k1=k2+GETB(Lp,p1)*50653u;
        if(P4_BITS){u32 h4=(k1*0x9E3779B1u)>>(32-(P4_BITS?P4_BITS:1)); if(!((sp4[h4>>5]>>(h4&31))&1)) continue;}
        #pragma unroll
        for(int g0=1;g0<=2;g0++){const int p0=MOD55(p1-st*g0); u32 k=k1+GETB(Lp,p0)*1874161u;
         if(inpf(spf,k)) cur[st-1]+=gbit(K5,k);}}}}}
    #pragma unroll
    for(int st=5;st<=8;st++){u32 k=l+GETB(Lp,MOD55(j-st))*37u+GETB(Lp,MOD55(j-2*st))*1369u+GETB(Lp,MOD55(j-3*st))*50653u+GETB(Lp,MOD55(j-4*st))*1874161u;
     if(inpf(spf,k)) cur[st-1]+=gbit(K5,k);}
    }
    if(W==1){
    #pragma unroll
    for(int st=1;st<=8;st++){u32 k=dg,p=10;
     #pragma unroll
     for(int d=1;d<=6;d++){k+=GETB(Gp,MOD55(j-d*st))*p;p*=10;}
     u32 h=k&0xFFFF; if((sdg[h>>5]>>(h&31))&1) cur[8+st]+=gbit(DG,k);}}
   }
  }
  if(T%HALF==HALF-1){
   #pragma unroll
   for(int m=(W?8:0);m<(W?NM:8);m++){int w=cur[m]+prev[m];if(w>bst[m]){bst[m]=w;if(m<9)bw[m]=T/HALF;}if(tot)tot[id*NM+m]+=cur[m];prev[m]=cur[m];cur[m]=0;}}
 }
 if(tot){
  #pragma unroll
  for(int m=(W?8:0);m<(W?NM:8);m++)tot[id*NM+m]+=cur[m];}
 #pragma unroll
 for(int m=(W?8:0);m<(W?NM:8);m++){int v=bst[m]>1023?1023:bst[m]; atomicAdd(hist+m*1024+v,1); atomicMax(best+m,bst[m]);
  if(bst[m]>=c_mark[m]){u32 i=atomicAdd(nh,1); if(i<maxh){hits[i].seed=seed;hits[i].m=m;hits[i].val=bst[m];hits[i].win=m<9?bw[m]:-1;}}}
}
#define CK(x) do{cudaError_t e=(x);if(e){fprintf(stderr,"cuda %s line %d\n",cudaGetErrorString(e),__LINE__);exit(1);}}while(0)
int main(int c,char**v){
 std::vector<int> se,le,ti; {FILE*f=fopen(v[1],"r");int a,b,d;while(fscanf(f,"%d %d %d",&a,&b,&d)==3){se.push_back(a);le.push_back(b);ti.push_back(d);}fclose(f);}
 int n=se.size(); const u32 P5=69343957;
 int totals=0; int argo=7; if(c>7&&!strcmp(v[7],"totals")){totals=atoi(v[8]);argo=9;}
 if(c>argo){const char*EL="0123456789ABCDEFGHIJKLMNOP*QRSTUVWXYZ";int map[37];for(int x=0;x<37;x++){const char*p=strchr(v[argo],EL[x]);if(!p||strlen(v[argo])!=37){fprintf(stderr,"bad order\n");exit(3);}map[x]=p-v[argo];}
  for(auto&x:le)if(x<37)x=map[x];}
 std::vector<u32> K5(P5/32+2,0),PF((1<<PF_BITS)/32,0),TW(1000000/32+2,0),DG(10000000/32+2,0);
 for(int i=0;i+5<=n;i++){u32 k=0;int ok=1,big=0;for(int j=0;j<5;j++){if(le[i+j]>36||se[i+j]!=se[i]){ok=0;break;}k=k*37+le[i+j];big+=le[i+j]>9;}
  if(ok&&big){K5[k>>5]|=1u<<(k&31);u32 h=k&((1u<<PF_BITS)-1);PF[h>>5]|=1u<<(h&31);h=(k*0x85EBCA77u)>>(32-PF_BITS);PF[h>>5]|=1u<<(h&31);
   if(P4_BITS){PF.resize((1<<PF_BITS)/32+P4W,0);u32 k4=k%1874161u,h4=(k4*0x9E3779B1u)>>(32-(P4_BITS?P4_BITS:1));PF[(1<<PF_BITS)/32+(h4>>5)]|=1u<<(h4&31);}}}
 for(int i=0;i<n;i++)for(int d=-1;d<=1;d++){int x=ti[i]+d;if(x>=0&&x<1000000)TW[x>>5]|=1u<<(x&31);}
 for(int i=0;i+7<=n;i++){u32 k=0;int ok=1;for(int j=0;j<7;j++){if(se[i+j]!=17||le[i+j]>9){ok=0;break;}k=k*10+le[i+j];}if(ok)DG[k>>5]|=1u<<(k&31);}
 PF.resize((1<<PF_BITS)/32+P4W+2048,0); for(u32 w=0;w<DG.size();w++)if(DG[w])for(int b=0;b<32;b++)if(DG[w]>>b&1){u32 h=(w*32+b)&0xFFFF;PF[(1<<PF_BITS)/32+P4W+(h>>5)]|=1u<<(h&31);}
 u64 first=strtoull(v[2],0,0),cnt=strtoull(v[3],0,0);int D=atoi(v[4]),tick=!strcmp(v[5],"tick");
 int mark[NM];for(int m=0;m<NM;m++)mark[m]=1<<30;
 if(strcmp(v[6],"calib")){FILE*f=fopen(v[6],"r");for(int m=0;m<NM;m++)if(fscanf(f,"%d",mark+m)!=1)exit(2);fclose(f);}
 CK(cudaMemcpyToSymbol(c_mark,mark,sizeof mark));
 u32*dK,*dP,*dT,*dD,*dn,*dh;int*db,*dt=0;Hit*dH;u32 maxh=1<<20;
 CK(cudaMalloc(&dK,K5.size()*4));CK(cudaMalloc(&dP,PF.size()*4));CK(cudaMalloc(&dT,TW.size()*4));CK(cudaMalloc(&dD,DG.size()*4));
 CK(cudaMalloc(&dn,4));CK(cudaMalloc(&dh,NM*1024*4));CK(cudaMalloc(&db,NM*4));CK(cudaMalloc(&dH,maxh*sizeof(Hit)));
 if(totals){CK(cudaMalloc(&dt,(size_t)totals*NM*4));CK(cudaMemset(dt,0,(size_t)totals*NM*4));cnt=totals;}
 CK(cudaMemcpy(dK,K5.data(),K5.size()*4,cudaMemcpyHostToDevice));CK(cudaMemcpy(dP,PF.data(),PF.size()*4,cudaMemcpyHostToDevice));
 CK(cudaMemcpy(dT,TW.data(),TW.size()*4,cudaMemcpyHostToDevice));CK(cudaMemcpy(dD,DG.data(),DG.size()*4,cudaMemcpyHostToDevice));
 CK(cudaMemset(dn,0,4));CK(cudaMemset(dh,0,NM*1024*4));CK(cudaMemset(db,0,NM*4));
 int shm=(1<<PF_BITS)/8+P4W*4; CK(cudaFuncSetAttribute(run<0>,cudaFuncAttributeMaxDynamicSharedMemorySize,shm)); 
 cudaEvent_t e0,e1;cudaEventCreate(&e0);cudaEventCreate(&e1);cudaEventRecord(e0);
 const u64 CH=1<<22;
 for(u64 o=0;o<cnt;o+=CH){u32 k=(u32)((cnt-o)<CH?(cnt-o):CH);run<0><<<(k+127)/128,128,shm>>>(first+o,k,tick,D,dK,dP,dT,dD,dH,dn,maxh,dh,db,dt?dt+o*NM:0);run<1><<<(k+127)/128,128,8192>>>(first+o,k,tick,D,dK,dP,dT,dD,dH,dn,maxh,dh,db,dt?dt+o*NM:0);CK(cudaGetLastError());}
 CK(cudaDeviceSynchronize());cudaEventRecord(e1);cudaEventSynchronize(e1);float ms;cudaEventElapsedTime(&ms,e0,e1);
 if(totals){std::vector<int> t((size_t)totals*NM);CK(cudaMemcpy(t.data(),dt,t.size()*4,cudaMemcpyDeviceToHost));
  for(int i=0;i<totals;i++){printf("%llu",(unsigned long long)(tick?(u32)((first+i)*125/8):(u32)(first+i)));for(int m=0;m<NM;m++)printf(" %d",t[(size_t)i*NM+m]);puts("");}return 0;}
 u32 nh;std::vector<u32> hist(NM*1024);int best[NM];CK(cudaMemcpy(&nh,dn,4,cudaMemcpyDeviceToHost));CK(cudaMemcpy(hist.data(),dh,NM*1024*4,cudaMemcpyDeviceToHost));CK(cudaMemcpy(best,db,NM*4,cudaMemcpyDeviceToHost));
 std::vector<Hit> H(nh<maxh?nh:maxh);if(H.size())CK(cudaMemcpy(H.data(),dH,H.size()*sizeof(Hit),cudaMemcpyDeviceToHost));
 const char*nm[NM]={"let s1 gap","let s2 gap","let s3 gap","let s4 gap","let s5","let s6","let s7","let s8","titles","dig s1","dig s2","dig s3","dig s4","dig s5","dig s6","dig s7","dig s8"};
 printf("# %s seeds %llu+%llu, %d draws, %.1f s, %u over the marks (fast)\n",tick?"clock-step":"raw",(unsigned long long)first,(unsigned long long)cnt,D,ms/1000,nh);
 for(int m=0;m<NM;m++){double s1=0,s2=0,N=0;for(int x=0;x<1024;x++){double h=hist[m*1024+x];N+=h;s1+=h*x;s2+=h*x*x;}double mu=s1/N;
  double cum=0;int q6=-1,q7=-1;for(int x=1023;x>=0;x--){cum+=hist[m*1024+x];if(q7<0&&cum>=N*1e-7)q7=x;if(q6<0&&cum>=N*1e-6)q6=x;}
  printf("#  %-11s mean %.1f sd %.1f best %d  1e-6: %d 1e-7: %d\n",nm[m],mu,sqrt(s2/N-mu*mu),best[m],q6,q7);}
 for(auto&h:H)printf("HIT seed %u %s %d window %d\n",h.seed,nm[h.m],h.val,h.win);
}
