# Answers of exams/precalculus/02-01.tex, computed from the problems. Idea answers (words, pictures, reading) were solved again by hand.
from pc import *
for f,l,r in((2*x**3-9*x**2+4,-oo,oo),(5*x-x**4,-oo,-oo),(7-3*x**5,oo,-oo),((x+1)**2*(3-x),oo,-oo),(-2*(x-1)**3*(x+5)*(x-4)**2,-oo,-oo),(4*x**3-x**5,oo,-oo),(6*x**2+x,oo,oo),(2*x**3+100,-oo,oo),((1-x)*(x+3)*(x+8),oo,-oo),((2-x)**3,oo,-oo),(-(x+1)**4*(x-2),oo,-oo),(8*x**2-2*x**3,oo,-oo),(x**4-9*x**3,oo,oo),(5*x*(x-1)*(x+2),-oo,oo),(-4*x**7+x**6,oo,-oo)):
    assert end(f)==r and end(f,-1)==l,f
assert LT(expand((3*x-1)**2*(2-x)),x)==-9*x**3 and LT(expand((x**2+1)*(3-2*x)**2),x)==4*x**4;assert end((x-2)**2*(-x+1),-1)==oo and end((5-2*x)*(x+2)**2)==-oo
