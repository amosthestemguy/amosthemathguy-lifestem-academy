from vol2_ch01_02_tools import *
ex,pr=items('02-013z'); new=[ex.pop(i-1) for i in (7, 6, 5, 4)]; R=Rational; u=Symbol('u'); s=lambda e:solve(e,u)
L=lambda p,q:(lambda m:(m,p[1]-m*p[0]))(R(q[1]-p[1],q[0]-p[0]))   # slope and starting amount
assert s(500-25*u)==[20] and L((2,18),(5,12))==(-2,22) and R(18,20*12)==R(3,40)<=R(1,12) and round(1/12,3)==.083 and R(3,40)==R(75,1000)
assert s(30+22*u-360)==[15] and L((2,46),(7,16))[0]==-6 and R(3,2)*8+7==19 and R(60,1000)==R(6,100)
assert L((100,35),(300,75))==(R(2,10),15) and (R(48,4),R(48,6))==(12,8) and L((0,32),(100,212))==(R(9,5),32)
assert norm(pr[8][1])==thru((4,5),m=R(2,3)) and norm(pr[9][1])==thru((6,1),m=R(-1,2))   # practice 5: read from the formula by hand
print('02-013z examples',len(ex),'practice',len(pr))
# added examples: 4, 5, 6, 7
assert 80-4*5==60 and L((20,15),(60,35))==(R(1,2),5) and (R(30,2),R(30,5))==(15,6) and norm('y=\\dfrac{1}{2}x+\\dfrac{5}{2}')==thru((3,4),m=R(1,2))
