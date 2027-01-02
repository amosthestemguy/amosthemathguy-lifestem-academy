from _c0104 import *
t=T('04-02'); P,E=t.P,t.E; x,k,a,b=symbols('x k a b'); h=Rational(1,2); R=lambda f,g:rem(f,g,x); Fa=lambda f,n=None:factor(f)
E(1,R(x**3+2*x**2-5*x+1,x-2));E(2,R(x**3-4*x+6,x+1));E(3,R(4*x**3-2*x**2+6*x-5,2*x-1))
def K(f,g,r=0): return solve(R(f,g)-r,k)[0]
E(4,K(x**3+k*x**2-4*x+3,x-1,5));E(5,K(x**3-k*x-6,x-3));f=x**3+a*x**2+b*x-6;s=solve([f.subs(x,1),f.subs(x,-2)],[a,b]);E(6,s[a],s[b])
f=x**3-2*x**2-5*x+6;assert f.subs(x,3)==0;E(7,0);E(8,quo(f,x-3,x));E(9,Fa(f),*[]);assert set(solve(f))=={3,1,-2};assert r'x=3,\;1\text{ or }-2' in t.ex[8][1]
E(10,Fa(x**3-3*x**2-6*x+8));f=2*x**3+3*x**2-11*x-6;assert set(solve(f))=={2,-h,-3};E(11,2,-3);assert expand((x-2)*(2*x+1)*(x+3)-f)==0==expand((x-2)*(2*x**2+7*x+3)-f) and f.subs(x,1)*f.subs(x,-1)!=0
f=2*x**3-x**2+4;E(12,(x-1)*quo(f,x-1,x)+R(f,x-1),f);r=R(x**3+1,expand((x-1)*(x+2)));E(13,r.coeff(x,1),r.coeff(x,0),r)
f=x**3+6*x**2+11*x+6;t.W(quo(f,x+1,x),x+3,x+2,f.subs(x,10))
P(1,(x**3-2*x+5).subs(x,-2));P(2,R(x**3-3*x**2+4*x-7,x-3));P(3,R(2*x**3+x**2-5,x+2));P(4,R(6*x**2-x+4,3*x-2));assert R(x**3+2*x**2-5*x-6,x+3)==0;P(5,'Yes');P(6,'No',R(x**3+x-8,x-2))
P(7,K(x**3+k*x-10,x-2));P(8,K(x**3-x**2+k*x+4,x-2,10));P(9,quo(x**3+4*x**2+x-6,x-1,x));assert R(x**3+4*x**2+x-6,x-1)==0
P(10,x**3+2*x**2-5*x-6);P(11,x**3-x**2-4*x+4);P(12,*solve(x**3-6*x**2+5*x+12));f=x**3+a*x**2+b*x-4;s=solve([f.subs(x,1),f.subs(x,2)],[a,b]);P(13,s[a],s[b]);P(14,f.subs(s));P(15,*solve(2*x**3-3*x**2-3*x+2));f=x**2+k*x+6;P(16,solve(f.subs(x,1)-f.subs(x,4))[0]);P(17,R(x**3-2,expand((x-1)*(x-2))))
for n in(10,11,14): assert factor_list(L(t.pr[n-1][1].replace('$','')))[1] and '(' in t.pr[n-1][1]
t.done()
