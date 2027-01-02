from fractions import Fraction as F
mx=lambda ok:max(n for n in range(2000) if ok(n)); mn=lambda ok:min(n for n in range(2000) if ok(n))
assert mx(lambda r:12+3*r<=60)==16 and [F('1.8')*c+32 for c in (2,8)]==[F('35.6'),F('46.4')] and (500-8,500+8)==(492,508)
assert mx(lambda b:80+60*b<=900)==13 and mx(lambda c:250+85*c<=1200)==11 and mn(lambda s:F(78+85+90+s,4)>=85)==87 and mn(lambda w:140+25*w>=400)==11
assert mn(lambda m:15+F(5,100)*m>=40)==500 and (2-F(1,2),30-F(1,2))==(F(3,2),F(59,2)) and (F(40,2)-8,F(60,2)-8)==(12,22) and (21-2,21+2)==(19,23)
assert (50-F('.3'),50+F('.3'))==(F('49.7'),F('50.3')) and (10-F('.2'),10+F('.2'))==(F('9.8'),F('10.2'))
