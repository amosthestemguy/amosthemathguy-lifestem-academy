from _ch00_01 import *
A=(2,3,4,5,6,9,10); dv=lambda n:[k for k in A if n%k==0]; dig=lambda f:[k for k in range(10) if f(k)]
for n,k in((548,2),(735,5),(370,10),(471,3),(918,9),(1524,4),(426,6)): assert n%k==0
assert dv(360)==list(A) and 785%2 and 785%5==0 and 785%10 and dv(3190)==[2,5,10] and 5832==9*648 and 1234%3 and 471%9 and 7316%4==0 and 2026%4==2
assert dig(lambda k:(407+10*k)%9==0)==[7] and dig(lambda k:(710+k)%4==0)==[2,6] and 234%4==2 and 234//9==26
y=lambda n,k:yn(n%k==0)
pr('topics/01-11',[y(735,5),y(581,2),y(390,10),y(2004,3),y(6543,9),y(4571,9),y(3418,4),y(6732,4),y(528,6),dv(4356),dv(1125),dig(lambda k:(305+10*k)%9==0),dig(lambda k:(520+k)%3==0),dig(lambda k:(280+k)%6==0),f'4: {y(1236,4)}; 9: {y(1236,9)}',[n for n in range(10,100) if n%30==0 and sum(map(int,str(n)))==6]])
