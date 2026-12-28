// Draws layouts of a whole picture from their probability, all rows at once: P(gaps, order) x product over videos of P(colour | the video before, the row above).
// Each change is judged by every video it touches, in its own row and in the row below. gcc -O3 -march=native -ffast-math -shared -fPIC
// seq[k]: video in place k of the order. run[k]: blanks just before it. cell[p]: place k (not video) at position p, or -1.
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#define NS 4
#define NO 6
#define NB 8
// blends 4 to 7 ("deep"): straight above 2 rows, straight above 4 rows, mean of 1 and 2 rows above, mean of 1, 2 and 4 rows above. Used only if they have weight.
static _Thread_local int DEEP;
#define NC0 (3+NO)
#define NC (NC0+NB)
#define TB 900
static const float SG[NS]={1.5f,5.f,15.f,45.f};
static const int OLO[NO]={0,1,2,3,5,9},OHI[NO]={0,1,2,4,8,16};
#define TL static _Thread_local
TL uint64_t S0; static inline uint64_t rn(void){S0^=S0<<13;S0^=S0>>7;S0^=S0<<17;return S0;} static inline double ru(void){return (rn()>>11)*(1.0/9007199254740992.0);}
TL const float*X,*BG;TL const float*Wt;TL int n,W,D,L,CAP;TL int*seq,*cell,*pos;TL float*E;TL float T[NC][TB],cs[NC];
static inline float dist(const float*a,const float*b){float x=a[0]-b[0],y=a[1]-b[1],z=a[2]-b[2];int k=2*sqrtf(x*x+y*y+z*z);return k<TB?k:TB-1;}
static void tables(void){for(int c=0;c<NC;c++){cs[c]=0;for(int s=0;s<NS;s++)cs[c]+=Wt[c*NS+s];for(int k=0;k<TB;k++){float z=.5f*(k+.5f),t=0;for(int s=0;s<NS;s++)t+=Wt[c*NS+s]*powf(6.2831853f*SG[s]*SG[s],-1.5f)*expf(-.5f*z*z/(SG[s]*SG[s]));T[c][k]=t;}}cs[0]=Wt[0];DEEP=cs[NC0+4]+cs[NC0+5]+cs[NC0+6]+cs[NC0+7]>0;}
TL const unsigned char*HD; // hidden videos (by place): never forecast, never a pattern for others
static inline int hidk(int k){return HD&&HD[k];}
static inline int at(int q){int k=q<0||q>=L?-1:cell[q];return k>=0&&hidk(k)?-1:k;}
static int blend(int p,float o[NB][3]){ int a=at(p-W-1),b=at(p-W),c=at(p-W+1),l=at(p-1),m=0;if(p<W)return 0; a=a<0||p-W-1<0?-1:seq[a];b=b<0?-1:seq[b];c=c<0?-1:seq[c];l=l<0?-1:seq[l];
  for(int k=0;k<3;k++){float A=a<0?0:X[3*a+k],B=b<0?0:X[3*b+k],Cc=c<0?0:X[3*c+k],Lf=l<0?0:X[3*l+k];
    if(b>=0&&l>=0){o[0][k]=.5f*(B+Lf);m|=1;} if(a>=0&&b>=0&&l>=0){float v=B+Lf-A;o[1][k]=v<0?0:v>255?255:v;m|=2;} if(a>=0&&b>=0&&c>=0){o[2][k]=(A+B+Cc)/3;m|=4;if(l>=0){o[3][k]=.5f*Lf+(A+B+Cc)/6;m|=8;}}}
  if(DEEP){int e=at(p-2*W),g=at(p-4*W);e=e<0?-1:seq[e];g=g<0?-1:seq[g];
    if(e>=0){for(int k=0;k<3;k++){o[4][k]=X[3*e+k];if(b>=0)o[6][k]=.5f*(X[3*b+k]+X[3*e+k]);}m|=16;if(b>=0)m|=64;}
    if(g>=0){for(int k=0;k<3;k++){o[5][k]=X[3*g+k];if(b>=0&&e>=0)o[7][k]=(X[3*b+k]+X[3*e+k]+X[3*g+k])/3;}m|=32;if(b>=0&&e>=0)m|=128;}}
  return m;}
