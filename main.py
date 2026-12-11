import os,bisect as B
os.makedirs('/output',exist_ok=1)
for f in os.listdir('/input'):
 if f.endswith('.in'):
  d=list(map(int,open('/input/'+f).read().split()));p=1;o=[]
  for _ in range(d[0]):
   n=d[p];a=d[p+1:p+1+n];p+=n+1;t=[]
   for x in a:i=B.bisect_left(t,x);t[i:i+1]=[x]
   o.append(str(len(t)))
  open('/output/'+f[:-3]+'.out','w').write('\n'.join(o)+'\n')
