// Scores one row of characters: see CHECKS.txt.  gcc -O3 -march=native -shared -fPIC -o pieces.so pieces.c -lm
#include <string.h>
#include <stdint.h>
#include <stdlib.h>
#define NC 40
typedef struct {int32_t read,ver,stride,off,dir,table,np,even,odd,first; float share,margin,whole; int32_t bestpiece;} Rec;
static float T[4][NC][NC], U[NC], LIM[3][4],DI[3][4],TOP[3][4]; static uint8_t FO[256]; static uint8_t CL[257]; static int BAD, MISS, SP, NL;
long long ROWS, PIECES;
void setup(float*t,float*u,float*lim,float*di,float*top,uint8_t*cl,int bad,int miss,int sp,int nl){memcpy(T,t,sizeof T);memcpy(U,u,sizeof U);memcpy(LIM,lim,sizeof LIM);memcpy(DI,di,sizeof DI);memcpy(TOP,top,sizeof TOP);for(int i=0;i<256;i++)FO[i]=i>=65&&i<91?i+32:i;memcpy(CL,cl,257);BAD=bad;MISS=miss;SP=sp;NL=nl;}
// E of one piece. c: classes. dir 0 forwards, 1 backwards
static inline float E(const uint8_t*c,int W,int k,int d,int*cnt){
  float s=0;int n=0;
  for(int i=0;i<W;i++){int a=c[i];if(a==MISS)continue;int j=d?i+1:i-1;   // the character before it in reading order; k says which table
    int p=(j>=0&&j<W)?c[j]:MISS;
    if(a==SP&&(p==SP||p==NL))continue;
    s+=p==MISS?U[a]:T[k-1][p][a];n++;}
  *cnt=n;return n?s/n:-99;}
// out: records kept (cap). best: the record with the highest share in the worse half, bestm: highest margin. returns number of new records
static int one(const uint16_t*b,const uint8_t*c,long n,int read,int ver,int s,int off,Rec*out,int cap,int*nout,Rec*best,Rec*bestm){
  int W=n>=256?128:n>=128?64:32,wi=n>=256?0:n>=128?1:2; if(n<64)return 0; long np=n/W; long ok=0,seen=0; int nt=s==1?4:1;
  Rec r[8];for(int q=0;q<nt*2;q++){memset(&r[q],0,sizeof(Rec));r[q].read=read;r[q].ver=ver;r[q].stride=s;r[q].off=off;r[q].dir=q&1;r[q].table=(q>>1)+1;r[q].np=np;r[q].first=-1;r[q].margin=-99;}
  for(long p=0;p<np;p++){const uint8_t*x=c+p*W;const uint16_t*y=b+p*W;int g=0,m=0;for(int i=0;i<W;i++){g+=(x[i]!=BAD);m+=x[i]==MISS;}
    g-=m;ok+=g;seen+=W-m;PIECES++;
    if(W-m<24||g<.85f*(W-m))continue;
    uint8_t h[256]={0};int di=0,tp=0;for(int i=0;i<W;i++)if(y[i]<256){int z=FO[y[i]];if(!h[z]++)di++;}for(int i=0;i<256;i++)if(i!=32&&h[i]>tp)tp=h[i];
    for(int q=0;q<nt*2;q++){if(di<DI[wi][q>>1]||tp>TOP[wi][q>>1]*(W-m))continue;int cn;float e=E(x,W,(q>>1)+1,q&1,&cn);if(cn<24)continue;float mg=e-LIM[wi][q>>1];
      if(mg>r[q].margin){r[q].margin=mg;r[q].bestpiece=p;}
      if(mg>=0){if(p&1)r[q].odd++;else r[q].even++;if(r[q].first<0)r[q].first=p;}}}
  float wh=seen?(float)ok/seen:0;ROWS+=nt*2;
  for(int q=0;q<nt*2;q++){r[q].whole=wh;float a=(float)r[q].even/((np+1)/2),o=np>1?(float)r[q].odd/(np/2):0;r[q].share=a<o?a:o;
    if(r[q].share>best->share)*best=r[q]; if(r[q].margin>bestm->margin)*bestm=r[q];
    if(r[q].even&&r[q].odd){if(*nout<cap)out[*nout]=r[q];(*nout)++;}}
  return 0;}
static uint16_t *B,*B2;static uint8_t*C;static long CAPN;
static void all(const uint16_t*b,long n,int read,int ver,Rec*out,int cap,int*nout,Rec*best,Rec*bestm){
  static const int S[5]={1,2,3,4,6};
  for(int z=0;z<5;z++){int s=S[z];for(int o=0;o<s;o++){long m=0;const uint16_t*w=b;if(s==1)m=n;else{for(long i=o;i<n;i+=s)B2[m++]=b[i];w=B2;}
    for(long i=0;i<m;i++)C[i]=CL[w[i]];one(w,C,m,read,ver,s,o,out,cap,nout,best,bestm);}}}
// lines[0..3]: line ends, commonest gap, share of it, printable
int row(const uint16_t*b,long n,int read,Rec*out,int cap,int*nout,Rec*best,Rec*bestm,float*lines){
  if(n>CAPN){free(B);free(B2);free(C);CAPN=n+16;B=malloc(CAPN*2);B2=malloc(CAPN*2);C=malloc(CAPN);}
  long h[257]={0};for(long i=0;i<n;i++)h[b[i]]++;
  int m=0;for(int i=1;i<256;i++)if(h[i]>h[m])m=i;long v=n-h[256];long pr=0;for(int i=0;i<256;i++)if(CL[i]!=BAD)pr+=h[i];
  lines[3]=v?(float)pr/v:0;lines[0]=lines[1]=lines[2]=0;
  if(v&&pr>=.8*v){static int g[4096];memset(g,0,sizeof g);long last=-1;int t=0;for(long i=0;i<n;i++)if(b[i]==10||b[i]==13){if(last>=0&&i-last>1&&i-last<4096){g[i-last]++;t++;}last=i;}
    int a=0;for(int i=2;i<4096;i++)if(g[i]>g[a])a=i;lines[0]=t;lines[1]=a;lines[2]=t?(float)g[a]/t:0;}
  all(b,n,read,0,out,cap,nout,best,bestm);
  if(v&&h[m]>=.1*v){long k=0;for(long i=0;i<n;i++){if(b[i]==m){if(!k||B[k-1]!=32)B[k++]=32;}else B[k++]=b[i];}
    all(B,k,read,1,out,cap,nout,best,bestm);k=0;for(long i=0;i<n;i++)if(b[i]!=m)B[k++]=b[i];all(B,k,read,2,out,cap,nout,best,bestm);}
  return m;}
// short marks: g[i] 0 black, 1 white, 2 grey. writes (start, length, variant) and returns how many runs of 4 or more printable
int marks(const uint8_t*g,long n,int*out,int cap){int k=0;for(int v=0;v<4;v++)for(long s=0;s<9;s++){int run=0;long st=0;for(long i=s;i<=n;i+=9){int c=-1;if(i+9<=n&&g[i]==2){c=0;for(int j=1;j<9;j++){int x=g[i+j];if(x>1){c=-1;break;}if(v&1)x^=1;c|=x<<((v&2)?j-1:8-j);}}
   if(c>=32&&c<127){if(!run)st=i;run++;}else{if(run>=4){if(k<cap){out[3*k]=st;out[3*k+1]=run;out[3*k+2]=v;}k++;}run=0;}}}return k;}
