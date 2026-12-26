# Reasoned by hand: 0.1010010001... has growing gaps, so no repeating block; pi/2 irrational because pi is.
from sympy import *; from readpr import check
R=Rational
ps=lambda n:sqrt(n).is_rational
assert R('0.35')==R(7,20) and 9*R(7,3)==21 and ps(16) and not ps(20) and sqrt(R(9,25))==R(3,5)
assert 36<40<49 and abs(R('6.3')**2-40)<abs(R('6.4')**2-40) and round(float(sqrt(40)),1)==6.3 and 3.1<pi<R(22,7)<sqrt(10)
assert str(N(sqrt(10),12))[:6]=='3.1622' and str(N(pi,12))[:6]=='3.1415' and str(N(R(22,7),12))[:6]=='3.1428'
assert 90**2*2==16200 and 127**2==16129<16200<16384==128**2 and not ps(16200)
rat=lambda x:'rational' if x.is_rational else 'irrational'
assert 7**2<60<8**2 and 7**2<50<8**2 and not ps(50) and 1.4<sqrt(2)<1.5 and 2<sqrt(5)<3 and 3.14<pi and R(27,99)==R(3,11) and round(float(sqrt(90)),1)==9.5
check('topics/05-10',[R('0.125'),R(8,9),1+R(6,9),*[rat(z) for z in (-R(5,8),sqrt(36),sqrt(15),sqrt(R(4,49)),R(27,99),pi/2)],(7,8),R('9.5'),r'$1.4,\;\sqrt{2},\;\dfrac{3}{2}$','2.5 and $','no; between 7 m and 8 m','less'])
from readpr import prs
for i,z in zip(range(3,9),(-R(5,8),sqrt(36),sqrt(15),sqrt(R(4,49)),R(27,99),pi/2)): assert prs('topics/05-10')[i][1]==rat(z)
