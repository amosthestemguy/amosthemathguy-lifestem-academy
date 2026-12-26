from fractions import Fraction as F
def simp(a,b,c,d):f=F(a,b);assert (f.numerator,f.denominator)==(c,d)
def mix(a,b,w,n,d):assert divmod(a,b)[0]==w and F(a,b)==w+F(n,d) and F(n,d)<1 and F(n,d).denominator==d
# pictures: cpa strip 3 of 4.5 wide shaded, halved the long way (2/3=4/6); bars 2/3=8/12, 1/2=5/10, 6/8=3/4; pies 4/4+3/4, bars 5/5 x3 + 2/5, pies 3/3 x2 + 1/3
assert F(2,3)==F(4,6)==F(8,12) and F(1,2)==F(5,10) and F(2,5)==F(4,10)==F(6,15)==F(8,20)
simp(6,8,3,4);simp(18,24,3,4);simp(36,60,3,5);assert F(36,60)==F(18,30)
mix(7,4,1,3,4);mix(17,5,3,2,5);mix(50,8,6,1,4);mix(22,8,2,3,4);assert 2+F(1,3)==F(7,3) and 2+F(3,8)==F(19,8)
assert F(3,5)==F(6,10) and 2+F(1,4)==F(9,4) and F(1,3)==F(3,9) and F(3,4)==F(15,20)
simp(4,10,2,5);simp(15,25,3,5);simp(28,42,2,3);mix(9,4,2,1,4);mix(23,6,3,5,6);assert 1+F(4,7)==F(11,7) and 5+F(2,3)==F(17,3)
assert F(4,6)==F(10,15)==F(2,3)!=F(9,12);mix(27,6,4,1,2);simp(96,144,2,3)
