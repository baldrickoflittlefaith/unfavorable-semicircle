/* Read the hidden numbers from the faint colours above the bars.
   Model: 37 dark boxes, i = 2..38, drawn in order over a white field, later over earlier. Box i covers columns i to 2i-2, from the top down to height u[i], in one flat shade.
   Fit: least squares on brightness, one number changed at a time, until nothing improves (at most 8 rounds). Numbers never go below what the bars allow, and those the bars fix stay fixed.
   Pixels beside white are skipped (compression ringing).
   Then, for each of u8 u19 u7 u20 and each value 0..38 allowed: hold it there, fit all the others again (2 rounds), and note the misfit. u7 and u20 are fillers, for comparison.
   in : NAME.y (uint16, 50x50 per reading, x64), NAME.low (37 bytes per reading, the bar limits), NAME.exact (37 bytes, 1 = fixed by the bars)
   out: per reading: 37 bytes fitted u, then 4 x 39 floats of misfit (1e9 = not allowed)
   use: boxes NAME FIRST LAST OUT */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static double A[51][40]; static int M[51][40]; /* running sums over heights 1..h of usable pixels, per column */
static int u[39], lo[39], fx[39]; static double S[39]; static int N[39];
static inline void col(int x,int sg){ int top=x<38?x:38, bot=38, li=(x+1)/2+1; for(int i=top;i>=li&&bot>0;i--) if(u[i]<bot){ S[i]+=sg*(A[x][bot]-A[x][u[i]]); N[i]+=sg*(M[x][bot]-M[x][u[i]]); bot=u[i]; } }
static inline double gain(void){ double g=0; for(int i=2;i<=38;i++) if(N[i]>0) g+=S[i]*S[i]/N[i]; return g; }
static void all(void){ memset(S,0,sizeof S); memset(N,0,sizeof N); for(int x=2;x<=50;x++) col(x,1); }
static double fit(int hold,int rounds){ all(); double G=gain(); double S0[39]; int N0[39];
  for(int p=0;p<rounds;p++){ int ch=0; for(int i=38;i>=2;i--) if(!fx[i]&&i!=hold){ int o=u[i],best=o,e=2*i-2<50?2*i-2:50; double B=G;
      for(int x=i;x<=e;x++) col(x,-1); memcpy(S0,S,sizeof S); memcpy(N0,N,sizeof N);
      for(int k=lo[i];k<=38;k++){ if(k==o) continue; u[i]=k; for(int x=i;x<=e;x++) col(x,1); double z=gain(); if(z>B+1e-6) B=z,best=k; memcpy(S,S0,sizeof S); memcpy(N,N0,sizeof N); }
      u[i]=best; for(int x=i;x<=e;x++) col(x,1); if(best!=o) ch=1,G=B; } if(!ch) break; }
  return G; }
int main(int c,char**v){ char f[600]; sprintf(f,"%s.y",v[1]); FILE*Y=fopen(f,"rb"); sprintf(f,"%s.low",v[1]); FILE*L=fopen(f,"rb"); sprintf(f,"%s.exact",v[1]); FILE*E=fopen(f,"rb");
  long a=atol(v[2]), b=atol(v[3]); FILE*O=fopen(v[4],"wb"); fseek(Y,a*5000,0); fseek(L,a*37,0); fseek(E,a*37,0);
  unsigned short y[2500]; unsigned char l[37], e[37];
  for(long r=a;r<b;r++){ if(fread(y,2,2500,Y)!=2500||fread(l,1,37,L)!=37||fread(e,1,37,E)!=37) break;
    int bar[52]; bar[1]=38; bar[51]=0; for(int i=2;i<=38;i++) lo[i]=l[i-2], fx[i]=e[i-2], u[i]=lo[i];
    for(int x=2;x<=50;x++){ bar[x]=38; for(int i=(x+1)/2+1;i<=x&&i<=38;i++) if(lo[i]<bar[x]) bar[x]=lo[i]; }
    double Q=0; for(int x=2;x<=50;x++){ int m=bar[x]; if(bar[x-1]>m) m=bar[x-1]; if(x<50&&bar[x+1]>m) m=bar[x+1]; A[x][0]=0; M[x][0]=0;
      for(int h=1;h<=38;h++){ int ok=h>m+1; double d=y[(38-h)*50+x-1]/64.-26; A[x][h]=A[x][h-1]+(ok?d:0); M[x][h]=M[x][h-1]+ok; if(ok) Q+=d*d; } }
    double G=fit(0,8); int s[39]; memcpy(s,u,sizeof u);
    unsigned char o[37]; for(int i=2;i<=38;i++) o[i-2]=u[i]; fwrite(o,1,37,O);
    int w[4]={8,19,7,20}; for(int j=0;j<4;j++){ float g[39]; int i=w[j]; for(int k=0;k<39;k++){ if(k<lo[i]||(fx[i]&&k!=lo[i])) g[k]=1e9; else { memcpy(u,s,sizeof u); u[i]=k; g[k]=Q-(k==s[i]?G:fit(i,2)); } } fwrite(g,4,39,O); } }
  fclose(O); return 0; }