static float term(int p){ int k=cell[p];if(k<0||hidk(k))return 0;int i=seq[k];const float*x=X+3*i;float nu=cs[0]*BG[i],de=cs[0];
  if(k>0&&!hidk(k-1)){nu+=T[1][(int)dist(x,X+3*seq[k-1])];de+=cs[1];} if(k>1&&!hidk(k-2)){nu+=T[2][(int)dist(x,X+3*seq[k-2])];de+=cs[2];}
  int pp=p-W; if(pp+D>=0)for(int o=0;o<NO&&OLO[o]<=D;o++){float t=0;int m=0,v;for(int d=OLO[o];d<=OHI[o]&&d<=D;d++){if((v=at(pp+d))>=0){t+=T[3+o][(int)dist(x,X+3*seq[v])];m++;}if(d&&(v=at(pp-d))>=0){t+=T[3+o][(int)dist(x,X+3*seq[v])];m++;}} if(m){nu+=t/m;de+=cs[3+o];}}
  float o[NB][3];int m=blend(p,o);for(int c=0;c<NB;c++)if(m>>c&1){nu+=T[NC0+c][(int)dist(x,o[c])];de+=cs[NC0+c];}
  return logf(nu/de);}
TL const float*Rt;static float EPS=.02f,ST=.8f; static inline float gp(int v,int k){float r=Rt[v];return logf((1-EPS)*(1-r)*powf(r,k)+EPS*(1-ST)*powf(ST,k));}
static inline int runof(int k){return pos[k]-(k?pos[k-1]+1:0);}
TL float*sv;TL int*sk;TL int ns;
static inline void upd(int p,double*d){if(p<0||p>=L||cell[p]<0)return;float e=term(p);*d+=e-E[p];sv[ns]=E[p];sk[ns++]=p;E[p]=e;}
static void ins(int k,int c){int p=pos[k];memmove(cell+p+c,cell+p,(L-p)*4);memmove(E+p+c,E+p,(L-p)*4);for(int j=0;j<c;j++){cell[p+j]=-1;E[p+j]=0;}L+=c;for(int j=k;j<n;j++)pos[j]+=c;}
static void del(int k,int c){int p=pos[k];memmove(cell+p-c,cell+p,(L-p)*4);memmove(E+p-c,E+p,(L-p)*4);L-=c;for(int j=k;j<n;j++)pos[j]-=c;}
static void undo(void){while(ns>0){ns--;E[sk[ns]]=sv[ns];}}
// order prior: cost of video v standing at place k, when the clock put it at place v
TL float OA,OB; static inline float op(int v,int k){return -OA*logf(1+abs(v-k)/OB);}
// seq_,run_: in and out. rate[k]: chance of a loss before place k. swap: share of moves that change the order (0: none), smax: reach of a swap
// acc[8]: tried and accepted by kind. returns log probability of colours (nats); lg: log prior of gaps
double sample(int n_,const float*x,const float*bg,int W_,int D_,const float*w,const float*rate,float oa,float ob,double temp,double swap,int smax,long moves,uint64_t seed,const unsigned char*hid,int*seq_,int*run_,double*acc,double*lg){
  HD=hid;n=n_;X=x;BG=bg;W=W_;D=D_;Wt=w;Rt=rate;OA=oa;OB=ob;S0=seed*2654435769u+88172645463325252ull;for(int i=0;i<20;i++)rn(); tables(); int tot=0;for(int k=0;k<n;k++)tot+=run_[k]; CAP=n+tot+n+4000;
  seq=seq_;cell=malloc(CAP*4);E=calloc(CAP,4);pos=malloc(n*4);sv=malloc(CAP*8);sk=malloc(CAP*8);memset(cell,255,CAP*4);int p=0;for(int k=0;k<n;k++){p+=run_[k];pos[k]=p;cell[p]=k;p++;}L=p; for(int q=0;q<L;q++)E[q]=term(q);
  double it=1/temp;
  for(long m=0;m<moves;m++){ double u=ru(); ns=0; double d=0;
    if(u<swap){ int k=rn()%n,j=k+1+rn()%smax; if(j>=n)continue; double pr=op(seq[k],j)+op(seq[j],k)-op(seq[k],k)-op(seq[j],j); acc[4]++; int t=seq[k];seq[k]=seq[j];seq[j]=t;
      int a=pos[k],b=pos[j]; int q[6]={k,k+1,k+2,j,j+1,j+2}; for(int z=0;z<6;z++){int dup=0;for(int y=0;y<z;y++)if(q[y]==q[z])dup=1;if(!dup&&q[z]<n)upd(pos[q[z]],&d);}
      int e=D>1?D:1; for(int c=a+W-e;c<=a+W+e;c++)if(c>b&&!(c==pos[j]||(j+1<n&&c==pos[j+1])||(j+2<n&&c==pos[j+2])))upd(c,&d); else if(c<b&&c>a&&!(k+1<n&&c==pos[k+1])&&!(k+2<n&&c==pos[k+2]))upd(c,&d);
      for(int c=b+W-e;c<=b+W+e;c++)if(c>a+W+e)upd(c,&d);
      if(log(ru())<(d+pr)*it)acc[5]++;else{t=seq[k];seq[k]=seq[j];seq[j]=t;undo();} continue; }
    if(ru()<.35){ // put in or take out c blanks before place k: everything after moves
      int k=1+rn()%(n-1),c=1;while(c<8&&ru()<.3)c++; int r=runof(k);int in=rn()&1; acc[0]++; if(!in&&r<c)continue; if(in&&(L+c>=CAP-1))continue;
      double pr=gp(k,in?r+c:r-c)-gp(k,r); if(in)ins(k,c);else del(k,c); int a=in?pos[k]-c:pos[k]; for(int q=pos[k];q<pos[k]+1&&q<L;q++)upd(q,&d); int e=D>1?D:1; for(int q=pos[k]+1;q<=a+c+(DEEP?4*W:W)+e&&q<L;q++)upd(q,&d);
      if(log(ru())<(d+pr)*it)acc[1]++;else{undo();if(in)del(k,c);else ins(k,c);} }
    else { // take c blanks from before place k and put them before place j: only what lies between moves
      int k=1+rn()%(n-1),c=1;while(c<8&&ru()<.25)c++; double z=exp(ru()*log(3.0*W)); int s=(int)z;if(s<1)s=1;int j=(rn()&1)?k+s:k-s; acc[2]++; if(j<1||j>=n)continue;int r=runof(k);if(r<c)continue;int r2=runof(j);
      double pr=gp(k,r-c)-gp(k,r)+gp(j,r2+c)-gp(j,r2); int lo=k<j?k:j,hi=k<j?j:k; int a0=pos[lo],b0=pos[hi]; del(k,c);ins(j,c); int a=(a0<pos[lo]?a0:pos[lo])-c,b=(b0>pos[hi]?b0:pos[hi]); if(a<0)a=0; int e=(D>1?D:1)+c;
      // changed: the moved cells whose upper neighbours did not move, and cells below the moved ones that did not move
      if(DEEP){for(int q=a;q<=b+4*W+e&&q<L;q++)if(cell[q]>=0)upd(q,&d);}else for(int q=a;q<=b+W+e&&q<L;q++){ if(q>a+W+e+c+1&&q<b-2*c-2)continue; if(q>b+1&&q<a+W-e)continue; if(cell[q]>=0)upd(q,&d);}
      if(log(ru())<(d+pr)*it)acc[3]++;else{undo();del(j,c);ins(k,c);} }
  }
  double t=0,g=0;for(int q=0;q<L;q++)t+=E[q]; double t2=0;for(int q=0;q<L;q++)t2+=term(q); acc[7]=fabs(t2-t); for(int k=0;k<n;k++){run_[k]=runof(k);if(k)g+=gp(k,run_[k]);} *lg=g; free(cell);free(E);free(pos);free(sv);free(sk);return t2;}
