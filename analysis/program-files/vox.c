/* VOX ADPCM (OKI, 12 bit) of whole files, high half byte first, as libsndfile reads it; state set back at each file start. gcc -O2 -shared -fPIC -o vox.so vox.c */
static const short S[49]={16,17,19,21,23,25,28,31,34,37,41,45,50,55,60,66,73,80,88,97,107,118,130,143,157,173,190,209,230,253,279,307,337,371,408,449,494,544,598,658,724,796,876,963,1060,1166,1282,1411,1552};
static const signed char A[8]={-1,-1,-1,-1,2,4,6,8};
void vox(const unsigned char*b,long n,float*o){int p=0,i=0;for(long k=0;k<2*n;k++){int c=k&1?b[k>>1]&15:b[k>>1]>>4,s=S[i],d=s>>3;if(c&1)d+=s>>2;if(c&2)d+=s>>1;if(c&4)d+=s;p+=c&8?-d:d;if(p>2047)p=2047;if(p<-2048)p=-2048;i+=A[c&7];if(i<0)i=0;if(i>48)i=48;o[k]=p/16.f;}}
