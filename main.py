import os;from bisect import*
d="/input/"
f,=os.listdir(d)
a=[*map(int,open(d+f).read().split())]
o=""
p=1
while a[p:]:
 n,t=a[p],[];p+=1
 for x in a[p:p+n]:
  i=bisect_left(t,x);t[i:i+1]=x,
 p+=n;o+=f"{len(t)}\n"
open("/output/"+f[:-3]+".out","w").write(o)