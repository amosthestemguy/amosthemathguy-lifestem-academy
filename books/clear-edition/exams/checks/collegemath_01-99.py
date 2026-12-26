from _cm import *
from math import lcm
sq=lambda n:round(n**.5)**2==n
yes(1,not sq(12) and sq(144),'sqrt12');P(2,'integers');P(3,abs(4-11)-3);yes(4,[n%36==0 for n in(5436,3418,2214,7326)]==[1,0,0,0],5436);assert 4*9*5==180;P(5,'2^2cdot3^2cdot5');P(6,gcd(84,126));P(7,lcm(18,24));P(8,lcm(12,20))
O=range(1,20,2);yes(9,all(m*n%2 for m in O for n in O),'$mn$');yes(10,{n%4 for n in range(7,200,12)}=={3},3);assert abs(4e5*3e-2-1.2e4)<1e-6;P(11,'1.2times10^4');assert abs(5.8e-5-.000058)<1e-12;P(12,'10^-5');assert 6e8/1.5e3==4e5;P(13,'4times10^5');P(14,2*144);P(15,72000//3600);P(16,6.35,6.45);P(17,4);yes(18,8<70**.5<9,'8 and 9');yes(19,-4<-1<2,'-|-4|, -1,|-2|');P(20,sum(45%d==0 for d in range(1,46)))
done(exam=True)
