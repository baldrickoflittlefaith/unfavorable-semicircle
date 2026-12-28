// Generators whose state is one number run through every state in one cycle.  Each thread walks one stretch of B draws of the
// cycle (plus one window), so all threads together see every possible stream from every possible start.
// Counts per window of 2 x 1024 draws, best window per thread:
//   letters, file = output % 37 (map A) or output scaled to 37 (map B); steps 1-4 with one lost video allowed, 5-8 without loss
//   titles (generators with 24 bits or more): output scaled to 1,000,000 (and minstd: output % 1,000,000), +-1
// usage: lcg real.txt GEN B marks|calib [ORDER]     GEN: msvc ansi borland delphi minstd minstd48271 vb6
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <cmath>
#include <vector>
typedef uint32_t u32; typedef uint64_t u64;
#define PF_BITS 18
#define NM 18   /* 0-7 map A, 8-15 map B, 16 titles, 17 titles % */
__constant__ int c_mark[NM];
struct Hit{u64 start;int m,val,win;};
__device__ __forceinline__ int gbit(const u32*b,u32 k){return (__ldg(b+(k>>5))>>(k&31))&1;}
__device__ __forceinline__ u32 inpf(const u32*spf,u32 k){u32 h1=k&((1u<<PF_BITS)-1),h2=(k*0x85EBCA77u)>>(32-PF_BITS);return (spf[h1>>5]>>(h1&31))&(spf[h2>>5]>>(h2&31))&1u;}
#define GETB(arr,slot) ((arr[(slot)>>2]>>(8*((slot)&3)))&0xFFu)
#define SETB(arr,slot,val) arr[(slot)>>2]=(arr[(slot)>>2]&~(0xFFu<<(8*((slot)&3))))|((u32)(val)<<(8*((slot)&3)))
#define MOD64(x) ((x)&63)
template<int G> struct Gen;
// state, step, letters A/B, title (or -1)
template<> struct Gen<0>{ static __device__ u32 nx(u32 s){return s*214013u+2531011u;} static __device__ u32 out(u32 s){return (s>>16)&0x7FFF;}
 static __device__ u32 la(u32 s){return out(s)%37;} static __device__ u32 lb(u32 s){return out(s)*37>>15;} static __device__ int t1(u32){return -1;} static __device__ int t2(u32){return -1;} };
template<> struct Gen<1>{ static __device__ u32 nx(u32 s){return s*1103515245u+12345u;} static __device__ u32 out(u32 s){return (s>>16)&0x7FFF;}
 static __device__ u32 la(u32 s){return out(s)%37;} static __device__ u32 lb(u32 s){return out(s)*37>>15;} static __device__ int t1(u32){return -1;} static __device__ int t2(u32){return -1;} };
template<> struct Gen<2>{ static __device__ u32 nx(u32 s){return s*22695477u+1u;} static __device__ u32 out(u32 s){return (s>>16)&0x7FFF;}
 static __device__ u32 la(u32 s){return out(s)%37;} static __device__ u32 lb(u32 s){return out(s)*37>>15;} static __device__ int t1(u32){return -1;} static __device__ int t2(u32){return -1;} };
template<> struct Gen<3>{ static __device__ u32 nx(u32 s){return s*134775813u+1u;}
 static __device__ u32 la(u32 s){return (s>>16)%37;} static __device__ u32 lb(u32 s){return (u32)(((u64)s*37)>>32);} static __device__ int t1(u32 s){return (int)(((u64)s*1000000)>>32);} static __device__ int t2(u32){return -1;} };
template<> struct Gen<4>{ static __device__ u32 nx(u32 s){return (u32)((u64)s*16807%2147483647u);}
 static __device__ u32 la(u32 s){return s%37;} static __device__ u32 lb(u32 s){return (u32)((u64)s*37/2147483647u);} static __device__ int t1(u32 s){return (int)((u64)s*1000000/2147483647u);} static __device__ int t2(u32 s){return s%1000000;} };
template<> struct Gen<5>{ static __device__ u32 nx(u32 s){return (u32)((u64)s*48271%2147483647u);}
 static __device__ u32 la(u32 s){return s%37;} static __device__ u32 lb(u32 s){return (u32)((u64)s*37/2147483647u);} static __device__ int t1(u32 s){return (int)((u64)s*1000000/2147483647u);} static __device__ int t2(u32 s){return s%1000000;} };
