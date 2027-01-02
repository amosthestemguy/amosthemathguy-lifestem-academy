# Answers of exams/precalculus/04-04.tex, computed from the problems. Idea answers (words, pictures, reading) were solved again by hand.
from pc import *
f=2+2*cos(x);assert [f.subs(x,v) for v in(0,pi/2,pi,3*pi/2,2*pi)]==[4,2,0,2,4];f=1+2*cos(x);assert [f.subs(x,v) for v in(2*pi/3,pi,4*pi/3)]==[0,-1,0]
eq(roc(4*sin(x),0,pi/6),12/pi);near(12/math.pi,3.820);near(4*math.sin(.2),.795);eq(roc(3+cos(2*x),0,pi/2),-4/pi);eq(roc(3+cos(2*x),0,pi),0);z=-1+sqrt(3)*I;eq(Abs(z),2);eq(arg(z),2*pi/3)
eq(roc(6*sin(x),0,pi/2),12/pi);eq(roc(2+4*cos(x),0,pi),-8/pi);near((3.3-2.5)/.4,2);near(2.5+.4,2.9);eq(roc(4+2*sin(x),0,pi/2),4/pi);assert [simplify(sin(3*v)) for v in(pi/3,pi/6,pi/2,5*pi/6)]==[0,1,-1,1];assert max(abs(1+4*math.sin(v/100)) for v in range(629))<=5 and max(abs(2-5*math.cos(v/100)) for v in range(629))<=7;eq(Abs(3+3*I),3*sqrt(2));near(1-2*math.sin(math.pi/6),0)
