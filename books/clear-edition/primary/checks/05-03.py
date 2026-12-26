from fractions import Fraction as F
# pictures: lines 3/4, 2/5 (2.08/5.2), 3/2 of 2 wholes; wall 1,2,3,4,6,8; bars 1/2=4/8, 2/3 v 3/4, 3/7 v 5/7; practice dot 4.5/5.4
assert abs(2.08/5.2-2/5)<1e-9 and abs(4.5/5.4-5/6)<1e-9
assert F(1,2)==F(2,4)==F(4,8) and F(1,3)>F(1,4) and F(3,4)>F(2,3) and F(5,7)>F(3,7) and F(3,2)>1
assert sorted([F(1,2),F(1,4),F(1,3)])==[F(1,4),F(1,3),F(1,2)]
assert sorted([F(5,8),F(1,8),F(7,8),F(3,8)])==[F(k,8) for k in(1,3,5,7)]
assert F(3,8)<F(1,2)<F(4,6) and F(5,6)>F(3,4) and 1-F(5,6)<1-F(3,4)
assert F(1,2)>F(1,5) and F(1,6)<F(1,3) and F(7,9)>F(4,9) and F(3,5)>F(4,8) and F(1,2)/F(1,4)==2 and 1/F(1,3)==3 and F(2,6)==F(1,3)
assert sorted([F(1,5),F(1,2),F(1,8),F(1,3)])==[F(1,8),F(1,5),F(1,3),F(1,2)]
assert sorted([F(7,10),F(3,10),F(9,10),F(1,10)])==[F(k,10) for k in(1,3,7,9)]
assert F(5,8)>F(1,2) and F(4,3)-1==F(1,3)
L=[F(1,2),F(3,8),F(5,8),F(1,4)];assert max(L)==F(5,8) and min(L)==F(1,4)
