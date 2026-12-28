#include <stdint.h>
#include <string.h>
/* n odd pixels: pos (place in shared stretch), row, colour bin, rgb. y: L x 3. slides: ns. out: ns x 3 (hits, rows, colours) */
void run(int n,const int32_t*pos,const int32_t*row,const int32_t*bin,const int16_t*rgb,int L,const int16_t*y,int ns,const int32_t*sl,int32_t*out,int32_t*sr,int32_t*sb){
 for(int s=0;s<ns;s++){int h=0,r=0,b=0,k=sl[s];
  for(int i=0;i<n;i++){int p=pos[i]-k;if(p<0)p+=L;const int16_t*q=y+3*p,*g=rgb+3*i;int d=g[0]-q[0];if(d>6||d<-6)continue;d=g[1]-q[1];if(d>6||d<-6)continue;d=g[2]-q[2];if(d>6||d<-6)continue;
   h++;if(sr[row[i]]!=s+1){sr[row[i]]=s+1;r++;}if(sb[bin[i]]!=s+1){sb[bin[i]]=s+1;b++;}}
  out[3*s]=h;out[3*s+1]=r;out[3*s+2]=b;}}
