# Answers of exams/precalculus/02-02.tex, computed from the problems. Idea answers (words, pictures, reading) were solved again by hand.
from pc import *
for f,l,r in(((6*x**2+5*x)/(2*x**2-8),3,3),(4*x/(x**2+1),0,0),((x**3-1)/(2*x+5),oo,oo),(5*x**2/(3-x),oo,-oo),((2*x-1)*(x+3)/((1-3*x)*(x+4)),R(-2,3),R(-2,3)),((8*x-1)/(2*x+3),4,4),(5/(x-6),0,0),((7*x**2+x)/(x**3+2),0,0),((x**2-9)/(3*x+1),-oo,oo),((3*x+1)**2/(x**2-5),9,9),((1-6*x**3)/(2*x**3+x),-3,-3),(2+5/(x-1),2,2),((9*x**2-1)/(3*x**2+x),3,3),(4*x**3/(x**2+1),-oo,oo),((4*x+300)/x,4,4),((20+3*x)/(50+x),3,3),((20*x**2+1)/(4*x**2-3),5,5),((-12*x+2)/(3*x-7),-4,-4)):
    assert end(f)==r and end(f,-1)==l,f
for f,l in(((x**2+1)/(x-1),x+1),((2*x**2-3*x+4)/(x+1),2*x-5),((x**2+4*x-1)/x,x+4),((x**2-x+3)/(x-2),x+1),((6*x**2+x)/(2*x-1),3*x+2),((3*x**2+2*x)/(x+1),3*x-1)):eq(end(f-l),0)
eq((3*x+7)/(x+2),3+1/(x+2));deg=lambda p,q:degree(p,x)-degree(q,x);assert [deg(*p) for p in((x**3+1,x**2-1),(x**3+1,x-1),(x+1,x**2-1),(x**2+1,x**2-1))]==[1,2,-1,0]
