import os
I=os.environ.get('MAKEFUN_INPUT_DIR','/input')
O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
n=os.listdir(I)[0]
L=open(I+'/'+n).read().split()
p=1;A=[]
for _ in range(int(L[0])):
 r,c=map(int,L[p:p+2]);p+=2
 g='#'.join(L[p:p+r]);p+=r
 s,e=map(g.find,'SE')
 f={s};v=f;d=0
 while f:
  if e in f:break
  f={y for x in f for y in(x-1,x+1,x-c-1,x+c+1)if 0<=y<len(g)and g[y]!='#'and y not in v};v|=f;d+=1
 else:d=-1
 A+=str(d),
open(O+'/'+n[:-2]+'out','w').write('\n'.join(A)+'\n')
