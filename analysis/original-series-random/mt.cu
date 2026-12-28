// Mersenne Twister and glibc rand() with every seed in a range.  One thread per seed; letters as in lcg.cu.
// KIND: 0 mt19937(seed) out%37   1 mt19937(seed) uniform_int_distribution<int>(0,36) of libstdc++ (out/116080197, rejection)
//       2 Python 3 random.seed(n), randrange(37)  (init_by_array([n]); getrandbits(6) = out>>26, again if >= 37)
//       3 Python 2 random.seed(n), int(random()*37)  (init_by_array([n]); random() from two outputs)
//       4 glibc srand(n), rand()%37   5 glibc srand(n), rand()*37/2^31
// usage: mt real.txt KIND FIRST COUNT DRAWS marks|calib [gaps]     (gaps: steps 1-4 with one lost video allowed; otherwise exact runs, steps 1-8)
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <cmath>
#include <vector>
typedef uint32_t u32; typedef uint64_t u64;
#define PF_BITS 18
#define NM 8
__constant__ int c_mark[NM];
struct Hit{u32 seed;int m,val,win;};
__device__ __forceinline__ int gbit(const u32*b,u32 k){return (__ldg(b+(k>>5))>>(k&31))&1;}
__device__ __forceinline__ u32 inpf(const u32*spf,u32 k){u32 h1=k&((1u<<PF_BITS)-1),h2=(k*0x85EBCA77u)>>(32-PF_BITS);return (spf[h1>>5]>>(h1&31))&(spf[h2>>5]>>(h2&31))&1u;}
#define GETB(arr,slot) ((arr[(slot)>>2]>>(8*((slot)&3)))&0xFFu)
#define SETB(arr,slot,val) arr[(slot)>>2]=(arr[(slot)>>2]&~(0xFFu<<(8*((slot)&3))))|((u32)(val)<<(8*((slot)&3)))
#define MOD64(x) ((x)&63)
struct MT{u32 s[624];int i;
 __device__ void twist(){for(int k=0;k<624;k++){u32 y=(s[k]&0x80000000u)|(s[k+1<624?k+1:0]&0x7fffffffu);s[k]=s[k+397<624?k+397:k+397-624]^(y>>1)^((y&1)?0x9908b0dfu:0);}i=0;}
 __device__ void init(u32 x){s[0]=x;for(int k=1;k<624;k++)s[k]=1812433253u*(s[k-1]^(s[k-1]>>30))+k;i=624;}
 __device__ void byarray(u32 key){init(19650218u);int a=1,b=0;for(int k=624;k;k--){s[a]=(s[a]^((s[a-1]^(s[a-1]>>30))*1664525u))+key+b;a++;b++;if(a>=624){s[0]=s[623];a=1;}if(b>=1)b=0;}
  for(int k=623;k;k--){s[a]=(s[a]^((s[a-1]^(s[a-1]>>30))*1566083941u))-a;a++;if(a>=624){s[0]=s[623];a=1;}}s[0]=0x80000000u;i=624;}
 __device__ u32 next(){if(i>=624)twist();u32 y=s[i++];y^=y>>11;y^=(y<<7)&0x9d2c5680u;y^=(y<<15)&0xefc60000u;y^=y>>18;return y;}};
struct GL{int32_t r[31];int f,b; __device__ void init(u32 seed){if(seed==0)seed=1;r[0]=seed;for(int k=1;k<31;k++){int32_t hi=r[k-1]/127773,lo=r[k-1]%127773;int32_t w=16807*lo-2836*hi;if(w<0)w+=2147483647;r[k]=w;}f=3;b=0;for(int k=0;k<310;k++)next();}
 __device__ u32 next(){r[f]+=r[b];u32 res=((u32)r[f])>>1;if(++f>=31)f=0;if(++b>=31)b=0;return res;}};
