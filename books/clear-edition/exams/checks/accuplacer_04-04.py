# Topics 4.4 and 4.5: compares every number by code. The choices are typed again here from the page, right one first.
from fractions import Fraction as F
from math import isclose
f=F;o=lambda *v:list(v)==sorted(v)
# 4.4 examples
assert f(3,5)>f(58,100) and .7>.65 and f(7,8)==f(875,1000) and f(2,3)>f(66,100) and f(8,11)>f(5,7) and f(4,9)<f(1,2)<f(7,13)
assert o(f(22,100),f(2,9),f(1,4),f(3,10)) and o(f(7,5),f(145,100),f(3,2)) and o(-f(1,2),-f(45,100),-f(4,10)) and f(1,2)<f(5,8)<f(3,4)
assert [f(1,3)<v<f(4,10) for v in(f(3,10),f(3,8),f(2,5),f(42,100))]==[0,1,0,0] and f(1,20)>f(45,1000)>f(9,1000)
# 4.4 practice 1-12
assert f(2,5)<f(45,100) and f(5,8)>f(6,10) and f(1,3)>f(33,100) and -f(12,10)>-f(5,4) and f(7,12)>f(5,9) and f(6,11)>f(9,19)
assert o(f(58,100),f(6,10),f(5,8)) and o(f(12,100),f(3,20),f(1,6),f(1,5)) and o(f(9,4),f(23,10),f(235,100)) and o(-f(8,10),-f(3,4),-f(7,10))
only=lambda L:L==[1]+[0]*3
v=[f(7,10),f(67,100),f(2,3),f(66,100)];assert v[0]==max(v)
v=[f(49,1000),f(1,20),f(1,2),f(51,1000)];assert v[0]==min(v)
q=f(3,8);assert only([q>f(35,100),q<f(35,100),q==f(38,100),q>f(4,10)])
a,b,c=f(1,5),f(1,4),f(3,10);assert only([o(a,b,c),o(b,a,c),o(c,b,a),o(a,c,b)])
assert only([f(6,10)<v<f(7,10) for v in(f(13,20),f(3,5),f(3,4),f(65,1000))])
v=[abs(1-u) for u in(f(98,100),f(9,10),f(105,100),f(11,10))];assert v[0]==min(v) and v.count(v[0])==1
assert only([f(1,4)<v<f(1,3) for v in(f(3,10),f(1,5),f(35,100),f(4,10))]);assert f(1,3)>f(3,10)>f(1,4)
assert only([f(35,1000)==v for v in(f(35,1000),f(35,100),f(35,10),f(35,10000))]) and -f(2,3)<-f(6,10)
# 4.5
assert 398+157==555 and 523-198==325 and [64+29==v for v in(63+28,65+30,63+30,60+30)]==[0,0,1,0] and 7*98==686 and 6*43==258 and 25*48==1200 and 16*35==560 and 23*7+23*3==230
assert f(48,10)/f(6,100)==80 and f(450,18)==25 and [36/f(4,10)==v for v in(f(36,40),90,9,360/f(4,100))]==[0,1,0,0] and f(35,100)*80==28 and f(16,100)*25==4 and f(3,4)==f(70,100)+f(5,100) and round(7/8+12/13)==2 and 60-12*f(5,100)==f(594,10)
assert (297+468,804-396,9*52,5*99,25*36,14*45,37*10,f(56,10)/f(7,100),f(15,100)*60,f(12,100)*50,18*5/9,f(4,5)-f(4,10))==(765,408,468,495,900,630,370,80,9,6,10,f(4,10))
for t,w in((58+36,(94,98,84,96)),(700-295,(405,415,395,400)),(8*47,(400-24,397,327,424)),(12*15,(180,720,45,130)),(8,(8,f(24,30),80,f(24,300)))):assert only([t==u for u in w])
assert only([u!=f(6,10) for u in(f(6,100),f(3,5),f(60,100),f(12,20))]) and abs(48.9*.51-25)<.1 and 15*4*f(3,4)==45 and 4*(5+f(1,2))==22 and only([9==u for u in(f(45*20,100),10,f(180,100),18)])
print('4.4 and 4.5 ok')
