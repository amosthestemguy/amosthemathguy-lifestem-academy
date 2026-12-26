from vol2_ch01_02_tools import *
u=Symbol('u'); s=lambda e:solve(e,u); R=Rational; ex,pr=items('01-999')
assert s(8*u+20-92)==[9] and s(25+u/10-15-R(15,100)*u)==[200] and 25+200*R(1,10)==45 and s(u/3+u/4-14)==[24]   # examples
assert s(u-45-310)==[355] and s(R(7,2)+R(9,5)*u-R(43,2))==[10] and s(2*u+16-46)==[15] and s(3*u+3-72)==[23]
assert s(200-6*u-80-4*u)==[12] and s(R(2,5)*u+R(1,3)*u+8-u)==[30] and s(1200*u*3-180)==[R(5,100)]
v=Symbol('v',real=True); assert solveset(Abs(v-500)-12,v,S.Reals)=={488,512} and R(270,15)*40==720 and s(45*u+55*u-250)==[R(5,2)]
print('01-999 examples',len(ex),'practice',len(pr))
