# Answers of exams/precalculus/05-02.tex, computed from the problems. Idea answers (words, pictures, reading) were solved again by hand.
from pc import *
near(math.sin(math.radians(math.pi/6)),.009,6e-4);close(solve(x**2-40*x+300),[10,30]);N=lambda f,p,q:fsol(f,p,q)
close(N(lambda v:v**3-4*v+1,-3,3),[-2.115,.254,1.861]);v=-(4/3)**.5;near(v,-1.155);near(v**3-4*v+1,4.079);close(N(lambda v:math.exp(-v)-v+1,-2,5),[1.278],1e-3);close(N(lambda v:v*v-3-math.log(v),1e-4,9),[.050,1.910]);near(250*math.exp(.694),500.4,.06);near(250*math.exp(.6),455.5,.06)
def reg(X,Y):
    mx=sum(X)/len(X);my=sum(Y)/len(Y);m=sum((p-mx)*(q-my) for p,q in zip(X,Y))/sum((p-mx)**2 for p in X);return m,my-m*mx
m,c0=reg([1,2,3,4],[5.1,6.8,9.2,10.9]);near(m,1.98);near(c0,3.05);near(6*m+c0,14.93);m,c0=reg([0,1,2,3],[3,5,8,10]);near(m,2.4);near(c0,2.9)
r=(24+816**.5)/6;near(r,8.76,6e-3);near(-r**3+12*r*r+20*r-150,274,.6);close(N(lambda v:v*v-5*v+3,0,9),[.697,4.303]);close(N(lambda v:v**3+v-5,-5,5),[1.516]);close(N(lambda v:2**v-5+v,-5,5),[1.716]);close(N(lambda v:math.cos(v)-v,-5,5),[.739]);close(N(lambda v:math.log(v)-3+v,.01,5),[2.208]);eq((x**2-7*x+4).subs(x,3.5),-8.25);near(2**1.5-6*2**.5,-5.657);near(7*math.exp(-2.1),.857);near(math.log(2000)/math.log(7),3.906);near(1/math.cos(1.2),2.760);close(N(lambda v:v**3-3*v+1,-3,3),[-1.879,.347,1.532]);near(math.sin(30),-.988)
g=lambda v:v*v-3**v+1;assert abs(g(0))<1e-12 and all(g(-v/50)>0 for v in range(1,900)) and all(g(v/50)<0 for v in range(1,900));near(7**.5,2.6457,1e-4)
