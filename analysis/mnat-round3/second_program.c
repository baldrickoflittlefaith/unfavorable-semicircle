// Second program, written apart from net.py: .NET Framework's System.Random in 32-bit integers, as published.  Prints Next(limit) n times.  gcc -O2 -fwrapv; ./a.out START LIMIT N
#include <stdio.h>
#include <stdlib.h>
#include <limits.h>
static int inext,inextp,SeedArray[56];
static void Seed(int Seed){int ii,mj,mk,sub=(Seed==INT_MIN)?INT_MAX:abs(Seed);mj=161803398-sub;SeedArray[55]=mj;mk=1;
 for(int i=1;i<55;i++){ii=(21*i)%55;SeedArray[ii]=mk;mk=mj-mk;if(mk<0)mk+=INT_MAX;mj=SeedArray[ii];}
 for(int k=1;k<5;k++)for(int i=1;i<56;i++){SeedArray[i]-=SeedArray[1+(i+30)%55];if(SeedArray[i]<0)SeedArray[i]+=INT_MAX;} inext=0;inextp=21;}
static int InternalSample(){int r,a=inext,b=inextp;if(++a>=56)a=1;if(++b>=56)b=1;r=SeedArray[a]-SeedArray[b];if(r==INT_MAX)r--;if(r<0)r+=INT_MAX;SeedArray[a]=r;inext=a;inextp=b;return r;}
int main(int c,char**v){Seed(atoi(v[1]));int L=atoi(v[2]),n=atoi(v[3]);while(n--)printf("%d\n",(int)(InternalSample()*(1.0/INT_MAX)*L));}
