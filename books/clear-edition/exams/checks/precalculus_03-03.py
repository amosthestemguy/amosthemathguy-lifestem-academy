# Answers of exams/precalculus/03-03.tex, computed from the problems. Idea answers (words, pictures, reading) were solved again by hand.
from pc import *
eq(15-14,1);near(30.5-50*.64,-1.5,1e-9);eq(21+4,25);Y=[4.2,5.8,9.3,13.1,20.6,30.1];m=sum((i-2.5)*v for i,v in enumerate(Y))/17.5;near(m,5.08,.006);near(sum(Y)/6-2.5*m,1.16,.006)
for i,w in enumerate((3.04,-.44,-2.02,-3.30,-.88,3.54)):near(Y[i]-5.08*i-1.16,w,6e-3)
for i,w in enumerate((.2,-.2,.3,-.4,.35,-.28)):near(Y[i]-4*1.5**i,w,6e-3)
near(4*1.5**6,45.6,.06);eq(325-340,-15);assert (23-24,27-25,26-27)==(-1,2,-1);assert 12-11==1 and 14-17==-3 and 23.5-25==-1.5 and 84-80==4 and 18+2.5==20.5 and 60+7==67;assert [v-(3*2**i-1) for i,v in enumerate([3,5,10])]==[1,0,-1];near(112-110.25,1.75);near(100*1.05**2,110.25)
