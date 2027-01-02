from fractions import Fraction as F
D=lambda s:F(str(s)); T=lambda total,b,m:(D(total)-D(b))/D(m)
assert D(1.5)*6+4==13 and D(0.1)*150+20==35 and T(71,15,8)==7
assert T(200,50,15)==10 and D(2.5)*8+4==24 and 20*12+30==270 and T(17.5,5,0.25)==50 and T(0,20,-2)==10
m=F(25-40,5-0); assert m==-3 and m*5+40==25 and F(6-3,2-1)==F(9-3,3-1)==3
assert 5-(-3)==8 and 2*((2+4)+(1+3))==20 and (2+4)*(1+3)==24 and (0-5,0+3-2)==(-5,1)