template<int K> __global__ void __launch_bounds__(128) run(u64 first,u32 count,int D,int gaps,const u32*__restrict__ K5,const u32*__restrict__ PF,Hit*hits,u32*nh,u32 maxh,u32*hist,int*best){
 extern __shared__ u32 spf[];
 for(int i=threadIdx.x;i<(1<<PF_BITS)/32;i+=blockDim.x)spf[i]=PF[i];
 __syncthreads();
 u64 id=(u64)blockIdx.x*blockDim.x+threadIdx.x; if(id>=count)return; u32 seed=(u32)(first+id);
 MT m; GL g; if(K<=1)m.init(seed); else if(K<=3)m.byarray(seed); else g.init(seed);
 u32 L[16]; for(int i=0;i<16;i++)L[i]=0; int cur[NM],prev[NM],bst[NM],bw[NM]; for(int i=0;i<NM;i++){cur[i]=prev[i]=bst[i]=bw[i]=0;}
 for(int T=0;T<D/64;T++){
  u32 buf[64];
  for(int j=0;j<64;j++){u32 l;
   if(K==0)l=m.next()%37; else if(K==1){u32 o;do o=m.next(); while(o>=4294967289u); l=o/116080197u;}
   else if(K==2){u32 o;do o=m.next()>>26; while(o>=37); l=o;}
   else if(K==3){u32 a=m.next()>>5,b=m.next()>>6;u64 x=((u64)a<<26)|b;l=(u32)((x*37)>>53);}
   else if(K==4)l=g.next()%37; else l=(u32)(((u64)g.next()*37)>>31);
   buf[j]=l;}
  #pragma unroll
  for(int j=0;j<64;j++){
   u32 l=buf[j];
   SETB(L,j,l);
   if(T>0){
    if(gaps){
     #pragma unroll
     for(int st=1;st<=4;st++){
      #pragma unroll
      for(int g3=1;g3<=2;g3++){const int p3=MOD64(j-st*g3); u32 k3=l+GETB(L,p3)*37u;
       #pragma unroll
       for(int g2=1;g2<=2;g2++){const int p2=MOD64(p3-st*g2); u32 k2=k3+GETB(L,p2)*1369u;
        #pragma unroll
        for(int g1=1;g1<=2;g1++){const int p1=MOD64(p2-st*g1); u32 k1=k2+GETB(L,p1)*50653u;
         #pragma unroll
         for(int g0=1;g0<=2;g0++){const int p0=MOD64(p1-st*g0); u32 k=k1+GETB(L,p0)*1874161u; if(inpf(spf,k)) cur[st-1]+=gbit(K5,k);}}}}}
     #pragma unroll
     for(int st=5;st<=8;st++){u32 k=l+GETB(L,MOD64(j-st))*37u+GETB(L,MOD64(j-2*st))*1369u+GETB(L,MOD64(j-3*st))*50653u+GETB(L,MOD64(j-4*st))*1874161u; if(inpf(spf,k)) cur[st-1]+=gbit(K5,k);}
    } else {
     #pragma unroll
     for(int st=1;st<=8;st++){u32 k=l+GETB(L,MOD64(j-st))*37u+GETB(L,MOD64(j-2*st))*1369u+GETB(L,MOD64(j-3*st))*50653u+GETB(L,MOD64(j-4*st))*1874161u; if(inpf(spf,k)) cur[st-1]+=gbit(K5,k);}
    }
   }
  }
  if((T&15)==15){for(int i=0;i<NM;i++){int w=cur[i]+prev[i];if(w>bst[i]){bst[i]=w;bw[i]=T>>4;}prev[i]=cur[i];cur[i]=0;}}
 }
 for(int i=0;i<NM;i++){int w=cur[i]+prev[i];if(w>bst[i]){bst[i]=w;bw[i]=D/1024;}}
 for(int i=0;i<NM;i++){int v=bst[i]>1023?1023:bst[i]; atomicAdd(hist+i*1024+v,1); atomicMax(best+i,bst[i]);
  if(bst[i]>=c_mark[i]){u32 q=atomicAdd(nh,1); if(q<maxh){hits[q].seed=seed;hits[q].m=i;hits[q].val=bst[i];hits[q].win=bw[i];}}}
}
#define CK(x) do{cudaError_t e=(x);if(e){fprintf(stderr,"cuda %s line %d\n",cudaGetErrorString(e),__LINE__);exit(1);}}while(0)
template<int K> void launch(u64 first,u64 cnt,int D,int gaps,u32*dK,u32*dP,Hit*dH,u32*dn,u32 maxh,u32*dh,int*db){
 int shm=(1<<PF_BITS)/8; CK(cudaFuncSetAttribute(run<K>,cudaFuncAttributeMaxDynamicSharedMemorySize,shm));
 const u64 CH=1<<22; for(u64 o=0;o<cnt;o+=CH){u32 k=(u32)((cnt-o)<CH?(cnt-o):CH);run<K><<<(k+127)/128,128,shm>>>(first+o,k,D,gaps,dK,dP,dH,dn,maxh,dh,db);CK(cudaGetLastError());}}
