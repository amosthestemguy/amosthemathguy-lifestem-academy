from _c0104 import *
import math
t=T('02-90'); P,E=t.P,t.E; y=symbols('y'); lg=math.log10; r2=lambda v:Rational(f'{v:.2f}')
E(1,r2(lg(20)/lg(3)));E(2,r2(lg(5)/(lg(5)-lg(2))));assert abs(5**(1.7565-1)-2**1.7565)<.01
def Q(a,b,c,B): return sorted(math.log(float(v))/math.log(B) for v in solve(a*y**2+b*y+c) if v>0)
E(3,*[round(v,9) and Integer(round(v)) for v in Q(1,-12,27,3)]);E(4,*[2**u for u in solve(y+6/y-5)])
P(1,r2(lg(12)/lg(5)));P(2,r2(lg(2)/(lg(3)-lg(2))));P(3,*[Integer(round(v)) for v in Q(1,-12,32,2)]);P(4,*[3**u for u in solve(y+2/y-3)]);P(5,1,r2(Q(2,-11,5,5)[0]));t.done()
