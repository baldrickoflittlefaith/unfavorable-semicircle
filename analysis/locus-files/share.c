/* share.c: which 256-byte blocks of heard bytes stand in a file. usage: share FILE BACK(0/1) SOUND.bin... ; prints share, and the commonest lines; with env OUT=dir writes "place line likeness" for each found block.
   gcc -O3 -march=native -o share share.c -lm */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#define W 256
#define S 14
static float L[256]; static int C[256];
static uint8_t*rd(const char*f,long*n){FILE*h=fopen(f,"rb");if(!h){perror(f);exit(1);}fseek(h,0,2);*n=ftell(h);rewind(h);uint8_t*b=malloc(*n+W);if(fread(b,1,*n,h)!=*n)exit(1);fclose(h);return b;}
static uint32_t H(const uint8_t*p){uint64_t h=0;for(int i=0;i<S;i++)h=h*9+C[p[i]];h*=0x9E3779B97F4A7C15ull;return h>>38;}
static int cmp(const void*a,const void*b){long x=*(long*)a,y=*(long*)b;return(x>y)-(x<y);}
int main(int c,char**v){
 for(int b=0;b<256;b++){int a=b^0x55,s=(a&0x70)>>4,m=(a&15)<<4;double x=s?ldexp(m+0x108,s-1):m+8;L[b]=(a&128?x:-x)/256;int h=b>>4;C[b]=h<4?1+h:(h>=8&&h<12)?h-3:0;}
 long n;uint8_t*f=rd(v[1],&n);if(atoi(v[2]))for(long i=0;i<n/2;i++){uint8_t t=f[i];f[i]=f[n-1-i];f[n-1-i]=t;}
 uint32_t*hd=calloc(1<<26,4),*nx=malloc(4*(n+1));
 for(long i=n-W;i>=0;i--){int k=0;for(int j=0;j<S;j++)k+=C[f[i+j]]!=C[f[i]];if(k<4)continue;uint32_t h=H(f+i);nx[i+1]=hd[h];hd[h]=i+1;}
 for(int a=3;a<c;a++){long m;uint8_t*u=rd(v[a],&m);long used=0,ok=0,*ln=malloc(8*(m/W+1));double sum=0;FILE*o=0;if(getenv("OUT")){char q[900];snprintf(q,900,"%s/%s.lines",getenv("OUT"),strrchr(v[a],'/')+1);o=fopen(q,"w");}
  for(long p=0;p+W<=m;p+=W){float z[W];double s=0,ss=0;for(int i=0;i<W;i++)s+=z[i]=L[u[p+i]];for(int i=0;i<W;i++){z[i]-=s/W;ss+=z[i]*z[i];}if(ss/W<16)continue;used++;double best=-1;long bl=0;
   for(int k=0;k<=W-S&&best<.985;k++){int g=0;for(uint32_t q=hd[H(u+p+k)];q&&g<400;q=nx[q],g++){long x=(long)q-1-k;if(x<0||x+W>n)continue;float d=0;for(int i=0;i<32;i++){float e=L[f[q-1+i<n?q-1+i:n-1]]-(k+i<W?L[u[p+k+i]]:L[f[q-1+i]]);d+=e*e;}if(d>32*60)continue;
     double t=0,tt=0,tz=0;for(int i=0;i<W;i++){double y=L[f[x+i]];t+=y;tt+=y*y;tz+=y*z[i];}double r=tz/sqrt((tt-t*t/W+1e-9)*ss);if(r>best){best=r;bl=x-p;}}}
   if(best>=.95){ln[ok++]=bl;}if(o)fprintf(o,"%ld %ld %.4f\n",p,bl,best);}
  if(o)fclose(o);qsort(ln,ok,8,cmp);long b1=0,c1=0,b2=0,c2=0,nl=0;for(long i=0;i<ok;){long j=i;while(j<ok&&ln[j]==ln[i])j++;nl++;if(j-i>c1){b2=b1;c2=c1;b1=ln[i];c1=j-i;}else if(j-i>c2){b2=ln[i];c2=j-i;}i=j;}
  printf("%-9s blocks %ld shared %ld = %.4f; lines %ld, commonest %ld (%ld), %ld (%ld)\n",strrchr(v[a],'/')+1,used,ok,(double)ok/used,nl,b1,c1,b2,c2);fflush(stdout);free(u);free(ln);}
}
