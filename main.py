import glob
f=glob.glob('/input/*')[0]
s=open(f).read().split()
o=open('/output/'+f[7:-2]+'out','w')
i=1
while s[i:]:
 R,C=map(int,s[i:i+2]);i+=R+2;g='#'.join(s[i-R:i])
 d=[c=='#'for c in g];p=g.index('S');d[p]=1;q=[p]
 for p in q:
  for n in p-1,p+1,p-C-1,p+C+1:
   if 0<=n<len(g)and not d[n]:d[n]=d[p]+1;q+=n,
 print(d[g.index('E')]-1,file=o)
