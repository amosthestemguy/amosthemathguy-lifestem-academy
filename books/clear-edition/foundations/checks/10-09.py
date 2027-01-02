from _c10 import *
ex,pr=load('10-09'); assert (len(ex),len(pr))==(9,14); x,y=symbols('x y')
for (q,b),s in zip(ex[:8],[(6,3),(2,3),(4,2),(3,2),(3,2),(2,1),(2,3),(2,3)]): syscheck(q,b,s)
cr=lambda a,b,e,c,d,f:(Rational(e*d-b*f,a*d-b*c),Rational(a*f-e*c,a*d-b*c))
assert cr(2,3,12,1,-1,1)==(3,2) and 2*-1-3*1==-5 and 12*-1-3*1==-15 and 2*1-12*1==-10
assert cr(3,2,9,1,4,13)==(1,3)
A,B,C,D,E1,F=symbols('A B C D E F'); s=solve([A*x+B*y-E1,C*x+D*y-F],[x,y]); assert simplify(s[x]-(E1*D-B*F)/(A*D-B*C))==0==simplify(s[y]-(A*F-E1*C)/(A*D-B*C))
assert solve([3*x+2*y-130,x+2*y-70],[x,y])=={x:30,y:20}
for q,a in pr[:12]: assert solve(system(q),[x,y],dict=True)==[{x:L(mth(a)[0].split('=')[1]),y:L(mth(a)[1].split('=')[1])}],q
assert solve([2*x+3*y-2900,2*x+y-1300],[x,y])=={x:250,y:800}
assert solve([x-y-5,x+y-39],[x,y])=={x:22,y:17}; print('ok')
