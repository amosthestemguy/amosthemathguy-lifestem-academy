from _c10 import *
ex,pr=load('10-08'); assert (len(ex),len(pr))==(7,14); x,y=symbols('x y')
for (q,b),s in zip(ex[:6],[(4,8),(-3,2),(3,2),(3,2),(-2,5),(6,3)]): syscheck(q,b,s)
assert set(solve([y-x-1,y-x**2+1],[x,y]))=={(2,3),(-1,0)} and expand((x-2)*(x+1))==x**2-x-2
assert solve([y-4*x,x+y-45],[x,y])=={x:9,y:36}
for q,a in pr[:11]: assert solve(system(q),[x,y])=={x:L(mth(a)[0].split('=')[1]),y:L(mth(a)[1].split('=')[1])},q
assert set(solve([y-x-2,y-x**2],[x,y]))=={(2,4),(-1,1)}
assert solve([x-y-200,x+y-1400],[x,y])=={x:800,y:600} and solve([y-3*x,x+y-32],[x,y])=={x:8,y:24}; print('ok')
