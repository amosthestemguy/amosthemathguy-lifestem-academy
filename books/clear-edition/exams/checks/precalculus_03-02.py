# Answers of exams/precalculus/03-02.tex, computed from the problems. Idea answers (words, pictures, reading) were solved again by hand.
from pc import *
eq(fit([(0,5),(2,11),(4,17),(6,23)],3),3*x+5);assert [4*3**i for i in range(4)]==[4,12,36,108];eq(fit([(0,7),(1,6),(2,9),(3,16),(4,27)],4),2*x**2-3*x+7);assert set(rats([200,100,50,25]))=={R(1,2)}
for v,w in zip(rats([50,61,73,88]),(1.22,1.20,1.21)):near(v,w,6e-3)
for v,w in zip(rats([300,269,241,210]),(.9,.9,.87)):near(v,w,6e-3)
assert [20+64*R(1,2)**i for i in range(4)]==[84,52,36,28];eq(18*R(18,8),40.5);eq(R(3,2)**3,R(405,120));near(100*1.1**12,313.84,6e-3);near(100*1.1**15,417.72,6e-3)
eq(fit([(0,2),(1,3),(2,8),(3,17)],3),2*x**2-x+2);assert [81*R(1,3)**i for i in range(4)]==[81,27,9,3];eq(fit([(0,10),(4,30),(8,50)],2),5*x+10);assert [6*2**i for i in(0,2,4)]==[6,24,96];eq(48+42,90);eq(48*8,384);assert [5+2*2**i for i in range(4)]==[7,9,13,21]
for v in rats([100,131,169,220]):near(v,1.3,.015)
geo=lambda v:len(set(rats(v)))==1;assert [geo(v) for v in([5,10,20,40],[5,10,15,20],[5,6,9,14],[5,10,17,26])]==[1,0,0,0];assert diffs([3*2**i+1 for i in range(5)])==[3,6,12,24];eq(50*R(5,4),62.5);assert diffs([3,7,13,21,31])==[4,6,8,10]