int main(int c,char**v){
 std::vector<int> se,le,ti; {FILE*f=fopen(v[1],"r");int a,b,d;while(fscanf(f,"%d %d %d",&a,&b,&d)==3){se.push_back(a);le.push_back(b);ti.push_back(d);}fclose(f);}
 int n=se.size(); const u32 P5=69343957; std::vector<u32> K5(P5/32+2,0),PF((1<<PF_BITS)/32,0);
 for(int i=0;i+5<=n;i++){u32 k=0;int ok=1,big=0;for(int j=0;j<5;j++){if(le[i+j]>36||se[i+j]!=se[i]){ok=0;break;}k=k*37+le[i+j];big+=le[i+j]>9;}
  if(ok&&big){K5[k>>5]|=1u<<(k&31);u32 h=k&((1u<<PF_BITS)-1);PF[h>>5]|=1u<<(h&31);h=(k*0x85EBCA77u)>>(32-PF_BITS);PF[h>>5]|=1u<<(h&31);}}
 int K=atoi(v[2]); u64 first=strtoull(v[3],0,0),cnt=strtoull(v[4],0,0); int D=atoi(v[5]); int gaps=c>7&&!strcmp(v[7],"gaps");
 int mark[NM];for(int i=0;i<NM;i++)mark[i]=1<<30; if(strcmp(v[6],"calib")){FILE*f=fopen(v[6],"r");for(int i=0;i<NM;i++)if(fscanf(f,"%d",mark+i)!=1)exit(2);fclose(f);}
 CK(cudaMemcpyToSymbol(c_mark,mark,sizeof mark));
 u32*dK,*dP,*dn,*dh;int*db;Hit*dH;u32 maxh=1<<20;
 CK(cudaMalloc(&dK,K5.size()*4));CK(cudaMalloc(&dP,PF.size()*4));CK(cudaMalloc(&dn,4));CK(cudaMalloc(&dh,NM*1024*4));CK(cudaMalloc(&db,NM*4));CK(cudaMalloc(&dH,maxh*sizeof(Hit)));
 CK(cudaMemcpy(dK,K5.data(),K5.size()*4,cudaMemcpyHostToDevice));CK(cudaMemcpy(dP,PF.data(),PF.size()*4,cudaMemcpyHostToDevice));
 CK(cudaMemset(dn,0,4));CK(cudaMemset(dh,0,NM*1024*4));CK(cudaMemset(db,0,NM*4));
 cudaEvent_t e0,e1;cudaEventCreate(&e0);cudaEventCreate(&e1);cudaEventRecord(e0);
 switch(K){case 0:launch<0>(first,cnt,D,gaps,dK,dP,dH,dn,maxh,dh,db);break;case 1:launch<1>(first,cnt,D,gaps,dK,dP,dH,dn,maxh,dh,db);break;case 2:launch<2>(first,cnt,D,gaps,dK,dP,dH,dn,maxh,dh,db);break;
  case 3:launch<3>(first,cnt,D,gaps,dK,dP,dH,dn,maxh,dh,db);break;case 4:launch<4>(first,cnt,D,gaps,dK,dP,dH,dn,maxh,dh,db);break;case 5:launch<5>(first,cnt,D,gaps,dK,dP,dH,dn,maxh,dh,db);break;}
 CK(cudaDeviceSynchronize());cudaEventRecord(e1);cudaEventSynchronize(e1);float ms;cudaEventElapsedTime(&ms,e0,e1);
 u32 nh;std::vector<u32> hist(NM*1024);int best[NM];CK(cudaMemcpy(&nh,dn,4,cudaMemcpyDeviceToHost));CK(cudaMemcpy(hist.data(),dh,NM*1024*4,cudaMemcpyDeviceToHost));CK(cudaMemcpy(best,db,NM*4,cudaMemcpyDeviceToHost));
 std::vector<Hit> H(nh<maxh?nh:maxh);if(H.size())CK(cudaMemcpy(H.data(),dH,H.size()*sizeof(Hit),cudaMemcpyDeviceToHost));
 const char*kn[]={"mt19937 %37","mt19937 uniform_int","Python 3 randrange","Python 2 random()","glibc %37","glibc scaled"};
 printf("# %s, seeds %llu+%llu, %d draws, %s, %.1f s, %u over the marks\n",kn[K],(unsigned long long)first,(unsigned long long)cnt,D,gaps?"one lost video allowed (steps 1-4), exact 5-8":"exact runs, steps 1-8",ms/1000,nh);
 for(int i=0;i<NM;i++){double s1=0,s2=0,N=0;for(int x=0;x<1024;x++){double h=hist[i*1024+x];N+=h;s1+=h*x;s2+=h*x*x;}double mu=s1/N;printf("#  step %d mean %.1f sd %.1f best %d\n",i+1,mu,sqrt(s2/N-mu*mu),best[i]);}
 for(auto&h:H)printf("HIT seed %u step %d %d window %d\n",h.seed,h.m+1,h.val,h.win);
}
