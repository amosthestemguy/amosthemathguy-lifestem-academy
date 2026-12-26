# Answers of exams/precalculus/01-01.tex, computed from the problems. Idea answers (words, pictures, reading) were solved again by hand.
from pc import *
# By hand: every "increasing/decreasing, concave up/down", tank, vase, runner item.
eq(R(65-40,5),5);f=x**3-2*x;eq(roc(f,1,3),11);eq(10-3*4,-2);near(roc(x**2,3,3.01),6.01);near((18.8-18.2)/.2,3)
g=x**2-5*x;near(roc(g,1,1.1),-2.9);near(roc(g,4,4.1),3.1);assert diffs([0,1,4,9])==[1,3,5];near(sqrt(2)-1,.41,6e-3);near(sqrt(3)-sqrt(2),.32,6e-3)
assert [d/2 for d in diffs([50,30,18,12])]==[-10,-6,-3];f=x**3-3*x**2+3;assert solve(diff(f,x))==[0,2] and solve(diff(f,x,2))==[1] and f.subs(x,1)==1
assert [d/2 for d in diffs([80,56,40,30])]==[-12,-8,-5]
eq(roc(x**2+3*x,1,4),8);eq(roc(x**3,-1,2),3);eq(R(-9-7,8),-2);eq(4+6*4,28);eq(R(30-12,12),1.5);near(roc(x**2,5,5.01),10.01);near((5.8-6.2)/.2,-2);eq(roc(1/x,2,5),R(-1,10))
assert diffs([3,4,7,12])==[1,3,5];assert [d/3 for d in diffs([90,60,42,33])]==[-10,-6,-3];eq(roc(2*x**2-1,0,3),6);near(.6/.1,6)
