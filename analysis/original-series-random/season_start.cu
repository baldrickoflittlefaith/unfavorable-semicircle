// BRILL: one .NET generator started at BRILL 0, k numbers a clip (1-64), the letter is the clip's draw p (0..k-1): Next(37) in a file order.
// Screen: BRILL 0-7 (all transcribed) agree in at least MARK of 8.  Output: candidates for brill_confirm.c.
// usage: brill brill_letters.txt tick|raw FIRST COUNT MARK [ORDER]
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
typedef uint32_t u32; typedef uint64_t u64; typedef int32_t i32;
#define KMAX 64
#define DR (8*KMAX)
__constant__ unsigned char c_let[8]; __constant__ int c_N;
struct Cand{u32 seed;int k,p,m;};
__global__ void __launch_bounds__(128) run(u64 first,u32 count,int tick,int mark,Cand*out,u32*no,u32 maxo){
 u64 id=(u64)blockIdx.x*blockDim.x+threadIdx.x; if(id>=count)return; u64 t=first+id;
 i32 seed=tick?(i32)((t*125)/8):(i32)t; const i32 MB=2147483647;
 i32 a[56]; i32 sub=seed==INT32_MIN?MB:abs(seed); i32 mj=161803398-sub,mk=1; a[55]=mj;
 for(int i=1;i<55;i++){int ii=(21*i)%55;a[ii]=mk;mk=mj-mk;if(mk<0)mk+=MB;mj=a[ii];}
 for(int k=1;k<5;k++)for(int i=1;i<56;i++){a[i]-=a[1+(i+30)%55];if(a[i]<0)a[i]+=MB;}
 unsigned char L[DR]; int ix=0,ip=21;
 for(int j=0;j<DR;j++){if(++ix>=56)ix=1;if(++ip>=56)ip=1;i32 r=a[ix]-a[ip];if(r==MB)r--;if(r<0)r+=MB;a[ix]=r;L[j]=(unsigned char)(((u64)r*c_N)/(u64)MB);}
 for(int k=1;k<=KMAX;k++)for(int p=0;p<k;p++){
  int m=(L[p]==c_let[0])+(L[k+p]==c_let[1])+(L[2*k+p]==c_let[2]); if(m<mark-5)continue;
  for(int n=3;n<8;n++)m+=L[n*k+p]==c_let[n];
  if(m>=mark){u32 q=atomicAdd(no,1);if(q<maxo){out[q].seed=(u32)seed;out[q].k=k;out[q].p=p;out[q].m=m;}}}
}
#define CK(x) do{cudaError_t e=(x);if(e){fprintf(stderr,"cuda %s line %d\n",cudaGetErrorString(e),__LINE__);exit(1);}}while(0)
int main(int c,char**v){
 const char*EL="0123456789ABCDEFGHIJKLMNOP*QRSTUVWXYZ"; unsigned char let[8]; int got=0;
 FILE*f=fopen(v[1],"r"); int n,l; while(got<8&&fscanf(f,"%d %d",&n,&l)==2){if(n!=got){fprintf(stderr,"BRILL %d missing\n",got);return 1;} let[got++]=c>6?strchr(v[6],EL[l])-v[6]:l;} fclose(f);
 CK(cudaMemcpyToSymbol(c_let,let,8)); int tick=!strcmp(v[2],"tick"); u64 first=strtoull(v[3],0,0),cnt=strtoull(v[4],0,0); int mark=atoi(v[5]); int NN=getenv("NFILES")?atoi(getenv("NFILES")):37; CK(cudaMemcpyToSymbol(c_N,&NN,4));
 Cand*d;u32*dn,maxo=1<<22;CK(cudaMalloc(&d,maxo*sizeof(Cand)));CK(cudaMalloc(&dn,4));CK(cudaMemset(dn,0,4));
 cudaEvent_t e0,e1;cudaEventCreate(&e0);cudaEventCreate(&e1);cudaEventRecord(e0);
 const u64 CH=1<<24; for(u64 o=0;o<cnt;o+=CH){u32 k=(u32)((cnt-o)<CH?(cnt-o):CH);run<<<(k+127)/128,128>>>(first+o,k,tick,mark,d,dn,maxo);CK(cudaGetLastError());}
 CK(cudaDeviceSynchronize());cudaEventRecord(e1);cudaEventSynchronize(e1);float ms;cudaEventElapsedTime(&ms,e0,e1);
 u32 nn;CK(cudaMemcpy(&nn,dn,4,cudaMemcpyDeviceToHost)); if(nn>maxo)nn=maxo; Cand*h=(Cand*)malloc(nn*sizeof(Cand)+1);CK(cudaMemcpy(h,d,nn*sizeof(Cand),cudaMemcpyDeviceToHost));
 printf("# BRILL, %s seeds %llu+%llu, k 1-%d, all p, mark %d of 8, order %s, %.1f s, %u candidates\n",tick?"clock-step":"raw",(unsigned long long)first,(unsigned long long)cnt,KMAX,mark,c>6?v[6]:EL,ms/1000,nn);
 for(u32 i=0;i<nn;i++)printf("%u %d %d %d\n",h[i].seed,h[i].k,h[i].p,h[i].m);
}
