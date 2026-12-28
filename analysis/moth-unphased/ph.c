// The phaser, forwards and backwards, sample by sample. gcc -O3 -march=native -shared -fPIC -o ph.so ph.c -lm
#include <math.h>
static double PF=.000997,PP=.35,PD=97.09,PT=361.83;
void setcourse(double f,double p,double d,double t){PF=f;PP=p;PD=d;PT=t;}
static double g_at(double t){double L=(1+cos(2*M_PI*PF*(PT-fabs(t-PT))+PP*M_PI/180))/2;return 1-PD/255*expm1(4*L)/expm1(4);}
double gain(double t){return g_at(t);}
// y = wet*a+(1-wet)*x ; a = stages(x+fb*a[-1]); t0: seconds from the start of the stretch; fixed>0: one setting g
void fwd(const float*x,double*y,long n,double fb,double wet,double t0,double fixed,int N){
  double s[64]={0},a=0,g=0;
  for(long i=0;i<n;i++){ if(i%20==0) g=fixed>0?fixed:g_at(t0+i/44100.);
    double m=x[i]+fb*a; for(int j=0;j<N;j++){double o=s[j]; s[j]=g*o+m; m=o-g*s[j];} 
    a=m; y[i]=wet*a+(1-wet)*x[i]; } }
// step 1 of the inverse for wet=1: b[n] = y[n+1]-fb*stages(y)... : returns v = stages(x) = y - stages(fb*y[-1])
void unloop(const float*y,double*v,long n,double fb,double t0,double fixed,int N){
  double s[64]={0},p=0,g=0;
  for(long i=0;i<n;i++){ if(i%20==0) g=fixed>0?fixed:g_at(t0+i/44100.);
    double m=fb*p; for(int j=0;j<N;j++){double o=s[j]; s[j]=g*o+m; m=o-g*s[j];} v[i]=y[i]-m; p=y[i]; } }
// step 2: undo the stages, running from the end to the beginning, last stage first. s[n]=m+g s[n-1]; o=s[n-1]-g s[n]
void unstage(double*v,long n,double t0,double fixed,int N){
  double s[64]={0},g=0; // s[j] = state s_j[n]; going back: s[n-1]=o[n]+g s[n]; m[n]=s[n]-g s[n-1]
  for(long i=n-1;i>=0;i--){ long b=i-i%20; if(i==n-1||i%20==19) g=fixed>0?fixed:g_at(t0+b/44100.);
    double m=v[i]; for(int j=N-1;j>=0;j--){double q=m+g*s[j]; m=s[j]-g*q; s[j]=q;} v[i]=m; } }
