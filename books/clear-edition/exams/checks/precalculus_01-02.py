# Answers of exams/precalculus/01-02.tex, computed from the problems. Idea answers (words, pictures, reading) were solved again by hand.
from pc import *
assert diffs([2,5,8,11,14])==[3]*4;d=diffs([1,3,9,19,33]);assert d==[2,6,10,14] and diffs(d)==[4]*3
d=diffs([0,1,8,27,64,125]);assert diffs(diffs(d))==[6,6,6];assert [2*v+1 for v in(0,1,3,4)]==[1,3,7,9]
f=x**2+2*x;assert [roc(f,i,i+1) for i in range(3)]==[3,5,7];f=-3*x**2+x;assert [f.subs(x,i) for i in range(3)]==[0,-2,-10]
eq(factor(roc(x**2,a,b)),a+b);f=x**2-1;eq(f.subs(x,0)+roc(f,0,3)*x,3*x-1);assert diffs([5,1,-3])==[-4,-4]
v=[0,15,20,15,0];assert diffs(v)==[15,5,-5,-15] and [-5*i*i+20*i for i in range(5)]==v
assert diffs([4,9,14,19,24])==[5]*4 and diffs([2,3,6,11,18])==[1,3,5,7] and diffs(diffs([5,4,1,-4,-11]))==[-2]*3
v=[1,2,9,28,65,126];assert len(set(diffs(diffs(diffs(v)))))==1 and len(set(diffs(diffs(v))))>1
f=x**2-4*x;assert [roc(f,i,i+1) for i in range(3)]==[-3,-1,1];f=5*x**2;eq(roc(f,1,2)-roc(f,0,1),10);eq(roc(x**2,4,10),14)
eq(1+roc(x**2,1,3)*(x-1),4*x-3);eq(roc(x**3,0,2)*x,4*x);f=fit([(0,3),(1,5),(2,11)],2);eq(f,2*x**2+3);eq(f.subs(x,3),21);assert [d/2 for d in diffs([1,9,17,25])]==[4]*3
f=3*x**2-x;eq(roc(f,1,2)-roc(f,0,1),6);eq(roc(x**2,-2,6),4)
q2=lambda v:len(set(diffs(diffs(v))))==1 and len(set(diffs(v)))>1;assert [q2(v) for v in([0,2,6,12],[1,2,4,8],[3,6,9,12],[1,10,100,1000])]==[1,0,0,0]
v=[i**4 for i in range(5)];assert len(set(diffs(diffs(diffs(v)))))>1;eq(3+2*8,19)
