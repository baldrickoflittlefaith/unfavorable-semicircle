// Joint fit of a 128x128 map of brightness levels to both scans of one JPEG: DC scan (codes of steps of level>>1, counted back from
// the scan's end) and refinement scan (level&1). Annealing over local moves; every move is scored on the sound itself. Memory: a few MB.
// gcc -Ofast -march=native -shared -fPIC joint.c -o joint.so -lm
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#define W 128
#define NB 16384
#define EM 7000
static uint64_t s_=88172645463325252ull;static double U(){s_^=s_<<13;s_^=s_>>7;s_^=s_<<17;return (s_>>11)*(1.0/9007199254740992.0);}
typedef struct{const double*V,*h;int K,E;const double*y,*w;double r[EM];uint8_t b[EM+3000];int8_t L[3*NB];int pad;
 const double*yr,*wr;double rr[6200];uint8_t br[6200];int nr;int len[W+1];double ph[8];} S;
static inline int up(int l){return l>>1;}
static inline int clen(int d){d=abs(d);return !d?1:d<2?3:d<4?5:d<8?7:9;}
static inline int dif(S*s,int pl,int p){return p?up(s->L[pl*NB+p])-up(s->L[pl*NB+p-1]):0;}
static int rowlen(S*s,int R){int n=0;for(int pl=0;pl<3;pl++)for(int c=0;c<W;c++)n+=clen(dif(s,pl,R*W+c));return n;}
static void setbits(uint8_t*b,int E,int pos,unsigned v,int n){for(int i=0;i<n;i++){int q=pos+i;if(q>=0&&q<E*8&&(v>>(n-1-i)&1))b[q>>3]|=128>>(q&7);}}
// write rows R0..R1 into nb (a copy of the current bytes); lo,hi = byte range written
static void render(S*s,int R0,int R1,uint8_t*nb,int*lo,int*hi){int e=s->E*8-s->pad;for(int R=W-1;R>R1;R--)e-=s->len[R];int st=e;for(int R=R1;R>=R0;R--)st-=s->len[R];
 if(e<=0){*lo=0;*hi=-1;return;}
 int a=st<0?0:st>>3,z=(e-1)>>3;uint8_t ba=nb[a],bz=nb[z];memset(nb+a,0,z-a+1);
 if(st>0&&(st&7))nb[a]|=ba&(uint8_t)(0xff<<(8-(st&7)));
 if(e&7)nb[z]|=bz&(uint8_t)(0xff>>(e&7));
 int pos=st;for(int R=R0;R<=R1;R++)for(int c=0;c<W;c++)for(int pl=0;pl<3;pl++){int d=dif(s,pl,R*W+c);int n=clen(d);if(d){int k=n/2;unsigned v=((1u<<k)-1)<<(k+1);v|=d>0?d:d+(1<<k)-1;setbits(nb,s->E,pos,v,n);}pos+=n;}
 *lo=a;*hi=z;}
static double applyres(const double*r,const double*w,int n,const double*h,int K,const double*V,const uint8_t*o,const uint8_t*nw,int lo,int hi,double*nr,int*A,int*Z){
 while(lo<=hi&&o[lo]==nw[lo])lo++;while(hi>=lo&&o[hi]==nw[hi])hi--;if(lo>hi){*A=0;*Z=-1;return 0;}
 int a=lo-K<0?0:lo-K,z=hi+K>=n?n-1:hi+K;memcpy(nr+a,r+a,sizeof(double)*(z-a+1));
 for(int i=lo;i<=hi;i++)if(o[i]!=nw[i]){double d=V[nw[i]]-V[o[i]];int u=i-K<0?0:i-K,v=i+K>=n?n-1:i+K;for(int t=u;t<=v;t++)nr[t]-=d*h[t-i+K];}
 double e=0;for(int t=a;t<=z;t++)e+=w[t]*(nr[t]*nr[t]-r[t]*r[t]);*A=a;*Z=z;return e;}
