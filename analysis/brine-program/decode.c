// decode.c: most likely rising series of addresses (steps of 8, 65,536 a turn) for the function table. In: rows x 6 floats (begin low, middle; end-of-the-row-before low, middle; error low, error middle). Out: int32 address/8, counted on over the turns.
// A first form allowed only steps of 16 and at least one step a row; on node.exe's own table it ran ahead of the truth (8% right), so it was replaced.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define S 8192
#define M 2048
#define T(q,mu,sg) (-0.5f*fminf(((q)-(mu))*((q)-(mu))/((sg)*(sg)),14))
int main(int c,char**v){int n=atoi(v[3]);float*o=malloc(n*24L);FILE*f=fopen(v[1],"rb");if(fread(o,24,n,f)!=n)return 1;fclose(f);
 static float lp[M+1];double z=0;for(int d=0;d<=M;d++)z+=1/pow(d+12,2.0);for(int d=0;d<=M;d++)lp[d]=-2.0*log(d+12)-log(z);
 static float al[S];for(int s=0;s<S;s++)al[s]=(s&1)?-1.6f:0;
 float*G=malloc((long)n*S*4);static float a[2*S],e[S],g[S];
 for(int i=0;i<n;i++){float*x=o+6*i;
  for(int s=0;s<S;s++){float l=(s&31)*8,m=s>>5;float el=l>=8?l-4:(l?l:244),em=l>=8?m:(m?m-.8f:200);e[s]=T(x[0],l,x[4])+T(x[2],el,x[4]+3)+T(x[1],m,x[5])+T(x[3],em,x[5]+1)+al[s];}
  if(!i)memcpy(g,e,sizeof g);
  else{for(int s=0;s<S;s++)a[s]=a[s+S]=g[s];static float best[S];for(int s=0;s<S;s++)best[s]=-1e30f;
   for(int d=0;d<=M;d++){float*p=a+S-d,l=lp[d];for(int s=0;s<S;s++){float t=p[s]+l;best[s]=t>best[s]?t:best[s];}}
   float mx=-1e30;for(int s=0;s<S;s++){g[s]=best[s]+e[s];if(g[s]>mx)mx=g[s];}for(int s=0;s<S;s++)g[s]-=mx;}
  memcpy(G+(long)i*S,g,S*4);}
 int s=0;for(int i=0;i<S;i++)if(g[i]>g[s])s=i;int*r=malloc(n*4L);long t=0;
 for(int i=n-1;i>=0;i--){r[i]=(int)t+s;if(i){float*p=G+(long)(i-1)*S,bb=-1e30;int d=0;for(int k=0;k<=M;k++){float q=p[(s-k+S)&(S-1)]+lp[k];if(q>bb){bb=q;d=k;}}int q=s-d;if(q<0){t-=S;q+=S;}s=q;}}
 int r0=r[0]&~(S-1);for(int i=0;i<n;i++)r[i]-=r0;f=fopen(v[2],"wb");fwrite(r,4,n,f);fclose(f);return 0;}
