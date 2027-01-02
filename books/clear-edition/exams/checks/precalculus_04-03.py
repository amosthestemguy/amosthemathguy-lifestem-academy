# Answers of exams/precalculus/04-03.tex, computed from the problems. Idea answers (words, pictures, reading) were solved again by hand.
from pc import *
s,co,ta=math.sin,math.cos,math.tan;P=math.pi;tw=2*P
close(trig(lambda v:2*s(v)-1,0,tw),[P/6,5*P/6]);near(ta(-P/6),-1/3**.5);close(trig(lambda v:2*co(3*v)-3**.5,0,tw/3),[P/18,11*P/18]);assert all(abs(2*s(v)**2-s(v)-1)<1e-9 for v in(7*P/6,11*P/6,P/2));near(1/co(P/3),2);near(1/co(5*P/3),2)
def ineq(f,iv,lo,hi,N=5003):
    for i in range(N):
        v=lo+(hi-lo)*(i+.41)/N;assert (f(v))==any(p<=v<=q for p,q in iv),v
ineq(lambda v:s(v)>.5,[(P/6,5*P/6)],0,tw);ineq(lambda v:2*co(v)+1<=0,[(2*P/3,4*P/3)],0,tw);ineq(lambda v:s(v)<.5,[(0,P/6),(5*P/6,tw)],0,tw);ineq(lambda v:ta(v)>=1,[(P/4,P/2)],-P/2,P/2);ineq(lambda v:co(v)*(2*s(v)-1)>0,[(P/6,P/2),(5*P/6,P)],0,P);ineq(lambda v:4*s(P*v/6)+10>=12,[(1,5)],0,12);near(math.acos(.4),1.159);near(tw-math.acos(.4),5.124);ineq(lambda v:300*s(P*v/12)>=150,[(2,10)],0,12)
close(trig(lambda v:2*s(2*v)-1,0,P),[P/12,5*P/12]);near(1/s(7*P/6),-2);near(1/ta(P/6),3**.5);close(trig(lambda v:2*co(v)**2+co(v),0,tw),[P/2,3*P/2,2*P/3,4*P/3]);ineq(lambda v:co(v)>=2**.5/2,[(-P/4,P/4)],-P,P);ineq(lambda v:2*s(v)<-3**.5,[(4*P/3,5*P/3)],0,tw);ineq(lambda v:ta(v)<0,[(P/2,P)],0,P);close(trig(lambda v:3*s(v)-2,0,tw),[.730,2.412]);ineq(lambda v:6*s(P*v/10)+8>=11,[(5/3,25/3)],0,20)
assert len(trig(lambda v:s(v)-1/3,0,2*tw))==4 and len(trig(lambda v:ta(3*v)-1,0,P))==3 and len(trig(lambda v:s(v)**2-.25,0,tw))==4;ineq(lambda v:co(v)<0,[(P/2,3*P/2)],0,tw);ineq(lambda v:s(v)<=-.5,[(7*P/6,11*P/6)],0,tw)
