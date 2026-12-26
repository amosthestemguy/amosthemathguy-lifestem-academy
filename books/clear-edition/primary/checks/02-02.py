from _c14 import *
t=T('02-02');E,P=t.E,t.P
B=lambda f,ok=range(200):next(n for n in ok if f(n))
# pictures: six rows of 10 split 0-10 to 5-5; bars 7+3, 3+7 (tens), 12 and 5+7, 7+9; bond circles; balance 9=9; practice bars 4+6, circles 8,6,2
E(1,*[f'{a}+{10-a}' for a in range(6)]);E(2,10-7);E(3,B(lambda n:30+n==100));E(4,50+30,80-30);assert 8+5==13;E(5,'13-5=8','13-8=5');assert 9+6==15;E(6,'15-6=9','15-9=6')
assert 5+4==3+6;E(7,5+4);E(8,B(lambda n:12==5+n));E(9,B(lambda n:5+n==4+7));E(10,B(lambda n:7==n-9));E(11,100-60)
S=[(r,10-r) for r in range(11) if r-(10-r)==4];assert S==[(7,3)];t.W(7,3)
P(1,6);P(2,'6+2=8','2+6=8','8-2=6','8-6=2')
for i,f in enumerate((lambda n:8+n==10,lambda n:n+5==10,lambda n:60+n==100,lambda n:n==20+50,lambda n:n==90-30,lambda n:15==8+n,lambda n:9==n+4,lambda n:14==n-6,lambda n:n+3==6+6),3):P(i,B(f))
assert 8+5==7+6;P(12,'Yes',8+5);P(13,100-40);P(14,B(lambda n:9+n==20-4));t.done()
