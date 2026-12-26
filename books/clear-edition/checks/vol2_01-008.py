from vol2_ch01_02_tools import *
ex,pr=items('01-008'); t,b,c=symbols('t b c'); R=Rational; s=lambda e:solve(e,t)[0]
boat=lambda d,x,y:(lambda r:(r[b],r[c]))(solve([(b+c)*x-d,(b-c)*y-d],[b,c]))
# examples 1-13
assert (40*3,R(150,50),R(210,3),60*R(40,60),3*14+2*18,R(78,5))==(120,3,70,40,78,R(156,10))
assert [s(55*t+65*t-480),s(60*t+80*t-360),s(3*t+4*t-14),s(60*t-40*(t+2)),s(60*t-45*(t+R(3,2))),s(15*t-5*(t+1))]==[4,R(18,7),2,4,R(9,2),R(1,2)]
assert 10.5+4.5==15 and round(18/7,2)==2.57 and boat(36,2,3)==(15,3) and s(1200/(t+50)-1000/(t-50))==550
# practice 1-14
assert (48*R(5,2),R(180,72),R(4050,45),50*R(90,60),R(2*60+3*50,5))==(120,R(5,2),90,75,54)
assert [s(110*t-330),s(100*t-300),s(950*t-1900),s(60*t-45*(t+1)),s(12*t-4*(t+2))]==[3,3,2,3,1]
assert boat(48,3,4)==(14,2) and R(24)/(R(12,4)+R(12,6))==R(48,10) and s(900/(t+30)-780/(t-30))==420
print('01-008 examples',len(ex),'practice',len(pr))
# added examples: 6, 10, 14, 18
assert R(120)/(R(60,30)+R(60,60))==40 and (6+8)*R(3,2)==21 and s(5*t-3*(t+R(1,3)))==R(1,2) and R(24,8)+R(24,12)==5
