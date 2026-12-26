import sys, random
def isprime(n):
    if n<2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%p==0: return n==p
    d=n-1; s=0
    while d%2==0: d//=2; s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):  # deterministic for n < 3.3e24
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def f(n):
    c=0; k=0
    while (1<<k) < n:
        if isprime(n-(1<<k)): c+=1
        k+=1
    return c
# self-test vs simple sieve
N=200000
sv=bytearray([1])*N; sv[0]=sv[1]=0
for i in range(2,int(N**.5)+1):
    if sv[i]: sv[i*i::i]=bytearray(len(sv[i*i::i]))
assert all(isprime(i)==bool(sv[i]) for i in range(N))
# known a(m) from verified list
for n,m in [(175903906365,23),(344040621375,24),(479434718685,25)]:
    assert f(n)==m,(n,f(n),m)
H=[l.split() for l in open(sys.argv[1])]
H=[(int(a[1][2:]),int(a[2][2:])) for a in H]
big=[h for h in H if h[1]>=24]; small=[h for h in H if h[1]<24]
random.seed(236); samp=random.sample(small,200)
bad=0
for n,m in big+samp:
    v=f(n)
    if v!=m: bad+=1; print("MISMATCH",n,m,v)
print("checked",len(big),"f>=24 and",len(samp),"sampled f=21..23; mismatches",bad)
for n,m in big: print(n,m,f(n),"n mod 3,5,7 =",n%3,n%5,n%7)
