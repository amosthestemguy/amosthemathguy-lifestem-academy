from _c567 import *
R=Rational
Sg=lambda A,q,m:sum(A*R(q)**i for i in range(m))
def Si(A,q): assert abs(q)<1; return R(A)/(1-R(q))
hw=lambda A,q,v:next(i for i in range(1,40) if Sg(A,q,i)==v)
h=R(1,2)
E(1,Sg(2,3,6));E(2,Sg(48,h,5));E(3,Sg(1,-2,6));E(4,hw(3,2,381));E(5,R(200,Sg(1,3,4)));E(6,Si(h,h));E(7,Si(18,R(1,3)));E(8,Si(20,-h));E(9,'No');E(10,1-R(10,40));E(11,Si(R(7,10),R(1,10)));E(12,Si(R(36,100),R(1,100)));E(13,6+2*Si(3,h))
z=solve(24*x*(1-x)-6);assert z==[h];E(14,h,6/h);assert Si(12,h)==24
W(Si(60,R(1,4)),3.75)
P(1,Sg(1,2,7));P(2,Sg(4,3,5));P(3,Sg(96,h,6));P(4,Sg(2,-3,5));P(5,hw(5,2,315));P(6,R(62,Sg(1,5,3)));P(7,Si(12,h));P(8,Si(45,R(1,3)));P(9,Si(8,-R(1,4)));P(10,'No');P(11,30*(1-R(2,5)));P(12,1-R(24,36));P(13,Si(R(4,10),R(1,10)));P(14,Si(R(15,100),R(1,100)));P(15,9+2*Si(6,R(2,3)));P(16,Sg(1000,2,8));P(17,Si(1,R(3,5)));P(18,2,Sg(7,2,8));assert 7*8==56
assert solve(32*x*(1-x)-8)==[h];P(19,8/h,h,Sg(16,h,4))
done()
