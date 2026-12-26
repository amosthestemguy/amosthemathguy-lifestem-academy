from _ch09_12 import *
from sympy import symbols,solve
t=T('10-08');x=symbols('x');S=lambda e:solve(e,x)[0]
t.ex(1,S(3*x+4-25));t.ex(2,S(3*x-36));t.ex(3,S(2*x-5-17));a=S(2*x+4-30);t.ex(4,a,a+4);a=S(2*x+8-50);t.ex(5,a,a+8);a=S(4*x-48);t.ex(6,a,3*a);t.ex(7,S(3*x+250-700));t.ex(8,S(4000+1500*x-22000))
a=S(2*(2*x+5)-38);t.ex(9,a,a+5);a=S(3*x+3-72);t.ex(10,a,a+1,a+2);a=S(100*x+50*(12-x)-850);t.ex(11,a,12-a)
a=S(2*x+15-95);t.world(a,a+15)
t.pr(1,2,10,42,S(2*x+10-42));a=S(2*x+6-28);t.pr(2,a,a+6);t.pr(3,S(x+9-23));t.pr(4,S(4*x-7-29));a=S(2*x+6-40);t.pr(5,a,a+6);t.pr(6,S(5*x+300-1300));t.pr(7,F(30000,2500));a=S(6*x-48);t.pr(8,a,2*a);a=S(2*x+1-35);t.pr(9,a,a+1)
a=S(5*x-60);t.pr(10,a,4*a);t.pr(11,S(2*x+9-45));a=S(4*x+20-76);t.pr(12,a,3*a);t.done()
# bars to scale: ex1 1.4:0.8=7:4; ex4 3.25:4.25=13:17; ex5 2.1:0.8=21:8; ex6 1:3; ex7 1.05:1.75=150:250; ex9 rectangle 3.6:2.1=12:7; pr1 1.6:1=16:10; pr2 2.2:3.4=11:17; touch 2:3.2=5:8
