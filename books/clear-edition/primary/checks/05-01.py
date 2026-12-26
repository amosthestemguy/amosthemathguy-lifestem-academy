from fractions import Fraction as F
# pictures: bar A 1/2; bar B cut at 1 of 4 cm (not a half); pies 1/3, 3/4; bar 3/4; groups 2x6, 3x4, 4x5; bar 2.4+1.2+1.2=4.8 for 8+4+4=16; practice 1/3, 1/4, 2/3
assert 1-F(1,4)==F(3,4)
for f,n,a in [(F(1,2),12,6),(F(1,3),12,4),(F(1,4),20,5),(F(1,2),18,9),(F(1,3),21,7)]:assert f*n==a
assert F(1,2)*F(1,2)*16==4 and F(1,2)*F(1,2)==F(1,4) and 8+4+4==16
assert 6/F(1,4)==24 and 5/F(1,3)==15 and 2*45==90
# practice
assert 1/F(1,4)==4
for f,n,a in [(F(1,2),10,5),(F(1,4),8,2),(F(1,3),15,5),(F(1,2),26,13),(F(1,2),14,7)]:assert f*n==a
assert 1-F(1,4)==F(3,4) and F(1,2)*20-F(1,4)*36==1 and 7/F(1,4)==28 and 50/(1-F(1,2)-F(1,4))==200
