from _c14 import *
t=T('03-02');E,P=t.E,t.P
# the table and every grid are drawn by code from the products
assert 3*7+7==4*7;E(1,7*8);E(2,*range(8,41,8));E(3,6*1,6*0);E(4,10*9,10*12);E(5,10*6-6);E(6,10*7,2*7,12*7);E(7,5*8+8);E(8,2*(2*9))
assert all(sum(map(int,str(9*k)))==9 for k in range(1,11)) and [9*k//10 for k in range(1,11)]==list(range(10)) and [9*k%10 for k in range(1,11)]==list(range(9,-1,-1))
E(9,'1+8=9');E(10,63//9);E(11,9*12);S=[n for n in range(1,30) if n%6==n%8==0];assert S==[24];E(12,24);t.W(11*8,12*8)
for i,v in enumerate((6*7,9*5,3*8,6*9,7*7,8*9,11*6,12*12,0),1):P(i,v)
P(10,', '.join(str(8*k) for k in range(1,6)));P(11,96//8);P(12,next(n for n in range(20) if n*n==64));P(13,56)
S={(a,b) for a in range(1,13) for b in range(a,13) if a*b==36};assert S=={(3,12),(4,9),(6,6)};P(14,'3\\times 12','4\\times 9','6\\times 6')
S=[n for n in range(31,50) if n%6==n%8==0];assert S==[48];P(15,48);t.done()