// share of each class and kernel in the forecasts, for refitting the weights
void shares(int n_,const float*x,const float*bg,int W_,int D_,const float*w,int*seq_,const int*run_,double*resp,float*terms,const unsigned char*hid){
  HD=hid;n=n_;X=x;BG=bg;W=W_;D=D_;Wt=w;tables();seq=seq_;int tot=0;for(int k=0;k<n;k++)tot+=run_[k];CAP=n+tot+8;cell=malloc(CAP*4);memset(cell,255,CAP*4);L=0;for(int k=0;k<n;k++){L+=run_[k];cell[L++]=k;}
  float K[NS];for(int s=0;s<NS;s++)K[s]=powf(6.2831853f*SG[s]*SG[s],-1.5f);
  #define ADD(c,xx,div) {float dx=(xx)[0]-x0[0],dy=(xx)[1]-x0[1],dz=(xx)[2]-x0[2],z=dx*dx+dy*dy+dz*dz;for(int s=0;s<NS;s++)resp[(c)*NS+s]+=f*Wt[(c)*NS+s]*K[s]*expf(-.5f*z/(SG[s]*SG[s]))/(div);}
  for(int p=0;p<L;p++){int k=cell[p];if(k<0||hidk(k))continue;int i=seq[k];const float*x0=X+3*i;float e=term(p);if(terms)terms[k]=e; float de=cs[0];int h1=k>0&&!hidk(k-1),h2=k>1&&!hidk(k-2);if(h1)de+=cs[1];if(h2)de+=cs[2];int pp=p-W,v,mm[NO];
    for(int o=0;o<NO;o++){mm[o]=0;if(OLO[o]>D||pp+D<0)continue;for(int d=-OHI[o];d<=OHI[o];d++)if(abs(d)>=OLO[o]&&abs(d)<=D&&at(pp+d)>=0)mm[o]++;if(mm[o])de+=cs[3+o];}
    float ob[NB][3];int m=blend(p,ob);for(int c=0;c<NB;c++)if(m>>c&1)de+=cs[NC0+c]; float f=1/(expf(e)*de);
    resp[0]+=f*cs[0]*BG[i];if(h1)ADD(1,X+3*seq[k-1],1);if(h2)ADD(2,X+3*seq[k-2],1);
    for(int o=0;o<NO;o++)if(mm[o])for(int d=-OHI[o];d<=OHI[o];d++)if(abs(d)>=OLO[o]&&abs(d)<=D&&(v=at(pp+d))>=0)ADD(3+o,X+3*seq[v],mm[o]);
    for(int c=0;c<NB;c++)if(m>>c&1)ADD(NC0+c,ob[c],1);}
  free(cell);}
