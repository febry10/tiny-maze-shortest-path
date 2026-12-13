import os
I=os.environ.get('MAKEFUN_INPUT_DIR')or'/input'
O=os.environ.get('MAKEFUN_OUTPUT_DIR')or'/output'
n=os.listdir(I)[0]
L=open(I+'/'+n).read().split()
t=int(L[0]);p=1;A=[]
while t:
 t-=1
 r,c=map(int,L[p:p+2]);p+=2
 g='#'.join(L[p:p+r]);p+=r
 s=g.find('S');e=g.find('E')
 q=[s];d={s:0};h=0
 while h<len(q):
  x=q[h];h+=1
  for y in(x-1,x+1,x-c-1,x+c+1):
   if 0<=y<len(g) and g[y]!='#' and y not in d:d[y]=d[x]+1;q+=[y]
 A.append(str(d.get(e,-1)))
open(O+'/'+n[:-2]+'out','w').write('\n'.join(A)+'\n')
