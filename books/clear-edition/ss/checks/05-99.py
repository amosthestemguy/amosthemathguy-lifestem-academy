from _c567 import *
r=symbols('r',real=True);S1=lambda q:solve_univariate_inequality(q,r,relational=False)
O(1,4+6+2);O(2,r'\{(1,3),(1,4)\}');O(3,dist((-3,4),(5,-2)));O(4,Rational(-4,-2));O(5,line(-3,5));O(6,Rational(6+4+5,5));O(7,4-8+9);d=expand((x**2-x-3)-(x**2-3*x-5));O(8,line(d.coeff(x,1),d.coeff(x,0)));O(9,lin((-1,7),(3,-5)))
assert S1(r**2-3*r-10<0)==Interval.open(-2,5);O(10,'-2<x<5');O(11,max(2*u+3*v for u,v in[(0,0),(6,0),(4,3),(0,5)]));assert S1(2*r-3<5)&S1(2*r-3>-5)==Interval.open(-1,4);O(12,'-1<x<4')
A,B=(-2,1),(4,9);m=mid(A,B);assert 3*m[0]+4*m[1]==23 and -Rational(3,4)*lin(A,B)==-1;P(13,dist(A,B),m,lin(A,B),'3x+4y=23')
e=x**2-3*x-4;d=expand(e-(x**2-4*x-2));z=[round(float(v),1) for v in solve(x**2-4*x-2)];P(14,','.join(str(e.subs(x,i)) for i in range(-2,6)),*solve(e),line(d.coeff(x,1),d.coeff(x,0)),*map(str,z),diff(e).subs(x,3))
s=solve([3*x+2*y-24,x+y-10],[x,y]);v=[(0,0),(8,0),(s[x],s[y]),(0,10)];g=max((4000*p+3000*q,p,q) for p,q in v);P(15,*v,*g)
s=solve([2*a+b-1,5*a+b-13],[a,b]);I=S1(5-2*r<=7)&S1(5-2*r>-3);assert I==Interval.Ropen(-1,4) and S1((r-4)/(r+2)<=0)==Interval.Lopen(-2,4);P(16,f'p={s[a]}',f'q={s[b]}',-s[a]+s[b],r'-1\le x<4','-1,0,1,2,3',r'-2<x\le4')
done()
