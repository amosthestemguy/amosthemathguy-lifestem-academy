# Answers of exams/precalculus/02-04.tex, computed from the problems. Idea answers (words, pictures, reading) were solved again by hand.
from pc import *
eq(expand(x*(x-5)*(x+1)),x**3-4*x**2-5*x);eq(L((2*x**2-6*x)/(x**2-x-6),3),R(6,5));eq(expand((x-3)**2+2),x**2-6*x+11);eq((2*x**3-3*x**2+4)/(x**2-1),2*x-3+(2*x+1)/(x**2-1));eq((x**2+5*x+2)/(x+3),x+2-4/(x+3));eq((5*x-3)/(x-2),5+7/(x-2))
eq(expand((x+2)**4),x**4+8*x**3+24*x**2+32*x+16);eq(expand((2*x-1)**3),8*x**3-12*x**2+6*x-1);assert expand((x+5)**5).coeff(x,3)==250;eq(expand((x-1)**4+3),x**4-4*x**3+6*x**2-4*x+4)
eq(x*(x+4)*(x-2),x**3+2*x**2-8*x);eq(expand((x-1)*(x+2)*(x+3)),x**3+4*x**2+x-6);eq((x**2+7*x+3)/(x+2),x+5-7/(x+2));eq((3*x**3+x**2-5)/(x**2+2),3*x+1+(-6*x-7)/(x**2+2));eq(end((4*x**2-x+6)/(x-1)-4*x-3),0);eq((3*x+4)/(x+1),3+1/(x+1))
eq(expand((x+3)**3),x**3+9*x**2+27*x+27);eq(expand((x-2)**4),x**4-8*x**3+24*x**2-32*x+16);eq(expand((3*x+1)**3),27*x**3+27*x**2+9*x+1);assert expand((x+2)**6).coeff(x,4)==60 and expand((1-2*x)**5).coeff(x,2)==40 and (-3)**5==-243
assert expand((x+4)**3).coeff(x,2)==12;eq((6*x**2+x-1)/(2*x+1),3*x-1);eq((x**2+1)/(x+2),x-2+5/(x+2));assert [binomial(6,i) for i in range(7)]==[1,6,15,20,15,6,1] and binomial(5,2)==10;eq((x-6)*(x+2),x**2-4*x-12);eq((2*x+9)/(x+4),2+1/(x+4))