static inline double phi(S*s,int d){d=abs(d);return d>7?s->ph[7]+4*(d-7):s->ph[d];}
static double prior(S*s){double e=0;for(int p=0;p<3*NB;p++){if(p%W)e+=phi(s,s->L[p]-s->L[p-1]);if(p%NB>=W)e+=phi(s,s->L[p]-s->L[p-W]);}return e;}
static void full(S*s){int a,z;for(int R=0;R<W;R++)s->len[R]=rowlen(s,R);memset(s->b,0,s->E);s->b[s->E-1]=s->pad<8?(1<<s->pad)-1:0;render(s,0,W-1,s->b,&a,&z);
 for(int j=0;j<s->E;j++){double e=s->y[j];for(int t=-s->K;t<=s->K;t++){int m=j-t;if(m>=0&&m<s->E)e-=s->h[t+s->K]*s->V[s->b[m]];}s->r[j]=e;}
 memset(s->br,0,sizeof s->br);for(int p=0;p<3*NB;p++)if(s->L[p]&1){int q=p%NB*3+p/NB;s->br[q>>3]|=128>>(q&7);}
 for(int j=0;j<s->nr;j++){double e=s->yr[j];for(int t=-s->K;t<=s->K;t++){int m=j-t;if(m>=0&&m<s->nr)e-=s->h[t+s->K]*s->V[s->br[m]];}s->rr[j]=e;}}
