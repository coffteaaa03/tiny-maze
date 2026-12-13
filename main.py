import os;e=os.getenv;f,=os.listdir(d:=e('MAKEFUN_INPUT_DIR','/input'));a=open(d+'/'+f).read().split()[1:];n=''
while a:
 r,w=int(a[0]),int(a[1])+1;g='#'.join(a[2:2+r])+'#'*w;a=a[2+r:];q=[s:=g.find('E')];t=g.find('S');v={s:0}
 for i in q:
  for j in i-w,i+w,i+1,i-1:
   if g[j]>'#'and j not in v:v[j]=v[i]+1;q+=j,
 n+=f'{v.get(t,-1)}\n'
open(e('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w').write(n)