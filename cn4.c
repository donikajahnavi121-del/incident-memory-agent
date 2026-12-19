#include<stdlib.h> 
#define infinity 999
void dij(int n,int s,int cost[10][10],int dist[10])
{
int i,j,count,k,flag[10],min; for(i=1;i<=n;i++)
{
flag[i]=0; dist[i]=cost[s][i];
}
count=2; while(count<=n)
{
min=infinity; for(k=1;k<=n;k++) if(dist[k]<min && !flag[k])
{
min=dist[k]; j=k;
}
flag[j]=1; count++;
for(k=1;k<=n;k++) if((dist[j]+cost[j][k]<dist[k]) && !flag[k])
dist[k]=dist[j]+cost[j][k];
}
}
void main()
{
int n,s,d,i,j,cost[10][10],dist[10]; 
printf("\n Enter the no.of nodes"); scanf("%d",&n);
printf("\n Enter the cost matrix"); for(i=1;i<=n;i++) for(j=1;j<=n;j++)
{
printf(" Cost of node[%d] to node [%d] is:",i,j); scanf("%d",&cost[i][j]);
if(cost[i][j]==0) cost[i][j]=infinity;
}
printf("Enter source node"); scanf("%d",&s);
printf("Enter destination node"); scanf("%d",&d);
dij(n,s,cost,dist);
printf("\n shortest path:\n");
printf("%d->%d,cost=%d\n",s,d,dist[d]); 
}
