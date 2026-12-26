from _c0104 import *
import math
t=T('02-99'); P,M=t.P,t.M; R=Rational; r=sqrt
M(1,32**R(2,5)*9**R(-1,2));M(2,[x for x in range(9) if 9**(2*x)==27**(x+1)][0]);M(3,[x for x in range(9) if 2**(x+2)+2**x==40][0]);M(4,-3);assert R(3)**-3==R(1,27)
M(5,round(math.log2(48/3)));M(6,[x for x in range(2,9) if x**5==32][0]);M(7,R(3,2));assert 25**R(3,2)==125;M(8,r'\bar{3}.4969');assert abs(math.log10(.00314)-(-3+.4969))<5e-5
M(9,R('1.5562'));assert abs(2*.3010+2*.4771-1.5562)<1e-9;M(10,r(200)-r(72));M(11,14/r(7));M(12,expand((r(11)-3)*(r(11)+3)))
assert all(27**n*9**(n+1)==9*3**(5*n) for n in range(5));P(13,9,0,1);assert [x for x in range(-5,6) if R(5)**(2*x)-6*R(5)**x+5==0]==[0,1]
x=symbols('x');assert [v for v in solve((x+6)*(x-1)-8) if v>1]==[2];P(14,2,R(9,4));assert abs(math.log(27,4)*math.log(8,9)-2.25)<1e-12
sf=lambda v:R(f'{v:.3e}')
for L,v in((2.7589-1.5378,574/34.5),(1.7589/3,57.4**(1/3)),(-2+.3636-1.5378,.0231/34.5)): assert sf(10**L)==sf(v);P(15,sf(v))
P(16,r(12)+r(75)-r(27),radsimp((1+r(5))/(3-r(5))),7,r(22));assert expand((3+r(2))*(3-r(2)))==7 and expand((3+r(2))**2+(3-r(2))**2)==22;t.done()
