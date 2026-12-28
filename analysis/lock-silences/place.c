/* Lays a list of changed and silent blocks on every place of a file's list.   gcc -O3 -march=native -shared -fPIC -o place.so place.c -lm */
#include <math.h>
#include <stdlib.h>
#include <string.h>
static double phi(double n,double x,double a,double b){ double d=(n*a-a*a)*(n*b-b*b); return d>0?(n*x-a*b)/sqrt(d):0; }
/* lc,ls: the list's 0/1 arrays of n blocks; fc,fs: the file's, m blocks; least: smallest overlap. out: best J, its place, its phi of changes, phi of silence, overlap; best C (changes alone), its place, overlap */
void place(const unsigned char*lc,const unsigned char*ls,long n,const unsigned char*fc,const unsigned char*fs,long m,long least,double*out){
  long lo=least-n,hi=m-least,P=hi-lo+1,i,k,p; for(i=0;i<8;i++) out[i]=0; if(P<1) return; int nc=0,ni=0; int*pc=malloc(4*(n+1)),*a=malloc(4*(n+2)),*z=malloc(4*(n+2));
  int*Lc=calloc(n+1,4),*Ls=calloc(n+1,4),*Fc=calloc(m+1,4),*Fs=calloc(m+1,4),*h=calloc(P,4);
  for(i=0;i<n;i++){ Lc[i+1]=Lc[i]+lc[i]; Ls[i+1]=Ls[i]+ls[i]; if(lc[i]) pc[nc++]=i; if(ls[i]&&(!i||!ls[i-1])) a[ni]=i; if(ls[i]&&(i==n-1||!ls[i+1])) z[ni++]=i+1; }
  for(i=0;i<m;i++){ Fc[i+1]=Fc[i]+fc[i]; Fs[i+1]=Fs[i]+fs[i]; }
  for(i=0;i<m;i++) if(fc[i]) for(k=0;k<nc;k++){ p=i-pc[k]-lo; if(p>=0&&p<P) h[p]++; }
  for(p=lo;p<=hi;p++){ long s=p<0?-p:0,e=n<m-p?n:m-p; double N=e-s,A=Lc[e]-Lc[s],B=Fc[p+e]-Fc[p+s]; if(B<8||A<4) continue; double c=phi(N,h[p-lo],A,B);
    if(c>out[5]){ out[5]=c; out[6]=p; out[7]=N; } double As=Ls[e]-Ls[s],Bs=Fs[p+e]-Fs[p+s],q=0;
    if(As>0&&Bs>0&&(c+sqrt(fmin(As*(N-Bs),Bs*(N-As))/fmax(1,fmax(As*(N-Bs),Bs*(N-As)))))/2>out[0]){ long x=0; for(k=0;k<ni;k++){ long u=a[k]<s?s:a[k],v=z[k]>e?e:z[k]; if(v>u) x+=Fs[p+v]-Fs[p+u]; } q=phi(N,x,As,Bs); }
    double J=(c+q)/2; if(J>out[0]){ out[0]=J; out[1]=p; out[2]=c; out[3]=q; out[4]=N; } }
  free(pc);free(a);free(z);free(Lc);free(Ls);free(Fc);free(Fs);free(h); }
