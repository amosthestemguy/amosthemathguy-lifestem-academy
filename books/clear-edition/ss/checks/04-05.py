from _c0104 import *
t=T('04-05'); P,E=t.P,t.E; x,k,s=symbols('x k t'); d2=lambda v:Rational(f'{N(v):.2f}'); h=Rational(1,2); D=lambda f:discriminant(f,x)
def show(z,f):
    m=re.findall(r'x=((?:(?!x=)[^$&])*?\\pm(?:(?!=|\\\\)[^$&])*)',z)[-1].strip(); m=m.split('=')[-1]; u=[L(m.replace(r'\pm',c)) for c in '+-'];assert {radsimp(v) for v in u}=={radsimp(expand(v)) for v in solve(f)},(m,solve(f))
f=2*x**2+5*x-3;E(1,D(f),*solve(f));f=x**2-6*x+4;E(2,D(f));show(t.ex[1][1],f);f=3*x**2-4*x-2;E(3,D(f),*[d2(v) for v in solve(f)]);f=x**2-5*x+2;E(4,D(f),*[d2(v) for v in solve(f)])
E(5,D(2*x**2-3*x+4));f=9*x**2-12*x+4;E(6,D(f),*solve(f));E(7,*solve(D(x**2+k*x+16)));E(8,*[v for v in solve(D(k*x**2-6*x+3)) if v]);assert solve(D(x**2-4*x+k))==[4];E(9,r'k\le 4')
f=6*x**2-13*x+6;E(10,D(f),*solve(f));assert set(solve(x+1/x-Rational(13,6)))==set(solve(f));f=x**2+3*x-20;v=max(solve(f));E(11,D(f),d2(v));assert '3.22 cm and 6.22 cm' in t.ex[10][1] and d2(v+3)==Rational('6.22')
v=[v for v in solve(240/x-240/(x+20)-1) if v>0][0];E(12,v,4,3);assert 240/v==4 and 240/(v+20)==3
f=5*s**2-8*s+1;t.W(*[d2(v) for v in solve(f)]);assert expand(3-2-8*s+5*s**2-f)==0
P(1,*solve(3*x**2+7*x+2));P(2,*solve(4*x**2-4*x-15));t.hand([],[3,4]);show(t.pr[2][1],x**2+4*x+1);show(t.pr[3][1],2*x**2-6*x+1);P(5,*[d2(v) for v in solve(x**2+3*x-5)]);P(6,*[d2(v) for v in solve(5*x**2-8*x+2)])
w=lambda d:'no real roots' if d<0 else 'equal roots' if d==0 else 'two different real roots'
for n,f in((7,x**2-5*x+7),(8,4*x**2+20*x+25),(9,3*x**2-x-1)): P(n,D(f),w(D(f)))
P(10,*solve(D(x**2+k*x+49)));P(11,*solve(D(2*x**2-8*x+k)));assert solve(D(x**2+6*x+k))==[9];P(12,'k>9');P(13,*solve(x+1/x-Rational(10,3)));P(14,d2(max(solve(x**2+4*x-30))));v=max(solve(x*(x+5)-104));P(15,v,v+5);P(16,[v for v in solve(60/x-60/(x+5)-1) if v>0][0]);t.done()
