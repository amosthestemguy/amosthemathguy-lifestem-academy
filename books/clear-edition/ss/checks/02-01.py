from _c0104 import *
t=T('02-01'); P,E=t.P,t.E; x,y,n=symbols('x y n',real=True); R=Rational
def S(f):  # solve by scanning quarters and thirds, then prove no other by sign/degree: f is a polynomial in a^x of degree<=2
    c=sorted({R(k,d) for d in(1,2,3,4) for k in range(-24*d//4,24*d//4+1)}); return [v for v in c if simplify(f.subs(x,v))==0]
E(1,R(27)**R(2,3));E(2,8**R(2,3)*4**R(-1,2));E(3,R(16,81)**R(-3,4));E(4,simplify(powsimp(expand_power_base(9**(n+1)*3**n/27**n)).subs(n,5)))
E(5,*S(2**(x-1)-32));E(6,*S(9**x-27));E(7,*S(5**x-R(1,125)));E(8,*S(8**(x+2)-4**(2*x)));E(9,*S(25**(x-1)*5**x-125));E(10,*S(2**(x+3)-2**x-56));E(11,*S(3**(x+2)+3**x-90))
for k,a,b,c in((12,2,-9,8),(13,3,-6,-27),(14,2,-10,16)):
    r=[log(v,a) for v in solve(y**2+b*y+c) if v>0]; assert set(map(simplify,r))==set(S(a**(2*x)+b*a**x+c)); E(k,*r)
s=solve([x+y-6,x-y-2]);assert 2**(s[x]+s[y])==64 and 3**(s[x]-s[y])==9;E(15,s[x],s[y]); t.W(*[k for k in range(20) if 500*2**k==16000])
P(1,16**R(3,4));P(2,25**R(1,2)*27**R(-1,3));P(3,R(8,27)**R(-2,3));P(4,27**R(2,3)*16**R(3,4)/9**R(1,2));P(5,2**(5+2)*4**5/8**5)
for k,f in((6,3**(x+1)-81),(7,4**x-32),(8,R(1,2)**x-16),(9,9**(x+1)-27**x),(10,25**x-R(1,5)),(11,4**x*8**(x-1)-128),(12,3**(x+1)+3**x-36),(13,5**(x+1)-5**x-100),(14,2**(x+2)+2**(x+1)+2**x-28),(15,9**x-10*3**x+9),(16,25**x-24*5**x-25),(17,4**x-5*2**x+4)):
    r=S(f);assert r;P(k,*r);assert t.pr[k-1][1].count('=')==len(r)
s=solve([3*x+y-5,x-y+1]);P(18,s[x],s[y]);s=solve([x+y-3,2*x-y-3]);P(19,s[x],s[y]);P(20,*[k for k in range(20) if 750*3**k==60750]);t.done()
