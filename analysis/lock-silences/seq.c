/* Plays a file as libsndfile plays raw GSM (a piece of 33 bytes that does not begin with 1101 leaves the block before) and writes one class for each piece.
   gcc -O2 -shared -fPIC -o seq.so seq.c -lgsm -lm          Files are data only, never run. */
#include <gsm/gsm.h>
#include <math.h>
#include <string.h>
/* cls: 0 held, 1 changed; quiet: 1 if the block now heard has one unchanging height; level: that height; returns the number of valid pieces */
long seq(const unsigned char*a,long n,double quiet_at,float like,unsigned char*chg,unsigned char*quiet,short*level){
  gsm g=gsm_create(); gsm_signal s[160]; float p[160],q[160]; double ep=0,eq; int qp=1; long i,v=0; int k; short lv=0; memset(p,0,sizeof p); unsigned char f[33];
  for(i=0;i<n;i++){ const unsigned char*b=a+33*i; chg[i]=0;
    if((b[0]>>4)==13){ v++; memcpy(f,b,33); gsm_decode(g,f,s); float d[162]; d[0]=0; for(k=1;k<160;k++) d[k]=(s[k]-s[k-1])/32768.f; d[160]=0;
      eq=0; for(k=0;k<160;k++){ q[k]=((k?d[k-1]:0)+d[k]+d[k+1])/3; eq+=q[k]*q[k]; } eq=sqrt(eq); int qq=eq<quiet_at; double r=0; for(k=0;k<160;k++) r+=p[k]*q[k];
      chg[i]= qq&&qp ? 0 : qq!=qp ? 1 : r/(ep*eq)<like; memcpy(p,q,sizeof p); ep=eq; qp=qq; lv=s[159]; }
    quiet[i]=qp; level[i]=lv; }
  gsm_destroy(g); return v; }
long decode(const unsigned char*a,long n,short*out){ gsm g=gsm_create(); gsm_signal s[160]; long i,v=0; memset(s,0,sizeof s); unsigned char f[33];
  for(i=0;i<n;i++){ if((a[33*i]>>4)==13){ memcpy(f,a+33*i,33); gsm_decode(g,f,s); v++; } memcpy(out+160*i,s,320);} gsm_destroy(g); return v; }
