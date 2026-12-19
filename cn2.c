#include<stdio.h> 
#include<conio.h> 
#include<string.h> 
void main()
{
char s[20][20];
int  x[50],i,n; 
clrscr();
printf("\n Enter the no.of frames to send \n"); scanf("%d",&n);
for(i=0;i<n;i++)
{
printf("\n Enter the data in frame : %d \n",i); scanf("%s",s[i]);
}
for(i=0;i<n;i++)
{
x[i]=strlen(s[i]);
x[i]=x[i]+1;
}
printf(" \n After Charcater count : \n"); for(i=0;i<n;i++)
{
printf("%d%s",x[i],s[i]);
}
getch();
}

