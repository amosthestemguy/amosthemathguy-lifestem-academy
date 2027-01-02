from vol2_ch11_13_helper import *
E,P,done=load('11-093')
new=[7, 8, 12, 16]; E0=E  # numbers of the added examples
def E(n,*v):  # n counts the first examples only
    for i in new: n+=(n>=i)
    E0(n,*v)
def A4(i,*v): E0(new[i-1],*v)  # the i-th added example
I=eye(2)
def inv(F,n,*r):
    A=M(*r); B=A.inv(); F(n,fmt(B).replace('\\\\','\\\\') if n not in(4,5,6) or F is P else fmt(B).replace('\\\\','\\\\[3pt]'))
for n,A in {1:[[2,1],[1,1]],2:[[3,2],[1,1]],3:[[1,2],[2,5]],4:[[4,7],[2,6]],5:[[5,0],[0,2]],6:[[1,3],[2,4]]}.items(): inv(E,n,*A)
def isinv(F,n,A,B): F(n,*(['Yes'] if A*B==I and B*A==I else ['No']+([A*B] if F is E or n==13 else [])))
isinv(E,7,M([2,3],[1,2]),M([2,-3],[-1,2])); isinv(E,8,M([2,0],[0,3]),M([3,0],[0,2])); isinv(E,9,M([-1,4],[1,-3]),M([3,4],[1,1]))
for F,n,A in [(E,10,[[2,4],[1,2]]),(E,11,[[3,-6],[-2,4]]),(P,10,[[6,4],[9,6]]),(P,11,[[5,-10],[-1,2]])]: assert M(*A).det()==0; F(n,'noinverse')
E(12,'k=%s'%solve(6*k-12,k)[0])
for n,A in {1:[[3,1],[5,2]],2:[[4,3],[1,1]],3:[[1,-2],[0,1]],4:[[7,5],[4,3]],5:[[0,1],[1,0]],6:[[2,0],[0,3]],7:[[2,1],[4,3]],8:[[1,2],[3,1]],9:[[-3,2],[-4,2]]}.items(): inv(P,n,*A)
isinv(P,12,M([5,3],[3,2]),M([2,-3],[-3,5])); isinv(P,13,M([1,2],[0,1]),M([1,0],[2,1])); P(14,'k=%s'%solve(M([k,5],[2,10]).det(),k)[0])
# added examples
A4(1,M([1,4],[0,1]).inv()); A4(2,M([6,5],[1,1]).inv()); A4(3,M([3,1],[2,1])*M([1,1],[2,3]),'No'); A4(4,'k=%s'%solve(M([5,k],[2,4]).det(),k)[0])
done()
