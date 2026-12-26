from fractions import Fraction as F
from decimal import Decimal as D
# pictures: ruler arrow 3.15/.45=7th mark; bars 3/10, 10/10+7/10; line dot 2.08/.52=4; 2.6 -> 6 x .26, 3.1 -> 11 x .26; squares 47, 6, 50; practice 8/10, 35, dot 3/.5=6 -> 3.6
assert round(3.15/.45)==7 and round(2.08/.52)==4 and abs(1.56-.26*6)<1e-9 and abs(2.86-.26*11)<1e-9 and round(3/.5)==6
E=lambda s,f:F(D(s))==f
assert E('0.3',F(3,10)) and E('1.7',1+F(7,10)) and E('0.9',F(9,10)) and E('2.3',F(23,10)) and E('0.47',F(47,100)) and E('0.06',F(6,100)) and D('0.5')==D('0.50') and E('0.5',F(1,2))
assert D('3.1')>D('2.6') and sorted([1.5,.9,1.2])==[.9,1.2,1.5] and sorted([9.8,10.1,9.9])[0]==9.8
assert E('0.8',F(8,10)) and E('0.35',F(35,100)) and E('6.1',6+F(1,10)) and E('0.7',F(7,10)) and E('6.7',6+F(7,10)) and E('0.09',F(9,100)) and 4.8>4.2 and .4>.38
assert sorted([2.3,1.9,2.1,.8])==[.8,1.9,2.1,2.3] and D('1.6')*10==16 and E('0.2',F(1,5)) and D('3.4')*10==34 and (D('2.3')+D('2.9'))/2==D('2.6')
