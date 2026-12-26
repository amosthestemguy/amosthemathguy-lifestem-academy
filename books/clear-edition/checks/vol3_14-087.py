from sympy import *
R=Rational; gm=lambda a,b:sqrt(a*b)
alt=lambda a,b:R(a*b)/sqrt(a*a+b*b); piece=lambda leg,o:R(leg**2)/sqrt(leg**2+o**2)
assert [gm(4,9),gm(2,18),gm(5,10)]==[6,6,5*sqrt(2)]
assert [gm(8,18),gm(5,20),R(64,4),4+16]==[12,10,16,20]
assert [gm(4,16),gm(3,15),gm(12,15)]==[8,3*sqrt(5),6*sqrt(5)]
assert [25-9,gm(9,16),gm(9,25),gm(16,25)]==[16,12,15,20]
assert [alt(15,20),alt(5,12),alt(9,12),piece(9,12),piece(12,9)]==[12,R(60,13),R(36,5),R(27,5),R(48,5)]
# practice
assert [gm(3,12),gm(6,8),gm(4,9),R(144,9),gm(6,24),gm(2,8),5+R(100,5),gm(16,36),gm(5,20)]==[6,4*sqrt(3),6,16,12,4,25,24,10]
assert [gm(6,30),gm(24,30),gm(4,16),gm(12,16)]==[6*sqrt(5),12*sqrt(5),8,8*sqrt(3)]
assert [alt(12,16),alt(10,24),piece(6,8),piece(8,6)]==[R(48,5),R(120,13),R(18,5),R(32,5)] and round(120/13,1)==9.2
# Added examples (numbers above are from before they were added):
assert gm(3,27)==9 and R(36,4)==9 and gm(4,9)==6 and alt(3,4)==R(24,10)
