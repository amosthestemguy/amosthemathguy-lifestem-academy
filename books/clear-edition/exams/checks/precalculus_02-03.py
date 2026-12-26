# Answers of exams/precalculus/02-03.tex, computed from the problems. Idea answers (words, pictures, reading) were solved again by hand.
from pc import *
eq(L((x**2-x-2)/(x**2-4),2),R(3,4));eq(cancel((x-5)/(x-5)**2),1/(x-5));eq(L((x+3)**2/(x**2+3*x),-3),0);eq(L((x**2-16)/(x-4),4),8);eq(L((x**2+x)/(x**2-1),-1),R(1,2));eq(L((x**2-9)/(x-3),3),6)
one=lambda f,p:(limit(f,x,p,'-'),limit(f,x,p,'+'));assert one(x/(x-2),2)==(-oo,oo) and one(5/(x+1)**2,-1)==(oo,oo) and one((x-7)/(x-3),3)==(oo,-oo) and one(2/(1-x),1)==(oo,-oo) and one(5*x/(x-5),5)[1]==oo
eq(L((x**2-25)/(x-5),5),10);eq(L((x-1)/(x**2-1),1),R(1,2));eq(L((x**2+2*x)/(x**2-x-6),-2),R(2,5));eq(L((x**2-36)/(x-6),6),12);eq(L((x**2-5*x+6)/(x-2),2),-1);eq(L((x**3+4*x)/x,0),4)
assert one(1/(x-4),4)==(-oo,oo) and one((x-5)/(x-2),2)[1]==-oo and one(3/x**2,0)[0]==oo and one(x/(x+2),-2)[1]==-oo and one(1/(x-7)**2,7)==(oo,oo) and one(1/(x-7),7)!=(oo,oo) and one(-1/(x-7)**2,7)!=(oo,oo)
eq(L((x-3)/(x**2-9),3),R(1,6));assert one((x-3)/(x**2-9),-3)[1]==oo;eq(L((x**2-x-6)/(x-3),3),5);eq(L((x**2-5*x)/(x-5),5),5);eq(R(2-14,-4),3)
