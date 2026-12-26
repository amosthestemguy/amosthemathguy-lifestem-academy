from _c14 import *
t=T('04-02');E,P=t.E,t.P
D=lambda n,k:'yes' if n%k==0 else 'no'
L=lambda x:', '.join(map(str,x))
# pictures: 4 tens as 9+1 and 5 ones; grid 1-40; blocks 234 and 123; 10x10 square; grid 41-60 with 42,45,50,54,55,60
assert 45%9==0 and [n for n in range(1,41) if n%5==0]==[5,10,15,20,25,30,35,40]
for n,k in((548,2),(735,5),(370,10),(471,3),(918,9),(1524,4)):assert n%k==0
E(1,'5,\\ 15,\\ 25,\\ 35','10,\\ 20,\\ 30,\\ 40')
for i,n in((2,785),(3,3190)):E(i,*[f'{k}:\\text{{ {D(n,k)}}}' for k in(2,5,10)])
E(4,D(234,3),234//3);E(5,D(1234,3));E(6,D(5832,9),5832//9);E(7,*[f'{k}:\\text{{ {D(471,k)}}}' for k in(3,9)]);E(8,D(7316,4));E(9,D(2026,4),26//4,26%4)
A=(2,3,4,5,9,10);assert all(360%k==0 for k in A);E(10,2,5,10,3,9,4);S=[d for d in range(10) if (407+10*d)%9==0];assert S==[7];E(11,477,477//9);S=[d for d in range(10) if (710+d)%4==0];assert S==[2,6];E(12,712,716)
assert [D(1275,k) for k in(3,5,9)]==['yes','yes','no'];t.W('Rows of 3: yes','Rows of 5: yes','Rows of 9: no')
P(1,*[n for n in(42,45,50,54,55,60) if n%10==0]);P(2,D(123,3))
for i,(n,k) in enumerate(((735,5),(581,2),(2004,3),(6543,9),(1316,4)),3):P(i,D(n,k))
P(8,L(k for k in A if 240%k==0));P(9,L(k for k in A if 1125%k==0));S=[d for d in range(10) if (305+10*d)%9==0];assert S==[1];P(10,1);P(11,L(d for d in range(10) if (520+d)%3==0));S=[n for n in range(10,100) if n%30==0 and n//10+n%10==6];assert S==[60];P(12,60);t.done()
