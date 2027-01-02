# Answers of exams/precalculus/06-04.tex, computed from the problems. Idea answers (words, pictures, reading) were solved again by hand.
from pc import *
lg=lambda v,B:math.log(v)/math.log(B);near(2*lg(6,4)-lg(3,4),lg(12,4));near(math.exp(2*math.log(6))-24,12);close(trig(lambda v:2*math.cos(v)**2+3*math.sin(v)-3,0,2*math.pi),[math.pi/6,5*math.pi/6]);near(2*math.cos(math.pi/2)**2+3,3);eq(6*asin(R(1,2)),pi);near(math.tan(math.pi/3)**2,3)
def ide(f,g,P=(.3,.7,1.1,1.4)):
    for v in P:near(f(v),g(v),1e-9)
S_,C_,T_=math.sin,math.cos,math.tan;l=math.log
ide(lambda v:8**v*2**(v+1)/4**v,lambda v:2*4**v);ide(lambda v:S_(2*v)/(1-S_(v)**2),lambda v:2*T_(v));ide(lambda v:(1/C_(v)-C_(v))/T_(v),S_);near(lg(9,3),2+lg(1,3));close(trig(lambda v:2*S_(v)*C_(v)-C_(v),0,2*math.pi),[math.pi*q for q in(.5,1.5,1/6,5/6)]);ide(lambda v:C_(2*v)+2*S_(v)**2+T_(v)**2,lambda v:1/C_(v)**2);near(5*2**4,80);ide(lambda v:2*l(v)-3*l(v*1.7),lambda v:l(1/(v*1.7**3)))
near(lg(2,2)+lg(8,2),4);near(16+4,20);near(9**1.5,27);close(trig(lambda v:2*S_(v)**2-1,0,2*math.pi),[math.pi*q/4 for q in(1,3,5,7)]);close(trig(lambda v:S_(2*v)-S_(v),.01,2*math.pi-.01),[math.pi*q for q in(1/3,1,5/3)]);near(T_(3*math.pi/4),-1);ide(lambda v:2*l(v)-l(v*v+v),lambda v:l(v/(v+1)));ide(lambda v:(1-C_(v)**2)/(S_(v)*C_(v)),T_);ide(lambda v:1/C_(v)-T_(v)*S_(v),C_);ide(lambda v:(S_(v)+C_(v))**2-1,lambda v:S_(2*v))
ide(lambda v:3**(2*v+1),lambda v:3*9**v);ide(lambda v:10**(v+2)/5**v,lambda v:100*2**v);ide(lambda v:.5**(v-3),lambda v:8*.5**v);near(math.acos(.5),math.pi/3);eq(4*atan(1),pi);eq(asin(-sqrt(3)/2),-pi/3);near(l(4/3)-l(1/3),l(4));ide(lambda v:S_(v+math.pi/2),C_);near(C_(math.pi),-1);near(lg(1,5)+lg(5,5),1);ide(lambda v:(1/T_(v))*S_(v),C_);ide(lambda v:4*l(v)-l(v*v),lambda v:l(v*v))
