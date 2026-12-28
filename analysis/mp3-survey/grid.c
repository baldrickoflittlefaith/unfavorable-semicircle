// The sums of measure.grid (../love-sound), in C.  gcc -O3 -march=native -ffast-math -shared -fPIC -o grid.so grid.c -lm
#include <math.h>
#include <stdlib.h>
#include <string.h>
// x: samples; G: blocks; C: 512 window; M: 32x64; T: 36x18; CS, CA: 8; v: 576 out
void grid(const float*x,int G,const float*C,const float*M,const float*T,const float*CS,const float*CA,double*v){
  int n=18*(G+3); float*S=malloc(sizeof(float)*32*n),*X=aligned_alloc(64,sizeof(float)*576);
  for(int p=0;p<32;p++){
    for(int s=0;s<n;s++){ float a[64]; memset(a,0,sizeof a); const float*y=x+p+32*s+511;
      for(int k=0;k<8;k++) for(int i=0;i<64;i++) a[i]+=y[-(64*k+i)]*C[64*k+i];
      for(int b=4;b<28;b++){ float t=0; for(int i=0;i<64;i++) t+=a[i]*M[64*b+i]; S[b*n+s]=t; } }
    for(int q=0;q<18;q++){ double sum=0;
      for(int g=0;g<G;g++){ int o=q+18*g;
        for(int b=4;b<28;b++){ const float*z=S+b*n+o; float f[18]; float w[36]; float*X_=X+18*b;
          for(int t=0;t<36;t++) w[t]=z[t]; if(b&1) for(int t=1;t<36;t+=2) w[t]=-w[t];
          for(int i=0;i<18;i++){ float r=0; for(int t=0;t<36;t++) r+=w[t]*T[36*i+t]; f[i]=r; }
          memcpy(X_,f,sizeof f); }
        for(int b=4;b<27;b++) for(int j=0;j<8;j++){ float*u=X+18*b+17-j,*d=X+18*(b+1)+j,U=*u,D=*d; *u=U*CS[j]+D*CA[j]; *d=D*CS[j]-U*CA[j]; }
        float l=0; for(int i=96;i<480;i++) l+=logf(fabsf(X[i])+1e-7f); sum+=l; }
      v[p+32*q]=-sum/((double)G*384); } }
  free(S); free(X); }
