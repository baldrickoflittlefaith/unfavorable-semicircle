// bon[i]: log-likelihood bonus for a gap just before video i (upload times; zeros = picture only).
// Copy of analysis/layout/align.c, forward pass only, with mask hid[i]: a hidden video costs nothing and is never a pattern for later ones.
// Lossy raster alignment. Video i sits at position i+g(i); g never decreases. gcc -O3 -march=native -ffast-math -shared -fPIC
#include <stdlib.h>
#include <string.h>
#include <math.h>
static double viterbi(int n,int G,int KM,const float*pen,const float*bon,const float*em,unsigned char*bk,int*g){
  double*c=malloc(G*sizeof(double)); for(int s=0;s<G;s++)c[s]=s?1e18:0;
  for(int i=0;i<n;i++){ for(int s=G-1;s>=0;s--){double b=1e300;int bk0=0;for(int k=0;k<=KM&&k<=s;k++){double v=c[s-k]+(i?pen[k]-(k?bon[i]:0):(k?1e18:0));if(v<b){b=v;bk0=k;}}
      c[s]=b+em[(size_t)i*G+s];bk[(size_t)i*G+s]=bk0;} }
  int s=0;for(int j=1;j<G;j++)if(c[j]<c[s])s=j; double r=c[s];
  for(int i=n-1;i>=0;i--){g[i]=s;s-=bk[(size_t)i*G+s];} free(c);return r;}
// forward decode with per-survivor templates from K rows above
double forward(int n,const float*x,int W,int K,int G,int KM,const float*pen,const float*bon,float cap,float dec,float side,float none,int*g,const unsigned char*hid){
  int M=(K+1)*W; int*h=malloc((size_t)G*M*sizeof(int)); memset(h,255,(size_t)G*M*sizeof(int));
  double*c=malloc(G*sizeof(double)); for(int s=0;s<G;s++)c[s]=s?1e18:0; unsigned char*bk=malloc((size_t)n*G);
  for(int i=0;i<n;i++) for(int s=G-1;s>=0;s--){
    double b=1e300;int kb=0;for(int k=0;k<=KM&&k<=s;k++){double v=c[s-k]+(i?pen[k]-(k?bon[i]:0):(k?1e18:0));if(v<b){b=v;kb=k;}}
    int*H=h+(size_t)s*M; if(b>1e17){c[s]=1e18;bk[(size_t)i*G+s]=0;continue;}
    if(kb)memcpy(H,h+(size_t)(s-kb)*M,M*sizeof(int));
    int p=i+s; for(int k=1;k<=kb;k++)H[((p-k)%M+M)%M]=-1;
    float w=0,t[3]={0,0,0},wr=1; for(int r=1;r<=K;r++,wr*=dec)for(int d=-1;d<=1;d++){int q=p-r*W+d;if(q<0)continue;int v=H[q%M];if(v<0)continue;float ww=wr*(d?side:1);if(ww<=0)continue;w+=ww;for(int a=0;a<3;a++)t[a]+=ww*x[3*v+a];}
    float e=none; if(w>0){e=0;for(int a=0;a<3;a++){float z=x[3*i+a]-t[a]/w;e+=z*z;} if(e>cap)e=cap;} if(hid[i])e=0;
    c[s]=b+e; bk[(size_t)i*G+s]=kb; H[p%M]=hid[i]?-1:i; }
  int s=0;for(int j=1;j<G;j++)if(c[j]<c[s])s=j; double r=c[s];
  for(int i=n-1;i>=0;i--){g[i]=s;s-=bk[(size_t)i*G+s];} free(h);free(c);free(bk);return r;}
