/* score of every drawing against one set of measured shapes.  gcc -O3 -march=native -ffast-math -shared -fPIC score.c -o WORK/score.so -lm
 T: m drawings x n signs x 4 ink; R: k shapes x 4 levels; contrast 40 to 216 in 12 steps; polarity 0 dark on light, 1 light on dark (232 less contrast x (1 - ink)).
 out: per drawing best S, contrast, polarity, joined signs; and best one-sided O */
#include <math.h>
void score(const float*T,int m,int n,const float*R,int k,float*S,float*C,int*P,float*J,float*O){
 for(int i=0;i<m;i++){const float*t=T+i*n*4;float d2[128][128];S[i]=O[i]=1e9;
  for(int a=0;a<n;a++)for(int b=0;b<n;b++){float s=0;for(int j=0;j<4;j++){float e=t[a*4+j]-t[b*4+j];s+=e*e;}d2[a][b]=s;}
  for(int g=0;g<12;g++){float c=40+16*g,lim=400/(c*c),w[128],sw=0;for(int a=0;a<n;a++){int q=0;for(int b=0;b<n;b++)q+=d2[a][b]<lim;w[a]=1.f/q;sw+=w[a];}
   for(int p=0;p<2;p++){float mr[64],s2=0,s1=0;for(int r=0;r<k;r++)mr[r]=1e9;
    for(int a=0;a<n;a++){float ma=1e9;for(int r=0;r<k;r++){float s=0;for(int j=0;j<4;j++){float v=232-c*(p?1-t[a*4+j]:t[a*4+j])-R[r*4+j];s+=v*v;}if(s<ma)ma=s;if(s<mr[r])mr[r]=s;}s2+=w[a]*ma;}
    for(int r=0;r<k;r++)s1+=mr[r];s1/=k;s2/=sw;float s=sqrtf((s1+s2)/2),o=sqrtf(s1);if(s<S[i]){S[i]=s;C[i]=c;P[i]=p;J[i]=sw;}if(o<O[i])O[i]=o;}}}}
