from fractions import Fraction as F
# pictures: bars are equal parts with the value of one part in each; girls bar 2.9 cm : 2.32 cm = 5 : 4
for a,b,n,r in [(3,4,12,9),(1,5,30,6),(1,6,18,3),(1,8,40,5),(3,4,20,15),(2,3,21,14),(3,8,24,9),(2,5,500,200),(5,6,42,35),(3,8,48,18)]:assert F(a,b)*n==r and n//b*a==r
assert 36-F(5,9)*36==16 and abs(2.9/5-2.32/4)<1e-9 and 200-F(3,4)*200==50
assert 18/F(2,3)==27 and 12/F(3,5)==20
P=[(3,4,24,18),(2,5,35,14),(1,3,18,6),(1,7,42,6),(2,3,15,10),(3,8,40,15),(4,5,60,48),(5,6,36,30),(7,10,300,210),(5,8,40,25),(3,8,24,9)]
for a,b,n,r in P:assert F(a,b)*n==r
assert 60-F(3,5)*60==24 and 11/F(1,4)==44 and 18/F(3,4)==24
b=F(4,9)*270;assert b==120 and 270-b==150 and 270-2*b==30
