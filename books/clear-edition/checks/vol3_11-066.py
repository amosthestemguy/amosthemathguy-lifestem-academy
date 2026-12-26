from sympy import symbols,solve,sqrt
x=symbols('x')
d=lambda p,q:sqrt((p[0]-q[0])**2+(p[1]-q[1])**2); S=lambda a,b,c:[d(a,b),d(b,c),d(a,c)]
def ok(l,m): return sorted(l)==sorted(m)
assert not ok([5,7,9],[5,7,10]) and solve(3*x-2-13,x)==[5] and ok([13,10,12],[13,10,2*5+2])
assert S((0,0),(4,0),(0,3))==S((-5,1),(-1,1),(-5,4))==[4,5,3] and S((0,0),(6,0),(0,8))==S((1,1),(7,1),(1,9))==[6,10,8]
assert S((0,0),(4,0),(1,3))==[4,sqrt(18),sqrt(10)] and S((-5,0),(-1,0),(-3,3))==[4,sqrt(13),sqrt(13)]
assert ok([6,8,11],[11,6,8]) and not ok([4,9,10],[4,9,11]) and solve(2*x-12,x)==[6]
assert solve(4*x-1-15,x)==[4] and ok([15,9,16],[15,9,3*4+4]) and solve(5*x-3-2*x-6,x)==[3] and 5*3-3==12<7+8
assert S((0,0),(5,0),(0,12))==S((2,1),(7,1),(2,13))==[5,13,12]
assert S((0,0),(3,0),(3,4))[1]==4 and S((-1,0),(-4,0),(-4,5))[1]==5
assert S((1,1),(4,2),(2,5))==S((-1,1),(-4,2),(-2,5))==[sqrt(10),sqrt(13),sqrt(17)]
# By hand: proofs Ex 7-9, Pr 3, 10-12.
# Added examples (numbers above are from before they were added):
assert ok([6,8,13],[13,6,8]) and 6+8>13 and S((1,1),(3,1),(1,4))==S((-1,1),(-3,1),(-1,4))==[2,sqrt(13),3]
