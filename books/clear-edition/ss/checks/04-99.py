from _c0104 import *
t=T('04-99'); P,M=t.P,t.M; x,y,a,b,k=symbols('x y a b k'); d2=lambda v:Rational(f'{N(v):.2f}')
M(1,(x**2-25)/(x**2+8*x+15));M(2,solve(4*x-10)[0]);M(3,x/4-x/6);M(4,(x**3-3*x+4).subs(x,-2));M(5,solve(1+k-7)[0]);M(6,*solve(x**2+3*x-18));M(7,*solve(x**2-11*x));M(8,9**2);M(9,(x**2-4*x+11).subs(x,2));M(10,discriminant(3*x**2-2*x+1,x));M(11,[v for v in solve(discriminant(x**2-k*x+25,x)) if v>0][0]);M(12,Rational(48,8))
f=4/(x-3)-3/(x+2);P(13,f,*[d2(v) for v in solve(f-1)]);f=x**3+a*x**2+b*x+6;s=solve([f.subs(x,2),f.subs(x,-1)],[a,b]);f=f.subs(s);P(14,s[a],s[b],f,f.subs(x,4))
f=2*x**2-16*x+23;P(15,f,-9);assert {radsimp(v) for v in solve(f)}=={4+3*sqrt(2)/2,4-3*sqrt(2)/2} and '2(x-4)^2-9' in t.pr[14][1] and r'4\pm\frac{3\sqrt2}{2}' in t.pr[14][1]
assert set(solve([y-2*x+1,x**2+y**2-13],[x,y]))=={(2,3),(-Rational(6,5),-Rational(17,5))};P(16,r'$(2,3)$ and $(-\frac65,-\frac{17}{5})$','8 m and 15 m');assert 2*(8+15)==46 and 8**2+15**2==17**2;t.done()