template<> struct Gen<6>{ static __device__ u32 nx(u32 s){return (s*0x43FD43FDu+0xC39EC3u)&0xFFFFFFu;}
 static __device__ u32 la(u32 s){return s%37;} static __device__ u32 lb(u32 s){return (s*37u)>>24;} static __device__ int t1(u32 s){return (int)(((u64)s*1000000)>>24);} static __device__ int t2(u32){return -1;} };
// jump ahead n steps: affine maps compose (multiplicative generators have c = 0, modulus M)
struct Aff{u64 a,c;};
__host__ __device__ Aff comp(Aff f,Aff g,u64 mod){ /* g after f */ return Aff{(g.a*f.a)%mod,(g.a*f.c+g.c)%mod}; }
template<int G> __global__ void __launch_bounds__(128) run(u64 first,u32 count,u32 B,Aff stepB,u64 mod,u64 x0,const u32*__restrict__ K5,const u32*__restrict__ PF,
   const u32*__restrict__ TW,Hit*hits,u32*nh,u32 maxh,u32*hist,int*best){
 extern __shared__ u32 spf[];
 for(int i=threadIdx.x;i<(1<<PF_BITS)/32;i+=blockDim.x)spf[i]=PF[i];
 __syncthreads();
 u64 id=(u64)blockIdx.x*blockDim.x+threadIdx.x; if(id>=count)return; u64 blk=first+id;
 // state at draw blk*B: apply stepB blk times by squaring
 Aff r{1,0},p=stepB; u64 n=blk; while(n){if(n&1)r=comp(r,p,mod);p=comp(p,p,mod);n>>=1;}
 u32 s=(u32)((r.a*x0+r.c)%mod);
 u32 LA[16],LB[16]; for(int i=0;i<16;i++){LA[i]=0;LB[i]=0;}
 int cur[NM],prev[NM],bst[NM],bw[NM]; for(int m=0;m<NM;m++){cur[m]=prev[m]=bst[m]=bw[m]=0;}
 const int turns=(B+2048)/64;
 for(int T=0;T<turns;T++){
  #pragma unroll
  for(int j=0;j<64;j++){
   s=Gen<G>::nx(s);
   u32 la=Gen<G>::la(s), lb=Gen<G>::lb(s); SETB(LA,j,la); SETB(LB,j,lb);
   int t1=Gen<G>::t1(s),t2=Gen<G>::t2(s); if(t1>=0)cur[16]+=gbit(TW,t1); if(t2>=0)cur[17]+=gbit(TW,t2);
   if(T>0){
    #pragma unroll
    for(int mp=0;mp<2;mp++){ const u32*L=mp?LB:LA; u32 l=mp?lb:la;
     #pragma unroll
     for(int st=1;st<=4;st++){
      #pragma unroll
      for(int g3=1;g3<=2;g3++){const int p3=MOD64(j-st*g3); u32 k3=l+GETB(L,p3)*37u;
       #pragma unroll
       for(int g2=1;g2<=2;g2++){const int p2=MOD64(p3-st*g2); u32 k2=k3+GETB(L,p2)*1369u;
        #pragma unroll
        for(int g1=1;g1<=2;g1++){const int p1=MOD64(p2-st*g1); u32 k1=k2+GETB(L,p1)*50653u;
         #pragma unroll
         for(int g0=1;g0<=2;g0++){const int p0=MOD64(p1-st*g0); u32 k=k1+GETB(L,p0)*1874161u; if(inpf(spf,k)) cur[mp*8+st-1]+=gbit(K5,k);}}}}}
     #pragma unroll
     for(int st=5;st<=8;st++){u32 k=l+GETB(L,MOD64(j-st))*37u+GETB(L,MOD64(j-2*st))*1369u+GETB(L,MOD64(j-3*st))*50653u+GETB(L,MOD64(j-4*st))*1874161u;
      if(inpf(spf,k)) cur[mp*8+st-1]+=gbit(K5,k);}}
   }
  }
  if((T&15)==15){for(int m=0;m<NM;m++){int w=cur[m]+prev[m];if(w>bst[m]){bst[m]=w;bw[m]=T>>4;}prev[m]=cur[m];cur[m]=0;}}
 }
 for(int m=0;m<NM;m++){int v=bst[m]>1023?1023:bst[m]; atomicAdd(hist+m*1024+v,1); atomicMax(best+m,bst[m]);
  if(bst[m]>=c_mark[m]){u32 i=atomicAdd(nh,1); if(i<maxh){hits[i].start=blk*B;hits[i].m=m;hits[i].val=bst[m];hits[i].win=bw[m];}}}
}
#define CK(x) do{cudaError_t e=(x);if(e){fprintf(stderr,"cuda %s line %d\n",cudaGetErrorString(e),__LINE__);exit(1);}}while(0)
template<int G> void launch(u64 nblk,u32 B,Aff sB,u64 mod,u64 x0,u32*dK,u32*dP,u32*dT,Hit*dH,u32*dn,u32 maxh,u32*dh,int*db){
 int shm=(1<<PF_BITS)/8; CK(cudaFuncSetAttribute(run<G>,cudaFuncAttributeMaxDynamicSharedMemorySize,shm));
 const u64 CH=1<<20; for(u64 o=0;o<nblk;o+=CH){u32 k=(u32)((nblk-o)<CH?(nblk-o):CH);run<G><<<(k+127)/128,128,shm>>>(o,k,B,sB,mod,x0,dK,dP,dT,dH,dn,maxh,dh,db);CK(cudaGetLastError());}}
