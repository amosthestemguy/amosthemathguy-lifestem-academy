from _c10 import *
ex,pr=load('10-01'); assert (len(ex),len(pr))==(18,16)
for n,(q,b) in enumerate(ex[:15],1): chain(q,b.replace(r'2^n\cdot 2^3-2^n','2^n*8-2^n') if n==15 else b)
fac=[L(r[1:]) for q,b in ex[7:13] for r in rows(b)[-1:]]; assert L('6x+9')==expand(fac[0])
# examples 16, 17 (names of properties) by hand; 18:
x=Symbol('x'); assert solve(2*(x+3)-14)==solve(2*x+6-14)==solve(2*x-8)==[4]
assert 17*48+17*12==17*60==1020
for n,(q,a) in enumerate(pr,1):
    if n<14: exact(q,a,6<n<13)
    elif n==15: exact(q,a)
# 14: only the grouping moves, multiplication: associative, by hand
assert 23*18+23*2==23*20==460; print('ok')
