import re
def ap(fn,L):
    s=open(fn).read()
    for a,b in L:
        assert s.count(a)>=1,(fn,a); s=s.replace(a,b)
    open(fn,'w').write(s)
