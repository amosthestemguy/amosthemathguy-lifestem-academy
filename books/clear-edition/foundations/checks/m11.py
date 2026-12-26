# pictures, names and proofs (checked by eye): practice 4 (which test); the plan is drawn at 1 cm to 10 m
from _g11 import *
t=T('missions/11'); t.ex(1,F(28,10),F(15,10)); t.ex(2,2*F(9)/F('1.5')); h=isqrt(50**2-30**2); assert hypot(3,4)==5
a=degrees(atan(4/3)); assert round(a)==53 and round(180-2*a)==74; assert abs(pi*.8**2-2)<.02
t.ans([6*10,'%d m'%h,[53,180-2*53],'SSS',[F(4*180,6),6*6],180-60-35,F(3,2),[10*10,2*100],[20*10**2,F(2000,1000)]])
