from _c567 import *
def tp(e,v=x): u=solve(diff(e,v))[0]; return (u,e.subs(v,u))
q=x**2-2*x-3;tb=lambda e,r:[e.subs(x,i) for i in r]
E(1,'y&'+'&'.join(map(str,tb(q,range(-2,5)))));E(2,*[(i,q.subs(x,i)) for i in range(-2,5)]);E(3,*[v for v in tb(3+2*x-x**2,range(-2,5))]);assert tb(3+2*x-x**2,range(-2,5))==[-5,0,3,4,3,0,-5]
E(4,*[f'x={v}' for v in solve(q)],tp(q),'y=-4');r=[float(v) for v in solve(q-2)];assert abs(r[0]+1.4)<.05 and abs(r[1]-3.4)<.05;E(5,'-1.4','3.4')
assert solve_univariate_inequality(q<0,x,relational=False)==Interval.open(-1,3);E(6,'-1<x<3');E(7,'x>1');assert solve_univariate_inequality(diff(q,x)>0,x,relational=False)==Interval.open(1,oo)
E(8,tp(x**2-6*x+5));assert tp(6+x-x**2)==(Rational(1,2),Rational(25,4));E(9,Rational(25,4),6.25);E(10,(0,-8),*[(v,0) for v in solve(x**2+2*x-8)])
def fr(r1,r2,c0): A=Rational(c0,r1*r2); return expand(A*(x-r1)*(x-r2))
assert fr(-2,3,-12)==2*x**2-2*x-12;E(11,'y=2x^2-2x-12');h=30*t-5*t**2;E(12,tp(h,t)[1],'t=6',tp(h,t)[0]);assert solve(h)==[0,6];g=4*x-x**2;W(tp(g)[1],f'x={max(solve(g))}')
P(1,5);P(2,','.join(map(str,tb(x**2-4*x+1,range(5)))));P(3,r'\cap');P(4,(0,-10));P(5,*[(v,0) for v in solve(x**2-x-6)]);P(6,f'x={tp(x**2-8*x+3)[0]}');P(7,tp(x**2-6*x+2)[1]);P(8,tp(4-x**2)[1]);P(9,tp(2*x**2-8*x+5));P(10,tp(-x**2+4*x+5),'maximum');P(11,'x=-2')
s=solve(x**2-2*x-8);P(12,f'{s[0]}<x<{s[1]}');P(13,*[rd(v,1) for v in solve(x**2-4*x+1)]);assert fr(1,4,8)==2*x**2-10*x+8;P(14,'y=2x^2-10x+8');e=2+x-x**2;P(15,*solve(e),tp(e)[1]);P(16,tp(3*x**2-12*x+7)[1]);h=40*t-5*t**2;P(17,tp(h,t)[1],max(solve(h)))
e=expand((x-3)**2-1);P(18,f'b={e.coeff(x,1)}',f'c={e.coeff(x,0)}')
done()
