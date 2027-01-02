from _c10 import *
ex,pr=load('10-04'); assert (len(ex),len(pr))==(12,15)
for n,(q,b) in enumerate(ex,1):
    if n not in(11,12): chain(q,b); assert any(isfac(z) for r in rows(b) if r[0]=='=' for z in r[1:].split('=')),n
x=Symbol('x'); assert factor_list(x**2+5*x+7)[1]==[(x**2+5*x+7,1)]
assert expand((x+3)**2)==x**2+6*x+9 and expand((x+3)**2-4)==x**2+6*x+5
assert expand((x+3)*(x+10))==x**2+13*x+30 and (20+10,20+3,30*23,400+260+30)==(30,23,690,690)
for q,a in pr[:12]: exact(q,a,True)
assert [k for k in range(1,50) if len(factor_list(x**2+k*x+12)[1])>1]==[7,8,13]
assert expand((x+4)**2-6)==x**2+8*x+10 and expand((x+3)*(x+9))==x**2+12*x+27; print('ok')
