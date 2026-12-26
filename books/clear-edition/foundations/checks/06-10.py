# Graphs plotted from the formulas y=3x and y=30/x. Lamp picture: 2 and 6 units from the lamp, beam widths 1:3.
from fractions import Fraction as F; from math import isqrt; from readpr import check
def var(f,x1,y1,x2): return F(y1)/f(x1)*f(x2)     # y=k f(x)
I=lambda x:F(x); q=lambda x:F(x)**2; rt=lambda x:F(isqrt(x)); inv=lambda g:(lambda x:1/F(g(x)))
assert var(I,4,12,7)==21 and var(q,2,20,3)==45 and var(rt,9,12,25)==20 and var(inv(I),5,6,15)==2 and var(inv(I),8,15,12)==10 and var(inv(q),3,2,1)==18 and var(inv(q),2,36,6)==4 and var(inv(lambda x:x+1),3,5,9)==2 and 2*18==3*12==6*6 and var(inv(I),3,6,1)==18
assert all(x*y==24 for x,y in((1,24),(2,12),(4,6))) and all(y==5*x for x,y in((2,10),(5,25),(8,40)))
check('topics/06-10',[var(I,3,15,8),F(25)/F(10,4),var(q,2,12,5),var(rt,4,10,49),var(inv(I),3,8,6),F(36,12),var(inv(q),2,9,3),var(inv(rt),25,6,100),F(14,4),r'inverse; $y=\dfrac{24}{x}',r'direct; $y=5x',var(inv(lambda x:x+2),1,6,7),var(I,4,6,10),var(inv(I),50,6,75),var(q,40,10,80),var(inv(q),1,1,2)])