static double sq(const double*r,const double*w,int n){double e=0;for(int i=0;i<n;i++)e+=w[i]*r[i]*r[i];return e;}
static int nbrs(int p,int*v){int R=p%NB/W,c=p%W;v[0]=R?p-W:-1;v[1]=R<W-1?p+W:-1;v[2]=c?p-1:-1;v[3]=c<W-1?p+1:-1;return 4;}
// out: dc, refinement, prior, start total, best total, bits in the whole scan
double run(const double*y,const double*w,int E,const double*yr,const double*wr,int nr,const double*h,int K,const double*V,const double*ph,int8_t*L,int*pad,long nmove,double T0,double T1,uint64_t seed,const int*box,double pchroma,int anchor,double*out,double*rdc,double*rref){
 S*s=calloc(1,sizeof(S));s_=seed*2654435761ull+12345;for(int i=0;i<9;i++)U();s->V=V;s->h=h;s->K=K;s->E=E;s->y=y;s->w=w;s->yr=yr;s->wr=wr;s->nr=nr;s->pad=*pad;memcpy(s->L,L,3*NB);memcpy(s->ph,ph,64);full(s);
 double cur=0,best=0;static uint8_t nb[EM+3000],nbr[6200];static double nd[EM],nrr[6200];static int8_t Lb[3*NB],old[NB];memcpy(Lb,s->L,3*NB);int pb=s->pad;static int idx[NB],st[NB*4+8],ol[W+1];static uint8_t mark[3*NB];
 double e0=sq(s->r,w,E)+sq(s->rr,wr,nr)+prior(s);int v[4];
 for(long it=0;it<nmove;it++){double T=T0*pow(T1/T0,(double)it/nmove);int n=0,opad=s->pad,pad0=opad;double u=U();
  if(u<.002&&!anchor){if(opad<8&&U()<.5)s->pad=(int)(U()*8);else{s->pad+=(int)(U()*13)-6;if(s->pad<0)s->pad=0;}if(s->pad==opad)continue;}
  else if(u<(pchroma==0?.004:0)){int p=(box[0]+(int)(U()*(box[1]-box[0])))*W+box[2]+(int)(U()*(box[3]-box[2]))+(U()<pchroma?(U()<.5?NB:2*NB):0),d=U()<.5?-2:2,l=s->L[p],top=0;st[top++]=p;mark[p]=1;idx[n++]=p; // a whole region, one full step
   while(top){int q=st[--top];nbrs(q,v);for(int j=0;j<4;j++)if(v[j]>=0&&!mark[v[j]]&&s->L[v[j]]==l){mark[v[j]]=1;idx[n++]=v[j];st[top++]=v[j];}}
   for(int i=0;i<n;i++)mark[idx[i]]=0;for(int i=0;i<n;i++){old[i]=s->L[idx[i]];s->L[idx[i]]+=d;}}
  else{int p=(box[0]+(int)(U()*(box[1]-box[0])))*W+box[2]+(int)(U()*(box[3]-box[2]))+(U()<pchroma?(U()<.5?NB:2*NB):0),P0=p/NB,R=p/W,l;nbrs(p,v);int j=(int)(U()*4); // a short run takes the level next to it
   if(U()<.12)l=s->L[p]+(U()<.5?-1:1)*(U()<.6?1:2);else{if(v[j]<0)continue;l=s->L[v[j]];}
   if(l==s->L[p])continue;int len=1+(int)(U()*U()*8),dir=U()<.7?1:W;if(U()<.5)dir=-dir;int l0=s->L[p];
   for(int i=0;i<len;i++){int q=p+i*dir;if(q<0||q>=3*NB||q/NB!=P0)break;if(q%NB/W<box[0]||q%NB/W>=box[1]||q%W<box[2]||q%W>=box[3])break;if(abs(dir)==1&&q/W!=R)break;if(s->L[q]!=l0)break;idx[n]=q;old[n++]=l0;}
   for(int i=0;i<n;i++)s->L[idx[i]]=l;}
  double dp=0;for(int i=0;i<n;i++)mark[idx[i]]=1;
  for(int i=0;i<n;i++){nbrs(idx[i],v);int nw=s->L[idx[i]],o=old[i];for(int j=0;j<4;j++)if(v[j]>=0&&!mark[v[j]]){int m=s->L[v[j]];dp+=phi(s,nw-m)-phi(s,o-m);}}
  for(int i=0;i<n;i++)mark[idx[i]]=0;
  int R0=W,R1=-1;for(int i=0;i<n;i++){int R=idx[i]%NB/W;if(R<R0)R0=R;int R2=(idx[i]%NB+1)/W;if(R2>R1)R1=R2;}if(R1>W-1)R1=W-1;
  memcpy(ol,s->len,sizeof ol);int dl=0;for(int R=R0;R<=R1;R++){s->len[R]=rowlen(s,R);dl+=s->len[R]-ol[R];}
  if(anchor&&dl){s->pad-=dl;opad=s->pad;R1=W-1;}
  int lo=0,hi=-1,A=0,Z=-1;double dd=0;
  if(s->pad!=opad){memset(nb,0,E);nb[E-1]=s->pad<8?(1<<s->pad)-1:0;render(s,0,W-1,nb,&lo,&hi);lo=0;hi=E-1;}
  else{if(dl&&!anchor)R0=0;memcpy(nb,s->b,E);render(s,R0,R1,nb,&lo,&hi);if(hi>=E)hi=E-1;}
  dd=applyres(s->r,w,E,h,K,V,s->b,nb,lo,hi,nd,&A,&Z);
  int A2=0,Z2=-1,l2=6200,h2=-1;double dr=0;if(n&&((old[0]^s->L[idx[0]])&1)){for(int i=0;i<n;i++){int q=(idx[i]%NB*3+idx[i]/NB)>>3;if(q<l2)l2=q;if(q>h2)h2=q;}memcpy(nbr+l2,s->br+l2,h2-l2+1);for(int i=0;i<n;i++){int q=idx[i]%NB*3+idx[i]/NB;nbr[q>>3]^=128>>(q&7);}
   dr=applyres(s->rr,wr,nr,h,K,V,s->br,nbr,l2,h2,nrr,&A2,&Z2);}
  double d=dp+dd+dr;
  if(d<=0||(T>0&&U()<exp(-d/T))){cur+=d;if(Z>=A)memcpy(s->r+A,nd+A,sizeof(double)*(Z-A+1));if(hi>=lo)memcpy(s->b+lo,nb+lo,hi-lo+1);if(Z2>=A2)memcpy(s->rr+A2,nrr+A2,sizeof(double)*(Z2-A2+1));if(h2>=l2)memcpy(s->br+l2,nbr+l2,h2-l2+1);
   if(cur<best-1e-9){best=cur;memcpy(Lb,s->L,3*NB);pb=s->pad;}}
  else{for(int i=0;i<n;i++)s->L[idx[i]]=old[i];memcpy(s->len,ol,sizeof ol);s->pad=pad0;}
 }
 memcpy(s->L,Lb,3*NB);s->pad=pb;full(s);out[0]=sq(s->r,w,E);out[1]=sq(s->rr,wr,nr);out[2]=prior(s);out[3]=e0;out[4]=e0+best;memcpy(rdc,s->r,sizeof(double)*E);memcpy(rref,s->rr,sizeof(double)*nr);int t=0;for(int R=0;R<W;R++)t+=s->len[R];out[5]=t;memcpy(L,s->L,3*NB);*pad=pb;double q=out[0]+out[1]+out[2];free(s);return q;}
