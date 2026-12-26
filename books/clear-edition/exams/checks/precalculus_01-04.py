# Answers of exams/precalculus/01-04.tex, computed from the problems. Idea answers (words, pictures, reading) were solved again by hand.
from pc import *
f=lambda v:v+4 if v<1 else v*v;assert (f(-2),f(3),f(1))==(2,9,1);g=lambda v:2 if v<=0 else 5-v if v<4 else math.sqrt(v);assert (g(-7),g(3),g(9))==(2,2,3)
eq(-2,2-4);eq(3*2-1,2+3);C=lambda v:4 if v<=2 else 4+3*(v-2);assert C(5)==13;f=lambda v:2*v+1 if v<0 else v*v-3;assert f(-2)==-3==f(0) and f(3)==6 and f(-3)!=6 and f(2.5)!=6
w=lambda v:2*v if v<=10 else 20+5*(v-10);assert (w(8),w(14))==(16,40)
f=lambda v:5-v if v<2 else 3*v-1;assert (f(-4),f(2),f(6),f(-3),f(3))==(9,5,17,8,8);eq(9,2*3+3);assert 2*10==20 and 1.5*12==18;assert -9+4==-5
eq(solve(2*k-6)[0],3);f=lambda v:v+6 if v<=1 else 4*v;assert f(-1)==5==f(1.25);eq(5+2*(x-1),2*x+3);eq(2*-1+3,1)
