from sympy import *
x,y=symbols('x y'); s=lambda e,v=x:solve(e,v)[0]; P=lambda *t:[Matrix(p) for p in t]
par=lambda A,B,C,D:B-A==C-D; mids=lambda A,B,C,D:(tuple((A+C)/2),tuple((B+D)/2)); H=Rational(1,2)
# examples 1-4: match opposite sides / definitions, by hand. Example 11 (proof) by hand: SAS then CPCTC.
assert (s(2*x+3-5*x+9),s(3*y-y-8,y))==(4,4) and (s(x+5-2*x+1),s(3*y-y-8,y))==(6,4) and s(3*x-x-50)==25 and 180-75==105
q=P((0,0),(5,1),(7,5),(2,4)); assert par(*q) and (q[1]-q[0]).norm()==sqrt(26)
q=P((-3,2),(1,4),(3,-1),(-1,-3)); assert mids(*q)==((0,H),(0,H))
q=P((0,0),(5,0),(6,3),(2,3)); assert mids(*q)==((3,3*H),(7*H,3*H))
# practice 1-4 and 12 (proof) by hand
assert (s(2*x-x-9),s(3*y-2-y-6,y))==(9,4) and (s(3*x-5-x-7),s(2*y-y-9,y))==(6,9) and (s(4*x-x-12),s(2*y-3-y-5,y))==(4,8)
q=P((-1,0),(3,1),(5,5),(1,4)); assert par(*q) and (q[1]-q[0]).norm()==sqrt(17) and tuple(q[1]-q[0])==(4,1)
q=P((0,0),(4,1),(6,5),(2,4)); assert mids(*q)==((3,5*H),)*2
q=P((0,0),(4,1),(6,5),(2,3)); assert mids(*q)==((3,5*H),(3,2))
q=P((-2,-1),(2,1),(1,4),(-3,2)); assert [ (q[(i+1)%4]-q[i])[1]/(q[(i+1)%4]-q[i])[0] for i in range(4)]==[H,-3,H,-3]
# Added examples (numbers above are from before they were added):
assert s(2*x+1-13)==6; q=P((0,0),(4,2),(5,5),(1,3)); assert par(*q) and tuple(q[1])==(4,2) and tuple(q[2]-q[1])==(1,3)
