from fractions import Fraction as R
sh=lambda t,*r:[R(t,sum(r))*i for i in r]
f=lambda a,b,p=1:(p*R(a,b)*1+1)          # (p a + b)/b from a/b
assert f(3,4)==R(7,4) and f(7,4)==R(11,4) and f(2,3,2)==R(7,3) and R(7*2,9*2)==R(7,9)
assert sh(32,3,5)==[12,20] and sh(33,4,7)==[12,21] and sh(25,2,3)==[10,15] and 8/R(2,3)==12
assert (2.25*12,3.5*12)==(27,42) and 7.5*24/12==15 and 25*18/100==4.5 and (R(34,10)*R(5,2),2*2.5,R(34,10)*R(5,2)*5)==(8.5,5,42.5) and R(60,25)==R(24,10)
# practice
assert f(5,2)==R(7,2) and f(1,6)==R(7,6) and f(3,4,3)==R(13,4) and R(5*3,11*3)==R(5,11)
assert 12*R(5,6)==10 and R(3*15,9)==5 and sh(44,2,9)==[8,36] and sh(28,3,4)==[12,16] and 9/R(3,4)==12
assert 3*8==24 and 4*50/100==2 and 25/5==5 and (2.5*6,4*6,15*24)==(15,24,360) and 8*72/12==48
# Added examples (numbers above are from before they were added):
assert 4*R(3)==3*R(4) and R(3,4)/4!=3/R(4)/3 and 6/R(2,5)==15 and 6+15==21 and sh(35,3,4)==[15,20]
