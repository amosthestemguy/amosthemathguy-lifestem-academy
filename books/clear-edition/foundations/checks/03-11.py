# Number lines checked by eye: open/closed circle and direction agree with each solution.
from fractions import Fraction as F; from readpr import check
G=[F(i,4) for i in range(-60,61)]
def same(f,g): assert all(f(x)==g(x) for x in G)
same(lambda x:x+5>9,lambda x:x>4);same(lambda x:3*x-2<=10,lambda x:x<=4);same(lambda x:x/3>=2,lambda x:x>=6);same(lambda x:-3*x>=6,lambda x:x<=-2);same(lambda x:5-2*x<11,lambda x:x>-3);same(lambda x:3*(x-2)>5*x+4,lambda x:x<-5)
I=range(-30,31); W=range(0,31)
assert [x for x in W if 2*x+1<9]==[0,1,2,3] and [x for x in I if -3<2*x+1<=7]==[-1,0,1,2,3] and max(b for b in W if 310+12*b<=400)==7
same(lambda x:x-3>4,lambda x:x>7);same(lambda x:2*x<10,lambda x:x<5);same(lambda x:4*x+1>=13,lambda x:x>=3);same(lambda x:x/3<=2,lambda x:x<=6);same(lambda x:-x>5,lambda x:x<-5);same(lambda x:7-3*x>=1,lambda x:x<=2);same(lambda x:4-5*x<24,lambda x:x>-4);same(lambda x:2*(x-1)<=4*x+6,lambda x:x>=-4);same(lambda x:3*x+2>11,lambda x:x>3)
assert max(k for k in W if 500+150*k<=2000)==10 and min(y for y in W if 104+6*y>=120)==3
check('topics/03-11',['$x>7$','$x<5$',r'$x\geq 3$',r'$x\leq 6$','$x<-5$',r'$x\leq 2$','$x>-4$',r'$x\geq -4$','$x<-1$','$x>3$; open circle at 3',[x for x in W if 3*x-1<11],[x for x in I if -2<=x<3],[x for x in I if -5<=3*x+1<10],r'$[-1,\infty)$','10 km','3 years'])
