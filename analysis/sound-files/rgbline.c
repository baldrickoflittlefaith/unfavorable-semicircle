// Viterbi: values -> characters of lines "r,g,b\r\n" with r,g,b 0..255 and no leading zeros. gcc -O2 -shared -fPIC rgbline.c -o rgbline.so
#include <stdlib.h>
#include <math.h>
#define NS 26
// per field f (0..2) 8 states: 0 digit '0' alone, 1 first '1', 2 first '2', 3 first '3-9', 4 second digit after 1 (or 2 then 0-4), 5 second digit '5' after 2, 6 second digit, no third possible, 7 third digit. 24 CR, 25 LF
static int start(int f,int d){return f*8+(d==0?0:d==1?1:d==2?2:3);}
static int nxt(int s,int c){ // c: 0-9 digit, 10 ',', 11 CR, 12 LF ; 25/after comma handled by caller field
  if(s==24)return c==12?25:-1; if(s==25)return c<10?start(0,c):-1;
  int f=s/8,k=s%8; if(c==10)return f<2?100+f+1:-1; if(c==11)return f==2?24:-1; if(c==12)return -1;
  if(k==1)return f*8+4; if(k==2)return c<5?f*8+4:c==5?f*8+5:f*8+6; if(k==3)return f*8+6; if(k==4)return f*8+7; if(k==5)return c<=5?f*8+7:-1; return -1;}
int decode(const float*v,int n,const double*var,unsigned char*out,double*cost){
  static const int code[13]={48,49,50,51,52,53,54,55,56,57,44,13,10}; int S=28; // 26,27: just read ',' before field 1,2
  double*c=malloc(S*sizeof(double)),*d=malloc(S*sizeof(double)); unsigned char*bs=malloc((size_t)n*S),*bc=malloc((size_t)n*S);
  for(int s=0;s<S;s++)c[s]=0;
  for(int i=0;i<n;i++){double e[13];for(int k=0;k<13;k++){double q=v[i]-code[k];q=q*q;if(q>36)q=36;e[k]=q;}
    for(int s=0;s<S;s++)d[s]=1e300;
    for(int s=0;s<S;s++)for(int k=0;k<13;k++){int t; if(s>=26)t=k<10?start(s-25,k):-1; else {t=nxt(s,k); if(t>=100)t=25+t-100;}
      if(t<0)continue; double q=c[s]+e[k]; if(q<d[t]){d[t]=q;bs[(size_t)i*S+t]=s;bc[(size_t)i*S+t]=k;}}
    double m=1e300;for(int s=0;s<S;s++)if(d[s]<m)m=d[s]; for(int s=0;s<S;s++)c[s]=d[s]-0; if((i&1023)==0){for(int s=0;s<S;s++)c[s]-=m;*cost+=m;}
  }
  int s=0;for(int k=0;k<S;k++)if(c[k]<c[s])s=k; *cost+=c[s];
  for(int i=n-1;i>=0;i--){out[i]=code[bc[(size_t)i*S+s]];s=bs[(size_t)i*S+s];}
  free(c);free(d);free(bs);free(bc);return 0;}
