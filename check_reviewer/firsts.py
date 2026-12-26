import sys,re
L=int(sys.argv[1]); d=open(sys.argv[2],'rb').read(); R=L+2*(len(d)-1)
first={}
for j,v in enumerate(d):
    if v>=12 and v not in first: first[v]=L+2*j
prod={}
for l in open(sys.argv[3]):
    m=re.match(r'm=(\d+) count=\d+ first=(\d+)',l)
    if m: prod[int(m[1])]=int(m[2])
ok=0
for m,n in sorted(prod.items()):
    if n<=R:
        print(m,n,first.get(m),"OK" if first.get(m)==n else "MISMATCH"); ok+=1
    elif m in first: print(m,"MISMATCH: bf finds",first[m],"< prod",n)
print("compared",ok)
