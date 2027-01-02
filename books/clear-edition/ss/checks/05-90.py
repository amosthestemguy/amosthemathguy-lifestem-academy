from _c567 import *
r=symbols('r',real=True);S1=lambda q:solve_univariate_inequality(q,r,relational=False)
E(1,'2x^2+1',expand((2*x+1)**2));E(2,r'\frac{2x+1}{3}');assert simplify((3*(2*x+1)/3-1)/2-x)==0;E(3,r'x\ge3',r'f(x)\ge2')
assert S1(3*r**2-2*r-1<0)==Interval.open(-Rational(1,3),1);E(4,r'-\frac{1}{3}<x<1')
v=[(0,0),(3,0),(2,2),(0,4)];assert solve([2*x+y-6,x+y-4],[x,y])=={x:2,y:2};E(5,max(4*p+3*q for p,q in v),(2,2))
dv=lambda A,B,m,n_:(Rational(n_*A[0]+m*B[0],m+n_),Rational(n_*A[1]+m*B[1],m+n_));E(6,dv((1,2),(6,12),2,3));E(7,2);assert 2*-Rational(3,6)==-1
def cir(D,E_,c0): g,h=Rational(D,2),Rational(E_,2); return (-g,-h),sqrt(g*g+h*h-c0)
E(8,*cir(-6,4,-3));assert 3*3+4*4==25 and -Rational(3,4)*Rational(4,3)==-1;E(9,'3x+4y=25');E(10,sqrt(100-36))
P(1,2*1+4,2*(1+4)**2);assert simplify(3*(x+7)/3-7-x)==0;P(2,r'\frac{x+7}{3}');P(3,r'x\ge4');P(4,'x<-4','x>2');assert S1(r**2+2*r-8>0)==Union(Interval.open(-oo,-4),Interval.open(2,oo));assert S1(2*r**2-r-6<0)==Interval.open(-Rational(3,2),2);P(5,r'-\frac{3}{2}<x<2')
P(6,dv((-2,1),(8,6),3,2));P(7,Rational(-1,-3));P(8,Rational(abs(5+24+4),13));P(9,*cir(8,-2,8));P(10,sqrt(25-9));assert 1+9==10 and -Rational(1,3)*3==-1;P(11,'x+3y=10')
done()
