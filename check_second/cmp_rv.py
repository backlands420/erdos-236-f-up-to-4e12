# compares f236r (chunks R_1..R_3) with rv windows over [1e12, 4e12): histogram m>=12 and the full list of n with f>=21
import re, glob, sys
from collections import Counter
def parse(files):
    H=Counter(); hits=set()
    for f in files:
        for l in open(f):
            m=re.match(r'm=(\d+) count=(\d+)',l)
            if m: H[int(m[1])]+=int(m[2])
            m=re.match(r'HIT n=(\d+) f=(\d+)',l)
            if m: hits.add((int(m[1]),int(m[2])))
    return H,hits
A,ha=parse(['R_1.txt','R_2.txt','R_3.txt'])
W=sorted(glob.glob('rvout/w_*.txt')); done=[w for w in W if glob.glob(w+'.done')]
B,hb=parse(done)
lo=min(int(re.findall(r'w_(\d+)',w)[0]) for w in done); hi=max(int(re.findall(r'w_(\d+)',w)[0]) for w in done)+4000000000
print('rv windows done',len(done),'of 750')
if len(done)==750:
    print('histogram equal (m>=12):', {m:A[m] for m in A if m>=12}=={m:B[m] for m in B if m>=12})
    print('f>=21 lists equal:', ha==hb, len(ha), len(hb))
    print({m:(A[m],B[m]) for m in sorted(set(A)|set(B)) if m>=12})
else:
    sub=set(x for x in ha if any(int(re.findall(r'w_(\d+)',w)[0])<x[0]<int(re.findall(r'w_(\d+)',w)[0])+4000000000 for w in done))
    print('partial: f>=21 in done windows equal:', sub==hb, len(sub), len(hb))
