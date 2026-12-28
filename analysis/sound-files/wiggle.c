/* The fastest wiggle (up, down, up, down on neighbouring bytes) is lost in the sound and comes back as an added a(n)*(-1)^n with a slowly
   changing a. Viterbi over a (steps of 0.25, -10..10): cost = squared distance to the nearest allowed byte (capped at 4) + a charge for
   changing a. Any allowed set can be given; nothing is assumed about order.  gcc -O2 -shared -fPIC wiggle.c -o wiggle.so */
#include <stdlib.h>
#include <math.h>
#define NS 81
void wiggle(const float*v,long n,const unsigned char*allowed,float move,unsigned char*out,float*amp){
  int near[1024]; for(int q=0;q<1024;q++){double x=q/2.0-128,best=1e9;for(int b=0;b<256;b++)if(allowed[b]&&fabs(x-b)<best){best=fabs(x-b);near[q]=b;}}
  double c[NS],d[NS]; unsigned char*bp=malloc((size_t)n*NS); for(int s=0;s<NS;s++)c[s]=0;
  for(long i=0;i<n;i++){ double sg=(i&1)?-1:1, m=1e300;
    for(int s=0;s<NS;s++){ double best=c[s];int from=s; for(int k=-2;k<=2;k++){int t=s+k; if(k&&t>=0&&t<NS){double q=c[t]+move*k*k; if(q<best){best=q;from=t;}}}
      double x=v[i]-sg*(s-40)*0.25; int q=(int)floor((x+128)*2+.5); q=q<0?0:q>1023?1023:q; double e=x-near[q]; e*=e; if(e>4)e=4;
      d[s]=best+e; bp[(size_t)i*NS+s]=from; if(d[s]<m)m=d[s]; }
    for(int s=0;s<NS;s++)c[s]=d[s]-m; }
  int s=0; for(int k=1;k<NS;k++)if(c[k]<c[s])s=k;
  for(long i=n-1;i>=0;i--){ double sg=(i&1)?-1:1, a=(s-40)*0.25, x=v[i]-sg*a; int q=(int)floor((x+128)*2+.5); q=q<0?0:q>1023?1023:q; out[i]=near[q]; amp[i]=a; s=bp[(size_t)i*NS+s]; }
  free(bp); }
