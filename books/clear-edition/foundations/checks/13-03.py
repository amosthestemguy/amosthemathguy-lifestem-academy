from _c13 import *
table(src('13-03')); inv=lambda t,v:[a for a in A if abs(t[a]-v)<1e-9][0]; d=r'^\circ'; e=lambda v:'%d'%v+d; f=lambda v:'%.1f'%v+d
assert inv(T,1)==45 and inv(S,.5)==30 and inv(C,.342)==70 and inv(S,5/10)==30 and inv(T,.8391)==40 and inv(C,3/6)==60 and inv(S,.342)==20
near(D(atan(.75)),36.87); assert 5*5-3*3==4*4
near(147/115,1.278,3); near(D(atan(1.278)),52,0); near(D(atan(146.6/115)),52,0)
assert 8*8+15*15==17*17
ans('13-03',e(inv(C,.5)),e(inv(S,.7071)),e(inv(T,1.7321)),e(inv(S,.6428)),e(inv(C,4/8)),e(inv(T,.7002)),e(inv(S,6/12)),e(inv(T,7/7)),f(D(atan(.5))),f(D(atan(5/12))),
 r'\frac{15}{17} and \frac{15}{8}',e(inv(S,1/2)),f(D(atan(1/10))),e(inv(T,4/(8/2)))); print('ok')
