from _c0104 import *
t=T('04-04'); P,E=t.P,t.E; x=symbols('x'); h=Rational(1,2); r=sqrt; H=lambda b:Rational(b,2)**2
def pm(f): s=solve(f);assert len(s)==2;return (s[0]+s[1])/2,abs(s[0]-s[1])/2
def show(z,f):  # the printed "p \pm q" gives exactly the two roots
    m=re.findall(r'x=((?:(?!x=)[^$&])*?\\pm(?:(?!=|\\\\)[^$&])*)',z)[-1].strip(); u=[L(m.replace(r'\pm',c)) for c in '+-'];assert {radsimp(v) for v in u}=={radsimp(expand(v)) for v in solve(f)},(m,solve(f))
d2=lambda v:Rational(f'{N(v):.2f}')
def sq(f): # a(x+p)^2+q
    a=f.coeff(x,2);p=f.coeff(x,1)/(2*a);return a,p,expand(f-a*(x+p)**2)
def form(z,f): # printed completed square: equal to f and really of that shape
    m=[m for m in re.finditer(r'(\d*)\(x[+-](?:\d+|\\frac\d\d|\\frac\{\d+\}\{\d+\})\)\^2[+-](?:\d+|\\frac\d\d)',z) if expand(L(m[0])-f)==0];assert m,(z,f)
E(1,H(10),(x+5)**2);E(2,H(7),(x-7*h)**2);E(3,H(12));E(4,*solve(x**2+8*x-9));E(5,(x-3)**2);show(t.ex[4][1],x**2-6*x-2);E(6,Rational(5,4));show(t.ex[5][1],x**2+3*x+1);E(7,5*h);show(t.ex[6][1],2*x**2-8*x+3);E(8,*[d2(v) for v in solve(3*x**2+6*x-2)])
form(t.ex[8][1],x**2-8*x+19);E(9,sq(x**2-8*x+19)[2]);form(t.ex[9][1],2*x**2+12*x+11);E(10,sq(2*x**2+12*x+11)[2]);E(11,16-(x-3)**2);assert expand(16-(x-3)**2-7-6*x+x**2)==0;form(t.ex[11][1],x**2+2*x+5);E(12,4)
t.W(100-(x-10)**2,100);assert expand(100-(x-10)**2-x*(20-x))==0
P(1,H(14));P(2,H(5));P(3,H(20));P(4,*solve(x**2+4*x-12));P(5,*solve(x**2-10*x+16));t.hand([],[6,7,8,9,11,12,14])
for n,f in((6,x**2+2*x-4),(7,x**2-8*x+9),(8,x**2-x-3),(9,2*x**2+4*x-5)): show(t.pr[n-1][1],f)
P(10,*[d2(v) for v in solve(2*x**2-12*x+7)])
for n,f in((11,x**2+6*x+2),(12,x**2-3*x+4),(14,3*x**2-12*x+5)): form(t.pr[n-1][1],f)
P(13,sq(x**2-2*x+9)[2]);P(15,sq(5+4*x-x**2)[2]);a,p,q=sq(2*x**2-4*x+7);P(16,q,-p);P(17,x**2-6*x+10,1);t.done()
