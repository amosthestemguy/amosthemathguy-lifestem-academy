# truth tables by code: col(f) gives the column for rows TT, TF, FT, FF
from itertools import product
R2=list(product([True,False],repeat=2));R3=list(product([True,False],repeat=3))
imp=lambda a,b:(not a) or b
T1=lambda v:'T' if v else 'F'
col=lambda f:', '.join(T1(f(p,q)) for p,q in R2)
eqv=lambda f,g,R=R2:all(bool(f(*r))==bool(g(*r)) for r in R)
taut=lambda f,R=R2:all(f(*r) for r in R)
valid=lambda prem,c,R=R2:taut(lambda *r:imp(all(p(*r) for p in prem),c(*r)),R)
