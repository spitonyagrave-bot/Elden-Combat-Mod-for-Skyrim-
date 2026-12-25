// Prueft mp3 mit dem Original-Decoder der Engine. Bauen: gcc -w -DARCH_STRING='"x86_64"' -Imd/code/mp3code -Imd/code -Imd/shared mp3pruefer.c md/code/mp3code/*.c -lm   (md = Movie-Duels-Quelltext 2ee6492)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
char* C_MP3_IsValid(void*,int,int); char* C_MP3_GetUnpackedSize(void*,int,int*,int); char* C_MP3_UnpackRawPCM(void*,int,int*,void*,int);
int main(int c,char**v){int bad=0;for(int i=1;i<c;i++){FILE*f=fopen(v[i],"rb");fseek(f,0,2);int n=ftell(f);rewind(f);char*b=calloc(n+8192,1);fread(b,1,n,f);fclose(f);
 char*e=C_MP3_IsValid(b,n,0);int u=0,w=0;long pk=0;if(!e)e=C_MP3_GetUnpackedSize(b,n,&u,0);if(!e){char*o=calloc(u+20000,1);e=C_MP3_UnpackRawPCM(b,n,&w,o,0);short*s=(short*)o;for(int k=0;k<w/2;k++)if(abs(s[k])>pk)pk=abs(s[k]);free(o);}
 if(e){bad++;printf("FEHLER %s %s\n",v[i],e);}else printf("ok %s ms=%d peak=%ld\n",v[i],(int)(w/2/44.1),pk);free(b);}printf("schlecht %d\n",bad);return 0;}
