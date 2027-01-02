# Answers of exams/precalculus/06-01.tex, computed from the problems. Idea answers (words, pictures, reading) were solved again by hand.
from pc import *
near(2.4*math.exp(.5)-3,.957);near(2*math.log(13/2.4),3.379);f=lambda v:v**3-6*v+2;assert f(2)==-2;close(fsol(f,-5,5),[-2.602,.340,2.262]);r=fsol(lambda v:f(v)-math.log2(v+6),-5.9,5);near(max(r),2.536);assert sum(v>0 for v in r)==1
near(math.log2(25),4.644);near(math.log2(5),2.322);eq(R(15,7),(4*x-1).subs(x,4)/7);near(15/7,2.143);close(Poly(x**3+3*x**2-9*x-14).nroots(),[-4.332,-1.251,2.583]);eq(expand((x**2-5)*(x+3)-(4*x-1)),x**3+3*x**2-9*x-14);near(3*math.log(2),2.079);near(math.e**2-1,6.389);close(Poly(x**4-3*x**2+x).nroots(),[-1.879,0,.347,1.532])