// One best path for all videos at once against a fixed picture made of the present layout, turned by a given slant. t[i]: where the turned layout puts video i.
// Judged by the rows 1, 2 and 4 above and below, straight, and their means. Only a proposal: the drawn layout that follows is kept if it is more probable.
void realign(int n,const float*x,const float*bg,int W,const int*t,const float*rate,int B,int KM,const unsigned char*hid,int*out){
  int lo=t[0],hi=t[0];for(int i=0;i<n;i++){if(t[i]<lo)lo=t[i];if(t[i]>hi)hi=t[i];} int pad=4*W+B+4,N=hi-lo+1+2*pad; float*A=calloc((size_t)N*3,4);int*c=calloc(N,4);
  for(int i=0;i<n;i++)if(!(hid&&hid[i])){int p=t[i]-lo+pad;c[p]++;for(int k=0;k<3;k++)A[3*p+k]+=x[3*i+k];} for(int p=0;p<N;p++)if(c[p])for(int k=0;k<3;k++)A[3*p+k]/=c[p];
  static const int J[6]={-1,1,-2,2,-4,4};static const float wj[6]={.1f,.1f,.06f,.06f,.03f,.03f};static const float ws[NS]={.3f,.4f,.2f,.1f}; float TT[TB];for(int k=0;k<TB;k++){float z=.5f*(k+.5f),v=0;for(int s=0;s<NS;s++)v+=ws[s]*powf(6.2831853f*SG[s]*SG[s],-1.5f)*expf(-.5f*z*z/(SG[s]*SG[s]));TT[k]=v;}
  int S=2*B+1; float*a=malloc(S*4),*b=malloc(S*4);unsigned char*bk=calloc((size_t)n*S,1); float g[64]; int EM=KM;
  for(int i=0;i<n;i++){ float r=rate[i];for(int k=0;k<=EM;k++)g[k]=logf(.98f*(1-r)*powf(r,k)+.02f*.2f*powf(.8f,k));
    for(int s=0;s<S;s++){int p=t[i]-lo+pad+s-B;float best=-1e30f;int kb=0; if(i==0)best=0; else {int d=t[i]-t[i-1]; for(int k=0;k<=EM;k++){int u=s+d-1-k;if(u<0||u>=S)continue;float v=a[u]+g[k];if(v>best){best=v;kb=k;}}}
      bk[(size_t)i*S+s]=kb; if(best<-1e29f||p<pad/2||p>=N-pad/2){b[s]=-1e30f;continue;}
      if(!(hid&&hid[i])){float nu=.1f*bg[i],de=.1f,m1[3]={0,0,0},m2[3]={0,0,0};int c1=0,c2=0;for(int j=0;j<6;j++){int q=p+J[j]*W;if(q<0||q>=N||!c[q])continue;nu+=wj[j]*TT[(int)dist(x+3*i,A+3*q)];de+=wj[j];c2++;for(int k=0;k<3;k++)m2[k]+=A[3*q+k];if(j<2){c1++;for(int k=0;k<3;k++)m1[k]+=A[3*q+k];}}
        if(c1==2){for(int k=0;k<3;k++)m1[k]/=2;nu+=.25f*TT[(int)dist(x+3*i,m1)];de+=.25f;} if(c2>2){for(int k=0;k<3;k++)m2[k]/=c2;nu+=.25f*TT[(int)dist(x+3*i,m2)];de+=.25f;} best+=logf(nu/de);}
      b[s]=best;} float*z=a;a=b;b=z;}
  int s=0;for(int k=1;k<S;k++)if(a[k]>a[s])s=k; for(int i=n-1;i>=0;i--){out[i]=t[i]+s-B;if(i)s=s+t[i]-t[i-1]-1-bk[(size_t)i*S+s];}
  free(A);free(c);free(a);free(b);free(bk);}
