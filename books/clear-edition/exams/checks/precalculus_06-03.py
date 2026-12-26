# Answers of exams/precalculus/06-03.tex, computed from the problems. Idea answers (words, pictures, reading) were solved again by hand.
from pc import *
h_=9*sin(pi/2*(t+1))+20;assert [h_.subs(t,v) for v in range(5)]==[29,20,11,20,29];g_=-9*sin(pi/2*(t-1))+20;assert [g_.subs(t,v) for v in range(5)]==[29,20,11,20,29];h_=4*cos(pi/4*(t-1))+22;assert [h_.subs(t,v) for v in(1,3,5,7,9)]==[26,22,18,22,26]
h_=10*sin(pi*(t-R(1,2)))+50;assert [h_.subs(t,R(v,2)) for v in range(5)]==[40,50,60,50,40];h_=5*cos(pi/6*(t-2))+10;assert [h_.subs(t,v) for v in(2,5,8,11,14)]==[15,10,5,10,15];h_=8*sin(2*pi*t)+38;assert [h_.subs(t,R(v,4)) for v in range(5)]==[38,46,38,30,38];h_=-6*sin(pi/3*(t-2))+1;assert h_.subs(t,R(7,2))==-5;assert diff(h_,t,2).subs(t,3)>0;eq(7*sin(pi/5*R(5,2))+9,16)
def sg(f,v):return (float(diff(f,t).subs(t,v)),float(diff(f,t,2).subs(t,v)))
p,q=sg(9*cos(pi/2*t)+20,1.5);assert p<0<q;p,q=sg(9*cos(pi/2*t)+20,.5);assert p<0 and q<0;p,q=sg(4*cos(pi/4*(t-1))+22,4);assert p<0<q;p,q=sg(-10*cos(pi*t)+50,.25);assert p>0 and q>0;p,q=sg(5*cos(pi/6*(t-2))+10,9);assert p>0 and q>0;p,q=sg(8*sin(2*pi*t)+38,.3);assert p<0 and q<0
