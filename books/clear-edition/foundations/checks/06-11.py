# Taxi graph plotted from F = 5 + 1.5d.
from fractions import Fraction as F; from readpr import check
j=lambda f,a,y,b:F(y)/F(f(*a))*F(f(*b))
def part(g,x1,y1,x2,y2): b=F(y2-y1)/(F(g(x2))-F(g(x1))); return F(y1)-b*F(g(x1)),b
I=lambda x:x
xz=lambda x,z:x*z; xoz=lambda x,z:F(x,z); lw2=lambda l,w:l*w*w; xoz2=lambda x,z:F(x,z*z)
assert j(xz,(2,3),24,(5,4))==80 and j(xoz,(4,2),6,(9,3))==9 and j(lw2,(2,5),600,(5,6))==2160 and F(2*2,2**2)==1
a,b=part(I,0,5,10,20); assert b==F(3,2) and (35-a)/b==20
a,b=part(I,100,500,250,800); assert a+180*b==660
r=lambda x:F(1,x); a,b=part(r,1,7,2,4); assert (a,b)==(1,6) and a+b/4==F(5,2)
a,b=part(I,2,150,5,300); assert a+3*b==200
at=lambda g,x1,y1,x2,y2,x:(lambda ab:ab[0]+ab[1]*g(x))(part(g,x1,y1,x2,y2))
check('topics/06-11',[j(xz,(2,5),30,(4,6)),F(12,24),j(xoz,(5,2),10,(9,6)),j(lw2,(2,2),24,(5,3)),j(xoz2,(12,2),3,(50,5)),'not change',part(I,2,11,5,20),at(I,2,11,5,20,10),at(r,1,8,2,5,3),at(lambda x:x*x,1,7,2,13,3),F(13000-5000,2000),at(I,20,24,50,42,35),at(I,20,450,35,600,50),j(xz,(4,3),600,(6,5))])
