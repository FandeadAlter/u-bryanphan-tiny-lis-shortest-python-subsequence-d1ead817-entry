import glob,bisect
f,=glob.glob('/input/*')
d=map(int,open(f).read().split()[1:])
o=open('/output'+f[6:-2]+'out','w')
for n in d:
 t=[]
 while n:n-=1;x=next(d);t[(i:=bisect.bisect(t,x-1)):i+1]=x,
 print(len(t),file=o)