from _c567 import *
R=Rational
Tn=lambda A,D,m:A+(m-1)*D
Sn=lambda A,D,m:sum(Tn(A,D,i) for i in range(1,m+1))
def wh(A,D,v): return R(v-A,D)+1
def tw(i,u,j,v): s=solve([a+(i-1)*b-u,a+(j-1)*b-v],[a,b]); return s[a],s[b]
E(1,Tn(3,4,10));E(2,Tn(20,-3,15));E(3,expand(Tn(5,3,n)));E(4,wh(4,5,99));E(5,wh(7,3,100));E(6,wh(6,4,86));s=tw(3,11,8,31);E(7,*s,Tn(*s,20));E(8,R(28,2));z=solve(2*k-(k+1)-(4*k-3-2*k))[0];E(9,z,'3,4,5');assert (z+1,2*z,4*z-3)==(3,4,5)
E(10,Sn(1,1,6));E(11,Sn(5,3,20));assert Sn(1,3,10)==145;E(12,10);E(13,sum(range(3,100,3)),len(range(3,100,3)));A=R(55*2,5)-17;D=(17-A)/4;E(14,A,D,Sn(5,3,12));assert (A,D)==(5,3)
W(Tn(20,4,25),Sn(20,4,25))
P(1,Tn(2,5,12));P(2,Tn(50,-4,20));P(3,expand(Tn(4,6,n)));P(4,'4,9,14');P(5,Tn(R(1,2),R(1,2),9));P(6,wh(3,7,143));P(7,'No',18.5);assert wh(5,4,75)==R(37,2);P(8,wh(12,3,99));P(9,*tw(4,13,9,33));P(10,R(24,2));P(11,solve(2*(2*k+1)-k-4*k+1)[0]);P(12,Sn(1,1,40));P(13,Sn(7,4,15));P(14,Sn(30,-3,10));assert Sn(2,3,10)==155;P(15,10);P(16,Sn(5000,1000,12));P(17,R(27,9));P(18,sum(range(7,100,7)))
A=R(78*2,6)-23;D=(23-A)/5;P(19,A,D,Tn(A,D,15));assert Sn(A,D,6)==78
done()
