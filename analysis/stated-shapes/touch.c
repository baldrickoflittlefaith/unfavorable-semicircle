/* touching pairs in neighboring rows, by a side or a corner. X: np pictures of n pixels (0 or 1), n + 3 <= 192. C: nc sets of 3 places; one place is
   left empty before each (n = none). W: nw widths, up to 62. out: for each picture and width the largest number over all sets */
typedef unsigned long long u;
#define AND(d,M) (__builtin_popcountll(a[0]&M[0]&(a[0]>>(d)|a[1]<<(64-(d))))+__builtin_popcountll(a[1]&M[1]&(a[1]>>(d)|a[2]<<(64-(d))))+__builtin_popcountll(a[2]&M[2]&(a[2]>>(d))))
void touch(int np,int n,const unsigned char*X,int nc,const int*C,int nw,const int*W,int*out){
  u all[3]={~0ull,~0ull,~0ull},left[64][3],right[64][3];
  for(int w=0;w<nw;w++) for(int k=0;k<3;k++){ left[w][k]=right[w][k]=0; for(int i=0;i<64;i++){ int x=(64*k+i)%W[w]; if(x) left[w][k]|=1ull<<i; if(x<W[w]-1) right[w][k]|=1ull<<i; } }
  for(int p=0;p<np;p++){ int on[192],m=0; for(int i=0;i<n;i++) if(X[p*n+i]) on[m++]=i;
    for(int c=0;c<nc;c++){ const int*k=C+3*c; u a[3]={0,0,0}; for(int j=0;j<m;j++){ int i=on[j]; i+=(on[j]>=k[0])+(on[j]>=k[1])+(on[j]>=k[2]); a[i>>6]|=1ull<<(i&63); }
      for(int w=0;w<nw;w++){ int d=W[w],s=AND(d,all)+AND(d-1,left[w])+AND(d+1,right[w]); if(s>out[p*nw+w]) out[p*nw+w]=s; } } }
}
