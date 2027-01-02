# Answers of exams/precalculus/06-02.tex, computed from the problems. Idea answers (words, pictures, reading) were solved again by hand.
from pc import *
b0=2.5**.25;near(b0,1.257);near(120*b0**3,238.6,.05);near(120*b0**6,474.3,.05);near(120*b0**60/1e8,1.1,.05);near(6/math.log(4),4.328);eq(fit([(0,2),(1,9),(3,11)],2),-2*x**2+9*x+2);eq(4*R(3,2)**3,13.5);near(9.5/3,3.167);near(4+19/3,10.333);assert 4*1.5**2<10.333 and 4*1.5**52>1e9
B=54/math.log(20);near(B,18.026);near(54/19,2.842);near(10+9*54/19,35.579);assert 10+B*math.log(10)>35.579;near(math.exp(90/B),147.4,.05);eq(fit([(0,50),(2,74),(4,66)],2),-4*x**2+20*x+50);near((66-50)/4,4);near((20+(400+800)**.5)/8,6.830);b1=(580/900)**.125;near(b1,.94656,6e-6);near(900*b1**4,722.5,.05);assert 900-160==740;eq(80*R(1,4),20)
