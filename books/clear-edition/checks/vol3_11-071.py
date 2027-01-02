from math import dist
t=lambda a,b:lambda p:(p[0]+a,p[1]+b)
X=lambda p:(p[0],-p[1]); Y=lambda p:(-p[0],p[1]); D=lambda p:(p[1],p[0])
def rot(k):                       # turn by multiplying x+iy by i, k times
    def f(p): z=complex(*p)*(1j**k); return (round(z.real),round(z.imag))
    return f
M=lambda f,*P:[f(p) for p in P]
assert M(t(-5,1),(1,2),(4,2),(1,5))==[(-4,3),(-1,3),(-4,6)] and t(-2,4)((3,5))==(1,9) and (-1-2,4+3)==(-3,7)
assert M(Y,(2,-3),(5,-1),(3,4))==[(-2,-3),(-5,-1),(-3,4)] and X((4,-1))==(4,1) and D((2,5))==(5,2)
assert M(rot(1),(1,1),(4,1),(4,3))==[(-1,1),(-1,4),(-3,4)] and rot(1)((3,1))==(-1,3) and rot(2)((2,3))==(-2,-3) and rot(3)((5,-2))==(-2,-5)
assert M(lambda p:Y(t(-3,2)(p)),(1,1),(4,1),(4,5))==[(2,3),(-1,3),(-1,7)] and all(Y(X(p))==rot(2)(p) for p in((3,5),(-2,7)))
assert M(rot(1),(1,1),(4,5))==[(-1,1),(-5,4)] and dist((1,1),(4,5))==5==dist((-1,1),(-5,4))
assert t(-4,5)((6,-2))==(2,3) and t(8,-9)((-3,7))==(5,-2) and (4-1,3-5)==(3,-2) and X((-6,2))==(-6,-2) and Y((4,-1))==(-4,-1) and D((7,-3))==(-3,7)
assert rot(1)((1,0))==(0,1) and rot(2)((-4,6))==(4,-6) and rot(-1)((2,5))==(5,-2)
assert M(t(2,-5),(0,1),(3,1),(2,4))==[(2,-4),(5,-4),(4,-1)] and M(X,(1,2),(5,2),(4,6))==[(1,-2),(5,-2),(4,-6)]
assert M(rot(1),(2,1),(5,1),(5,4))==[(-1,2),(-1,5),(-4,5)] and Y(t(1,6)((3,-2)))==(-4,4) and rot(1)(rot(1)((3,5)))==rot(2)((3,5))
# Added examples (numbers above are from before they were added):
assert t(5,-1)(t(5,-1)((-2,3)))==(8,1) and X((3,-2))==(3,2) and Y((3,-2))==(-3,-2) and rot(-1)((3,-4))==(-4,-3)
