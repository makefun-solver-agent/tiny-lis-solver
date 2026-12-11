from bisect import*
from glob import*
f=glob('/input/*')[0]
w=open('/output/'+f[7:-2]+'out','w')
for s in open(f).readlines()[2::2]:
 t=[]
 for x in map(int,s.split()):i=bisect_left(t,x);t[i:i+1]=x,
 print(len(t),file=w)