int main(int c,char**v){
 std::vector<int> se,le,ti; {FILE*f=fopen(v[1],"r");int a,b,d;while(fscanf(f,"%d %d %d",&a,&b,&d)==3){se.push_back(a);le.push_back(b);ti.push_back(d);}fclose(f);}
 int n=se.size(); const u32 P5=69343957;
 if(c>5){const char*EL="0123456789ABCDEFGHIJKLMNOP*QRSTUVWXYZ";int map[37];for(int x=0;x<37;x++){const char*p=strchr(v[5],EL[x]);if(!p||strlen(v[5])!=37)exit(3);map[x]=p-v[5];}for(auto&x:le)if(x<37)x=map[x];}
 std::vector<u32> K5(P5/32+2,0),PF((1<<PF_BITS)/32,0),TW(1000000/32+2,0);
 for(int i=0;i+5<=n;i++){u32 k=0;int ok=1,big=0;for(int j=0;j<5;j++){if(le[i+j]>36||se[i+j]!=se[i]){ok=0;break;}k=k*37+le[i+j];big+=le[i+j]>9;}
  if(ok&&big){K5[k>>5]|=1u<<(k&31);u32 h=k&((1u<<PF_BITS)-1);PF[h>>5]|=1u<<(h&31);h=(k*0x85EBCA77u)>>(32-PF_BITS);PF[h>>5]|=1u<<(h&31);}}
 for(int i=0;i<n;i++)for(int d=-1;d<=1;d++){int x=ti[i]+d;if(x>=0&&x<1000000)TW[x>>5]|=1u<<(x&31);}
 const char*names[]={"msvc","ansi","borland","delphi","minstd","minstd48271","vb6"}; int g=-1; for(int i=0;i<7;i++)if(!strcmp(v[2],names[i]))g=i; if(g<0)exit(4);
 u64 A[]={214013,1103515245,22695477,134775813,16807,48271,0x43FD43FD},C[]={2531011,12345,1,1,0,0,0xC39EC3},MOD[]={1ull<<32,1ull<<32,1ull<<32,1ull<<32,2147483647,2147483647,1ull<<24};
 u64 period=g==4||g==5?2147483646ull:MOD[g]; u64 x0=g==4||g==5?1:0;
 u32 B=atoi(v[3]); u64 nblk=(period+B-1)/B;
 Aff one{A[g],C[g]},sB{1,0}; for(u32 i=0;i<B;i++)sB=comp(sB,one,MOD[g]);
 int mark[NM];for(int m=0;m<NM;m++)mark[m]=1<<30; if(strcmp(v[4],"calib")){FILE*f=fopen(v[4],"r");for(int m=0;m<NM;m++)if(fscanf(f,"%d",mark+m)!=1)exit(2);fclose(f);}
 CK(cudaMemcpyToSymbol(c_mark,mark,sizeof mark));
 u32*dK,*dP,*dT,*dn,*dh;int*db;Hit*dH;u32 maxh=1<<20;
 CK(cudaMalloc(&dK,K5.size()*4));CK(cudaMalloc(&dP,PF.size()*4));CK(cudaMalloc(&dT,TW.size()*4));CK(cudaMalloc(&dn,4));CK(cudaMalloc(&dh,NM*1024*4));CK(cudaMalloc(&db,NM*4));CK(cudaMalloc(&dH,maxh*sizeof(Hit)));
 CK(cudaMemcpy(dK,K5.data(),K5.size()*4,cudaMemcpyHostToDevice));CK(cudaMemcpy(dP,PF.data(),PF.size()*4,cudaMemcpyHostToDevice));CK(cudaMemcpy(dT,TW.data(),TW.size()*4,cudaMemcpyHostToDevice));
 CK(cudaMemset(dn,0,4));CK(cudaMemset(dh,0,NM*1024*4));CK(cudaMemset(db,0,NM*4));
 cudaEvent_t e0,e1;cudaEventCreate(&e0);cudaEventCreate(&e1);cudaEventRecord(e0);
 switch(g){case 0:launch<0>(nblk,B,sB,MOD[g],x0,dK,dP,dT,dH,dn,maxh,dh,db);break;case 1:launch<1>(nblk,B,sB,MOD[g],x0,dK,dP,dT,dH,dn,maxh,dh,db);break;
  case 2:launch<2>(nblk,B,sB,MOD[g],x0,dK,dP,dT,dH,dn,maxh,dh,db);break;case 3:launch<3>(nblk,B,sB,MOD[g],x0,dK,dP,dT,dH,dn,maxh,dh,db);break;
  case 4:launch<4>(nblk,B,sB,MOD[g],x0,dK,dP,dT,dH,dn,maxh,dh,db);break;case 5:launch<5>(nblk,B,sB,MOD[g],x0,dK,dP,dT,dH,dn,maxh,dh,db);break;
  case 6:launch<6>(nblk,B,sB,MOD[g],x0,dK,dP,dT,dH,dn,maxh,dh,db);break;}
 CK(cudaDeviceSynchronize());cudaEventRecord(e1);cudaEventSynchronize(e1);float ms;cudaEventElapsedTime(&ms,e0,e1);
 u32 nh;std::vector<u32> hist(NM*1024);int best[NM];CK(cudaMemcpy(&nh,dn,4,cudaMemcpyDeviceToHost));CK(cudaMemcpy(hist.data(),dh,NM*1024*4,cudaMemcpyDeviceToHost));CK(cudaMemcpy(best,db,NM*4,cudaMemcpyDeviceToHost));
 std::vector<Hit> H(nh<maxh?nh:maxh);if(H.size())CK(cudaMemcpy(H.data(),dH,H.size()*sizeof(Hit),cudaMemcpyDeviceToHost));
 printf("# %s: whole cycle of %llu states in %llu stretches of %u, %.1f s, %u over the marks\n",names[g],(unsigned long long)period,(unsigned long long)nblk,B,ms/1000,nh);
 const char*mn[]={"A gap s1","A gap s2","A gap s3","A gap s4","A s5","A s6","A s7","A s8","B gap s1","B gap s2","B gap s3","B gap s4","B s5","B s6","B s7","B s8","titles","titles %"};
 for(int m=0;m<NM;m++){double s1=0,s2=0,N=0;for(int x=0;x<1024;x++){double h=hist[m*1024+x];N+=h;s1+=h*x;s2+=h*x*x;}double mu=s1/N;printf("#  %-9s mean %.1f sd %.1f best %d\n",mn[m],mu,sqrt(s2/N-mu*mu),best[m]);}
 for(auto&h:H)printf("HIT stretch from draw %llu %s %d window %d\n",(unsigned long long)h.start,mn[h.m],h.val,h.win);
}
