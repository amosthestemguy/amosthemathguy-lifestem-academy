from sympy import symbols,solve,sqrt
x=symbols('x'); q=lambda a,b:solve(a-b,x)[0]
d=lambda p,q:sqrt((p[0]-q[0])**2+(p[1]-q[1])**2); S=lambda a,b,c:[d(a,b),d(b,c),d(a,c)]
assert q(3*x+1,2*x+7)==6 and q(4*x,72)==18 and q(2*x+1,13)==6 and q(3*x,51)==17
assert S((-3,1),(0,5),(1,1))==S((3,-1),(6,3),(7,-1))==[5,sqrt(17),4]
assert q(4*x-5,2*x+9)==7 and 4*7-5==23 and q(5*x+10,85)==15 and q(3*x+2,20)==6 and q(2*x,46)==23
assert S((-2,0),(0,4),(2,0))==S((4,0),(6,4),(8,0))==[2*sqrt(5),2*sqrt(5),4] and S((0,0),(1,3),(4,0))==S((5,0),(6,3),(9,0))==[sqrt(10),3*sqrt(2),4]
# By hand: Ex 3-9, Pr 1, 2, 6, 9-12.
# Added examples (numbers above are from before they were added):
assert 8+9+11==28 and dict(zip('ABC','DFE'))['B']=='F'
