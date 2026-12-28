/* Finds the 4-bit codes of a difference-coded sound from the heights of its points (beam search), and codes from sound for the simulation.
   gcc -O3 -march=native -shared -fPIC -o adpcm.so adpcm.c -lm
   kind 0: VOX/OKI (12 bit, 49 steps); 1: IMA (16 bit, 89 steps); 2: VOX with a wrong step table (same ends, 25 steps, for comparison)
   search(): z = points in units of the decoded wave (12-bit units for all kinds), sig = noise. prior>0: also each 16-bit number (little endian, 4 codes, two channels, frame starting at point 'start') should be close to a straight line through the channel's last two numbers (Laplace, width prior). */
#include <stdlib.h>
#include <string.h>
#include <math.h>
#ifndef DROP
#define DROP 25
#endif
static const int VOX[49]={16,17,19,21,23,25,28,31,34,37,41,45,50,55,60,66,73,80,88,97,107,118,130,143,157,173,190,209,230,253,279,307,337,371,408,449,494,544,598,658,724,796,876,963,1060,1166,1282,1411,1552};
static const int IMA[89]={7,8,9,10,11,12,13,14,16,17,19,21,23,25,28,31,34,37,41,45,50,55,60,66,73,80,88,97,107,118,130,143,157,173,190,209,230,253,279,307,337,371,408,449,494,544,598,658,724,796,876,963,1060,1166,1282,1411,1552,1707,1878,2066,2272,2499,2749,3024,3327,3660,4026,4428,4871,5358,5894,6484,7132,7845,8630,9493,10442,11487,12635,13899,15289,16818,18500,20350,22385,24623,27086,29794,32767};
static const int ADJ[8]={-1,-1,-1,-1,2,4,6,8};
static int T[3][89],NT[3]={49,89,25}; static int ready=0;
static void init(){ if(ready)return; for(int i=0;i<49;i++)T[0][i]=VOX[i]; for(int i=0;i<89;i++)T[1][i]=IMA[i]; for(int i=0;i<25;i++)T[2][i]=(int)(16*pow(1552./16,i/24.)); ready=1; }
static inline void stp(int k,int*p,int*ix,int c){ int s=T[k][*ix],d=s>>3; if(c&1)d+=s>>2; if(c&2)d+=s>>1; if(c&4)d+=s; int v=*p+((c&8)?-d:d),lo=k==1?-32768:-2048,hi=k==1?32767:2047; *p=v<lo?lo:v>hi?hi:v; int j=*ix+ADJ[c&7]; *ix=j<0?0:j>=NT[k]?NT[k]-1:j; }
void decode(int k,const unsigned char*c,long n,float*out,int p,int ix){ init(); for(long i=0;i<n;i++){ stp(k,&p,&ix,c[i]); out[i]=k==1?p/16.f:p; } }
typedef struct {double s; int p,ix,v,back; int h[4]; } H;   /* h: last two numbers of each channel */
static int cmp(const void*a,const void*b){ double x=((H*)a)->s,y=((H*)b)->s; return x<y?-1:x>y; }
long search(int k,const float*z,const float*w,long n,float sig,float cut,int B,int start,float prior,unsigned char*out,float*fit){
  init(); H*cur=malloc(sizeof(H)*B),*nx=malloc(sizeof(H)*B*16); int*bk=malloc(sizeof(int)*(size_t)n*B); unsigned char*cd=malloc((size_t)n*B); int nc=0; const int HS=1<<14; int*hash=malloc(sizeof(int)*HS); int*used=malloc(sizeof(int)*B*16);
  int sc=k==1?16:1; for(int j=0;j<B;j++){ H h; memset(&h,0,sizeof h); h.p=(int)(z[0]*sc); int lo=k==1?-32768:-2048,hi=k==1?32767:2047; h.p=h.p<lo?lo:h.p>hi?hi:h.p; h.ix=(int)((long)j*NT[k]/B); cur[nc++]=h; }
  memset(hash,-1,sizeof(int)*HS); double cap=16;
  for(long i=0;i<n;i++){ int m=0,nu=0; int q=(int)(((i-start)%8+8)%8),ch=q>>2,pos=q&3;      /* pos 0: low byte upper half, 1: low byte lower half, 2,3 high byte */
    for(int j=0;j<nc;j++) for(int c=0;c<16;c++){ H h=cur[j]; stp(k,&h.p,&h.ix,c); double pp=(double)h.p/sc; double e=z[i]>=cut?(pp>=cut?0:pp-cut)/sig:z[i]<=-cut?(pp<=-cut?0:pp+cut)/sig:(pp-z[i])/sig; e*=e; if(e>cap)e=cap+.01*sqrt(e-cap); h.s+=.5*e*w[i]; h.back=j*16+c;
        static const int sh[4]={4,0,12,8}; if(pos==0)h.v=0; h.v|=c<<sh[pos];
        if(pos==3&&prior>0){ int v=(short)h.v; double pr=1.0*h.h[ch*2]+.8*(h.h[ch*2]-h.h[ch*2+1]); if(pr>32767)pr=32767; if(pr<-32768)pr=-32768; double d=fabs(v-pr)/prior; if(d>12)d=12+.05*(d-12); if(d>30)d=30; h.s+=d; h.h[ch*2+1]=h.h[ch*2]; h.h[ch*2]=v; }
        unsigned key=(unsigned)(h.p*31+h.ix*7919); if(prior>0)key=key*31+h.v*2654435+h.h[0]*97+h.h[2]*193; key=(key*2654435761u)>>18; int f=-1;
        while(hash[key]>=0){ H*o=&nx[hash[key]]; if(o->p==h.p&&o->ix==h.ix&&(prior<=0||(o->v==h.v&&o->h[0]==h.h[0]&&o->h[2]==h.h[2]))){f=hash[key];break;} key=(key+1)&(HS-1); }
        if(f<0){ hash[key]=m; used[nu++]=key; nx[m++]=h; } else if(h.s<nx[f].s)nx[f]=h; }
    for(int u=0;u<nu;u++)hash[used[u]]=-1;
    if(m>B){ /* keep the best B */ int lo=0,hi=m-1; while(lo<hi){ double pv=nx[(lo+hi)/2].s; int a=lo,b=hi; while(a<=b){ while(nx[a].s<pv)a++; while(nx[b].s>pv)b--; if(a<=b){H t=nx[a];nx[a]=nx[b];nx[b]=t;a++;b--;} } if(B-1<=b)hi=b; else if(B-1>=a)lo=a; else break; } m=B; }
    double mn=1e300; for(int j=0;j<m;j++)if(nx[j].s<mn)mn=nx[j].s; int o=0; for(int j=0;j<m;j++)if(nx[j].s<mn+DROP){ bk[i*B+o]=nx[j].back>>4; cd[i*B+o]=nx[j].back&15; cur[o]=nx[j]; cur[o++].s-=mn; } nc=o; }   /* hopeless ones are dropped */
  int b=0; for(int j=1;j<nc;j++)if(cur[j].s<cur[b].s)b=j; for(long i=n-1;i>=0;i--){ out[i]=cd[i*B+b]; b=bk[i*B+b]; }
  /* the fitted wave: decode from the state of the chosen start */ { int p=(int)(z[0]*sc); int lo=k==1?-32768:-2048,hi=k==1?32767:2047; p=p<lo?lo:p>hi?hi:p; int ix=(int)((long)b*NT[k]/B); for(long i=0;i<n;i++){ stp(k,&p,&ix,out[i]); fit[i]=(float)p/sc; } }
  free(cur);free(nx);free(bk);free(cd);free(hash);free(used); return 0; }
