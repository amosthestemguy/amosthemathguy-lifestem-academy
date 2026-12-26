from _c10 import *
ex,pr=load('10-06'); assert (len(ex),len(pr))==(11,15)
for q,b in ex[:10]: chain(q,b)
x,d=symbols('x d'); assert solve(2/x-3/(x+2))==[4]
assert simplify(d/20+d/30-d/12)==0 and solve(d/20+d/30-4)==[48]
for q,a in pr[:13]:
    exact(q,a); m=L(mth(a)[0] if '$' in a else a); assert m==cancel(m) or eq(m,cancel(m)) and count_ops(m)<=count_ops(together(cancel(m)))+1,a
assert solve(3/x-5/(x+4))==[6] and solve(d/10+d/15-5)==[30]; print('ok')
