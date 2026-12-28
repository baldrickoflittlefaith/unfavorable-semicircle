#include "common.h"
#include "gens.h"
int main(){MT m;mt_genrand(&m,1);m.php=1;for(int i=0;i<3;i++)printf("%u ",mt_next(&m)>>1);puts("");}
