from sympy import *
x=symbols('x'); s=lambda e:solve(e,x)[0]; R=Rational
side=lambda p,q:sqrt(R(p,2)**2+R(q,2)**2); oth=lambda s,d:2*sqrt(s*s-R(d,2)**2)
assert (side(10,24),R(10*24,2),oth(17,16),R(16*30,2))==(13,120,30,240) and (118/2,90-59,180-118)==(59,31,62)
v=s(4*x+2-6*x+14); assert (v,4*v+2)==(8,34)
assert sqrt(12**2+9**2)==15 and 90-28==62 and sqrt(5**2*2)==5*sqrt(2) and R(144,2)==72 and sqrt(72)==6*sqrt(2)
def cl(*p):
    p=[Matrix(q) for q in p]; assert p[1]-p[0]==p[2]-p[3]
    a,b,d,e=[(u-w).norm() for u,w in ((p[0],p[1]),(p[1],p[2]),(p[0],p[2]),(p[1],p[3]))]
    return ('square' if a==b and d==e else 'rhombus' if a==b else 'rectangle' if d==e else 'parallelogram'),a,b,d,e
Q=sqrt
assert cl((0,0),(3,4),(8,4),(5,0))==('rhombus',5,5,Q(80),Q(20))
assert cl((0,0),(4,2),(3,4),(-1,2))==('rectangle',Q(20),Q(5),5,5)
assert cl((1,0),(4,1),(3,4),(0,3))==('square',Q(10),Q(10),Q(20),Q(20))
# practice
assert (side(6,8),24,side(16,30),4*17,R(16*30,2),oth(13,24))==(5,R(48,2),17,68,240,10) and (90-35,2*35)==(55,70)
v=s(5*x-9-2*x-12); assert (v,5*v-9)==(7,26)
assert sqrt(64+225)/2==R(17,2) and 90-33==57 and sqrt(2*121)==11*sqrt(2) and R(18**2,2)==162 and sqrt(162)==9*sqrt(2)
v=s(3*x+2-5*x+10); assert 4*(3*v+2)==80
assert cl((0,0),(4,3),(8,0),(4,-3))==('rhombus',5,5,8,6)
assert cl((0,0),(6,2),(5,5),(-1,3))==('rectangle',Q(40),Q(10),Q(50),Q(50))
assert cl((0,2),(5,0),(7,5),(2,7))==('square',Q(29),Q(29),Q(58),Q(58))
# Added examples (numbers above are from before they were added):
assert R(12*16,2)==96 and s(3*x-1-x-9)==5 and 2*(3*5-1)==28==2*(5+9)
