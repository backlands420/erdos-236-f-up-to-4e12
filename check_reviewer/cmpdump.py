import sys
sys.path.insert(0,'/tmp/rev236/my')
exec(open('/tmp/rev236/my/mr.py').read().split('# self-test')[0])
def chk(fn,L):
    d=open(fn,'rb').read(); bad=0
    for j,v in enumerate(d):
        n=L+2*j
        if f(n)!=v: bad+=1; print("bad",n,v,f(n))
    print(fn,len(d),"bad",bad)
chk('d_small.bin',1); chk('d_big.bin',3707213600001)
