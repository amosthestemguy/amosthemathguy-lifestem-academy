from _c0104 import *
t=T('04-90'); P,E=t.P,t.E; x,a,k,u=symbols('x a k u'); R=Rational
def sp(A,B,C): return R(-B,A),R(C,A)
s,p=sp(2,-7,4);v=t.ex[0][1];assert (s,p,s**2-2*p)==(R(7,2),2,R(33,4));E(1,s**2-2*p);r=solve(2*x**2-7*x+4);assert simplify(r[0]**2+r[1]**2-R(33,4))==0
E(2,s/p,1/p);g=4*x**2-7*x+2;assert '4x^2-7x+2=0' in t.ex[1][1] and all(simplify(g.subs(x,1/z))==0 for z in r)
assert set(solve(discriminant(x**2+k*x+9,x)))=={6,-6};E(3,r'k\ge 6\text{ or }k\le -6')
f=2*x**3+a*x**2-11*x+6;s=solve(f.subs(x,-2))[0];E(4,s,f.subs(a,s))
E(5,x**4-5*x**2+4,factor(u**2-5*u+4))
A=lambda f:apart(f);same_=lambda f,z:(simplify(L(z)-f)==0 and set(Add.make_args(A(f)))==set(Add.make_args(L(z)))) 
last=lambda n:t.ex[n-1][1].split(r'\\')[-1].split('&')[0]
for n,f in((6,(7*x-1)/((x-1)*(x+2))),(7,(3*x-1)/(x-2)**2),(8,(x**2+3*x)/(x**2-1))): assert same_(f,last(n)),(n,A(f));t.seenx.add(n)
s,p=sp(1,-5,3);P(1,s**2-2*p);s,p=sp(1,-4,-6);P(2,s/p);s,p=sp(1,-3,1);P(3,x**2-2*s*x+4*p);assert '=0' in t.pr[2][1];assert solve(discriminant(x**2+8*x+k,x))==[16];P(4,r'k\le 16');P(5,solve(8+2*a-14)[0]);P(6,*solve(x**3-4*x**2+x+6))
for n,f in((7,8/((x-3)*(x+1))),(8,10/(x*(x-5))),(9,(2*x+5)/(x+1)**2)): assert same_(f,t.pr[n-1][1].strip('$')),(n,A(f));t.seen.add(n)
t.done()
