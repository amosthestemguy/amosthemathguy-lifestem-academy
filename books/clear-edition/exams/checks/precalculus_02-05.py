# Answers of exams/precalculus/02-05.tex, computed from the problems. Idea answers (words, pictures, reading) were solved again by hand.
from pc import *
near(500*.92,460);near(460*.92,423.2);eq(9000+R(900,5)*50,18000);h_=20*t-5*t**2;assert solve(h_)==[0,4] and h_.subs(t,2)==20;assert math.ceil(100/48)==3;assert solve(-2*x**2+80*x-600)==[10,30];eq(90+R(114-90,4)*37,312)
h_=48*t-16*t**2;assert solve(h_)==[0,3] and h_.subs(t,R(3,2))==36;assert math.ceil(100/12)==9 and 50//7==7 and 300/12==25 and solve(-x**2+50*x-400)==[10,40];assert set(rats([80,40,20,10]))=={R(1,2)}
