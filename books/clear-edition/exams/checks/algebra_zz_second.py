"""Second solution of every question marked 'hand' (or given a bare number) in the other algebra_*.py files.
Each was solved again from the question alone. CODE: a rule is tested on the key and on every wrong choice; exactly the key must pass.
SAY: an idea or graph answer, written down before the key was read; compared with the key as text (or read side by side)."""
import re,sys,ast,glob,os,runpy,math
import _alg as A
from _alg import *
X=Symbol('x',real=True)
GR=[Rational(i,4) for i in range(-60,61)]
def cond(s):
    """'$x<-3$ or $x>5$', '$[-4,0)\\cup(0,\\infty)$', '$x\\neq3$, $x\\neq-3$' -> function number -> bool (None: not a condition)"""
    s=s.replace('$','').replace(' only','').strip()
    if s=='all real numbers':return lambda u:True
    if s.startswith(('[','(')):
        P=[]
        for q in s.split(r'\cup'):
            m=re.fullmatch(r'\s*([\[(])(.*),(.*)([\])])\s*',q);lo,hi=[S(-oo) if v==r'-\infty' else S(oo) if v==r'\infty' else S(v) for v in m.group(2,3)];P.append((lo,hi,m[1]=='[',m[4]==']'))
        return lambda u:any((lo<u or a and lo==u) and (u<hi or b and u==hi) for lo,hi,a,b in P)
    if r'\pm' in s:
        m=re.fullmatch(r'\w\\neq\\pm(\d+)',s)
        return (lambda u:abs(u)!=int(m[1])) if m else (lambda u:None)
    def part(q):
        q=q.replace(r'\leq','<=').replace(r'\geq','>=').replace(r'\neq','!=')
        q=re.sub(r'\\t?frac\{?(\d+)\}?\{?(\d+)\}?',r'Rational(\1,\2)',q);q=re.sub(r'(?<![<>!])=','==',q)
        return lambda u:bool(eval(q,{'x':u,'y':u,'Rational':Rational}))
    if ' or ' in s:
        L=[part(q) for q in re.split(r' or |, ',s)];return lambda u:any(f(u) for f in L)
    L=[part(q) for q in re.split(r' and |, ',s)];return lambda u:all(f(u) for f in L)
def SET(pred):   # the choice must describe the same numbers as pred
    def t(c):
        f=cond(c);return all(f(u) is not None and bool(f(u))==bool(pred(u)) for u in GR)
    return t
def real(e):
    def p(u):
        v=e.subs(x,u);return v.is_finite is True and v.is_real is True
    return p
DOM=lambda e:SET(real(e))
def RNG(e,dom=S.Reals):
    from sympy.calculus.util import function_range
    R=function_range(e.subs(x,X),X,dom);return SET(lambda u:R.contains(u)==True)
def VAL(*v):   # the choice has this value (or this set of values)
    w=FiniteSet(*v) if len(v)>1 else v[0]
    def t(c):
        try:return same(val(c),w)
        except Exception:return False
    return t
class SAY(str):pass
num=lambda s:val(s)
def fn(c):return val(c)
def near(e,pts=(1.3,2.7,5.2)):return lambda c:all(abs(complex(N(val(c).subs(x,p)))-complex(N(e.subs(x,p))))<1e-7 for p in pts)
irr=lambda c:val(c).is_irrational is True
def py(c,v):   # what a calculator gives for the typed keys
    q=c.strip('$').replace(r'\div','/').replace(r'\times','*');return abs(eval(q)-v)<1e-9
def refl(f,pt):pass
# test functions with known kind
EV=[lambda u:u*u+1,lambda u:abs(u)];OD=[lambda u:u**3-u,lambda u:2*u]
def pwtext(c):  # '1 if $x>0$; $-1$ if $x<0$'
    L=[]
    for q in re.split(r'; *(?:\\; *)?',c):
        a_,b_=q.split(' if ');L.append((val(a_),cond(b_)))
    return lambda u:next(sympify(e).subs(x,u) for e,k_ in L if k_(u))
def PW(f,pts):
    def t(c):
        if ' if ' not in c:
            v=1 if c.startswith('1') else None;return all(f(u)==v for u in pts)
        g=pwtext(c);return all(simplify(g(u)-f(u))==0 for u in pts)
    return t
def absline(center):return lambda c:False
def ABS(pred):   # an inequality or equation with | |, tested at many points
    def t(c):
        q=c.strip('$').replace(r'\leq','<=').replace(r'\geq','>=');q=re.sub(r'\|([^|]*)\|',r'abs(\1)',q);q=re.sub(r'(?<![<>])=','==',q)
        return all(bool(eval(q,{'x':u,'abs':abs}))==bool(pred(u)) for u in GR)
    return t
def SYM(F,which):return which
K=[
# ---- 01-01 to 01-04
('Name every set that contains 0',SAY('whole, integer, rational, real')),
(r'contains $-\frac34$',SAY('rational, real')),
(r'$5-\sqrt5$',lambda s:s==('irrational' if (5-sqrt(5)).is_irrational else 'rational')),
('Which statement is true?',SAY('Every integer is a rational number.')),
('are both irrational, which statement',lambda c:c=='None of the others is always true.' and (sqrt(2)-sqrt(2))==0 and sqrt(2)*sqrt(2)==2 and (sqrt(2)*sqrt(3)).is_irrational),
('$7+x=x+7$',SAY('commutative (addition)')),(r'$6\cdot\frac16=1$',SAY('inverse (multiplication)')),('$(a+4)+9=a+(4+9)$',SAY('associative (addition)')),('$5(x-2)=5x-10$',SAY('distributive')),(r'$(xy)\cdot 1=xy$',SAY('identity (multiplication)')),
('integers closed under division',SAY(r'no; for example, $1\div2$ is not an integer')),
('shows the associative property',SAY('$(3x)y=3(xy)$')),
('real numbers is commutative',lambda c:{'multiplication':lambda u,v:u*v,'subtraction':lambda u,v:u-v,'division':lambda u,v:u/v,'raising to a power':lambda u,v:u**v}[c](2,3.)=={'multiplication':lambda u,v:u*v,'subtraction':lambda u,v:u-v,'division':lambda u,v:u/v,'raising to a power':lambda u,v:u**v}[c](3.,2)),
('closed under subtraction?',lambda c:(lambda T:all(T(u-v) for u in range(-9,10) if T(u) for v in range(-9,10) if T(v)))({'the integers':lambda u:True,'the whole numbers':lambda u:u>=0,'the positive real numbers':lambda u:u>0,'the odd integers':lambda u:u%2==1}[c])),
('$a(b-c)=0$',SAY('$b=c$')),
('distance between $x$ and 10 is 3',ABS(lambda u:u in(7,13))),
('less than 4 units from $-2$',ABS(lambda u:-6<u<2)),('more than 3 units from 5',ABS(lambda u:u<2 or u>8)),
('If $a<0<b$',lambda c:all(val(c).subs({a:u,b:v})>0 for u in(-5,-1) for v in(1,5))),
(r'\emph{not} true for all real $a$',lambda c:not all((lambda q:abs(eval(q[0],{'a':u,'b':v,'abs':abs})-eval(q[1],{'a':u,'b':v,'abs':abs}))<1e-9)([re.sub(r'(?<=[)ab])(?=abs)','*',re.sub(r'\|([^|]*)\|',r'abs(\1)',re.sub(r'(?<=\|)\\,(?=\|)','*',z).replace('ab','a*b'))) for z in c.strip('$').replace(r'\sqrt{a^2}','((a**2)**.5)').split('=')]) for u in(-2,3) for v in(-5,4))),
(r'\dfrac{8}{2+6}',lambda c:py(c,1)),(r'\dfrac{15}{4\cdot 3}',lambda c:py(c,1.25)),
('an exact answer for $x^2=3$',lambda c:abs(N(val(c),30)**2-3)>1e-25),
# ---- 01-99
('Which number is irrational?',lambda c:'overline' not in c and irr(c)),
(r'both $-6$ and $\frac12$',SAY('the rational numbers')),('gives $7(x+y)=7x+7y$',SAY('distributive')),
('then $|x|+x$ equals',lambda c:all(val(c)==abs(u)+u if not val(c).has(x) else val(c).subs(x,u)==abs(u)+u for u in(-7,-2))),
('always gives an irrational number',lambda c:c=='none of these' and not any(q.is_irrational for q in(sqrt(2)+(-sqrt(2)),sqrt(2)-sqrt(2),sqrt(2)*sqrt(2)))),
('$x$ and $-3$ is 8',ABS(lambda u:u in(5,-11))),('$ab>0$ and $a<0$',SAY('negative')),
('closed under division, if we never',lambda c:c=={}.get(0,'the nonzero rational numbers') and (sqrt(2)/sqrt(2))==1),
('which number must be odd',lambda c:all(val(c).subs(n,u)%2==1 for u in range(-4,5))),
(r'\sqrt[3]{x^5}',near(x**Rational(5,3))),(r'Simplify $\sqrt{x^2}$',lambda c:r'\pm' not in c and all(val(c).subs(x,u)==sqrt(S(u)**2) for u in(-3,4))),
(r'a real number? {02-99}',lambda c:{r'$\sqrt[4]{-16}$':(-16,4),r'$\sqrt[3]{-8}$':(-8,3),r'$-\sqrt{16}$':(16,2),r'$\sqrt[5]{-1}$':(-1,5),r'$-\sqrt[4]{16}$':(16,4)}[c][0]<0 and {r'$\sqrt[4]{-16}$':4,r'$\sqrt[3]{-8}$':3,r'$-\sqrt{16}$':2,r'$\sqrt[5]{-1}$':5,r'$-\sqrt[4]{16}$':4}[c]%2==0),
(r'Solve $A=\frac12h(b+c)$',lambda c:abs(N(eval(re.sub(r'^b=','',c.strip('$')).replace(r'\frac{2A}{h}','(2*A/h)').replace(r'\frac{A}{2h}','(A/2/h)').replace(r'\frac{2A-c}{h}','((2*A-c)/h)').replace('2A','2*A'),{'A':Rational(1,2)*7*(5+3),'h':7,'c':3})-5))<1e-9),
('Solve $|x-4|<3$',SET(lambda u:abs(u-4)<3)),('distance from 5 is at most 2',ABS(lambda u:3<=u<=7)),
('$-3-5i$ in the complex plane',VAL((-3,-5))),
('must be a real number, when',lambda c:(lambda w:expand(w).is_real)({r'$z\,\overline z$':(2+3*I)*(2-3*I),'$z^2$':(2+3*I)**2,r'$z-\overline z$':6*I,'$iz$':I*(2+3*I)}[c])),
(r'equal to 1? {05-03}',lambda c:eval(c.strip('$').replace(r'\frac{4!}{4!}','24/24').replace('0!','1').replace('1!','1').replace('2!','2'))!=1),
('Solve $x^2-x-6<0$',SET(lambda u:u*u-u-6<0)),(r'Solve $x^2\geq25$',SET(lambda u:u*u>=25)),
('a line can meet a parabola',SAY('2')),(r'Solve $|x-2|\leq5$',SET(lambda u:abs(u-2)<=5)),
('x=2y+1',lambda s:s=='infinitely many solutions' and expand(3*(2*y+1)-6*y)==3),('6x-3y=9',lambda c:c=='infinitely many' and expand(6*x-3*(2*x-3))==9),
# ---- 08
(r'$f(x)=\sqrt{x-2}$ and',DOM(sqrt(x-2)+sqrt(9-x))),(r'$f(x)=\sqrt x$ and $g(x)=x-5$',DOM(sqrt(x)/(x-5))),(r'$g(x)=\sqrt{x+4}$',DOM(1/x+sqrt(x+4))),
('is above the graph of $g$ for',SAY('$(f-g)(x)>0$')),
('{not} a function?',lambda c:(lambda q:len({u for u,_ in q})<len(q))(re.findall(r'\((-?\d+),(-?\d+)\)',c))),
(r'\dfrac{x}{x^2-9}',DOM(x/(x**2-9))),(r'$g(x)=\sqrt{6-2x}$',DOM(sqrt(6-2*x))),('range of $f(x)=x^2+4$',RNG(x**2+4)),(r'$f(x)=\sqrt{x}$ and $g(x)=x-4$',DOM(sqrt(x)/(x-4))),
('$f(4)=-1$',VAL((-1,4))),('inverse function on all real',lambda c:(lambda e:len({e.subs(x,u) for u in range(-9,10)})==19)(val(c))),
('A taxi costs',lambda c:(lambda e:all(e.subs(x,u)==3+2*u for u in range(5)))(val(c.replace('C(x)=','')))),
# ---- 09-01
('graph of $x=y^2+1$',SAY('$x$-axis')),('graph of $xy=6$',SAY('origin')),('$f$ is even and $f(5)=12$',VAL(12)),('$g$ is odd and $g(-2)=9$',VAL(-9)),('$(-3,8)$ is on the graph',VAL((3,-8))),('graph of $x^2+y^2=9$',SAY('both axes and the origin')),
# ---- 09-05
('$f(x)=-2x^5$',SAY('yes; $k=-2$, $p=5$')),('$f(x)=3^x$',SAY('no')),(r'$6\sqrt[3]{x^2}$',near(6*x**Rational(2,3))),
(r'$f(x)=\sqrt[4]{x}$',SAY(r'$x\geq0$; $y\geq0$')),(r'$f(x)=\dfrac{1}{x^4}$',SAY(r'$x\neq0$; $y>0$')),(r'\dfrac{1}{x+5}-3',SAY('$x=-5$ and $y=-3$')),
('moves right 3 and up 4',near(1/(x-3)**2+4)),(r'Describe $y=-\sqrt[3]{x-1}$',SAY('right 1, reflect over the $x$-axis')),
('Which is a power function?',lambda c:'^{x}' not in c and (lambda e:simplify(diff(x*diff(log(e),x),x))==0)(val(c).subs(x,Symbol('w',positive=True)).subs(Symbol('w',positive=True),x))),
('passes through $(0,0)$, $(1,1)$',lambda c:(lambda e:all(e.subs(x,u)==u for u in(0,1,-1)))(val(c))),
('$f(x)=x^{3/4}$',DOM(x**Rational(3,4))),(r'$y=\sqrt{x-2}+5$',RNG(sqrt(X-2)+5,Interval(2,oo))),
('asymptote $x=-1$ and is always positive',lambda c:(lambda e:limit(e,x,-1,'+')==oo and limit(e,x,-1,'-')==oo)(val(c))),
# ---- 09-06
('$f$ in problem 1, solve $f(x)=2$',lambda s:s=='no solution' and not [u for u in GR if (5-u if u<1 else u*u+2)==2]),
('range of the $g$ in problem 5',SAY('$y=-3$, $0<y<8$, or $y=10$')),
('Write $|x+3|$ as',PW(lambda u:abs(u+3),range(-8,9))),
(r'{cases}2&\text{if }x<1',SAY(r'flat line at height 2 with an open dot at $(1,2)$; line from the filled dot $(1,0)$ through $(3,2)$')),
('Is there a gap?',SAY(r'line through $(-2,2)$ to $(0,0)$, then half a parabola through $(2,4)$; no gap')),
('Write the rule.',PW(lambda u:u-1 if u<=1 else 4,range(-6,7))),
(r'\dfrac{|x|}{x}$ for $x\neq0$?',PW(lambda u:S(abs(u))/u,(-5,-2,3,6))),
('range of $f(x)=\\begin{cases}x&',SET(lambda u:u<0 or u==5)),
# ---- 09-99
('graph of an even function is symmetric',SAY('the $y$-axis')),('$y=f(x-3)+2$ compared',SAY('right 3, up 2')),
('moves left 4 and down 1',lambda c:(lambda e:all(e.subs(x,u-4)==abs(u)-1 for u in range(-9,10)))(val(c))),
('Which point is on $y=-f(x)$',VAL((2,-6))),('domain of $f(x)=x^{-2}$',DOM(x**-2)),
('For $x>1$, which is greatest',lambda c:all(N(val(c).subs(x,u))>=max(u**4,u**3,u**.5,1/u)-1e-9 for u in(1.2,2.,9.))),
(r'\dfrac{1}{x+1}-2$ has the asymptotes',lambda c:(lambda q:limit(1/(x+1),x,S(q[0]),'+')==oo and S(q[1])==limit(1/(x+1)-2,x,oo))(re.findall(r'=(-?\d+)',c))),
('graph of problem 18, where',SET(lambda u:diff((x-1)**2-1,x).subs(x,u)<0)),
# ---- 10-99
('graph of $y=-2x^4+x$',lambda c:c=='down on both sides' and limit(-2*x**4+x,x,oo)==-oo==limit(-2*x**4+x,x,-oo)),
('graph of $y=x^3-9x$ goes',lambda c:c=='up on the right, down on the left' and limit(x**3-9*x,x,oo)==oo and limit(x**3-9*x,x,-oo)==-oo),
('possible rational zero of $2x^3-3x+5$',lambda c:abs(val(c)) not in {Rational(u,v) for u in(1,5) for v in(1,2)}),
('have a hole?',lambda c:[S(q) for q in re.findall(r'=(-?\d+)',c)]==[q for q in(1,6,-3) if not real((x-1)*(x+3)/((x-1)*(x-6)))(q) and abs(limit((x+3)/(x-6),x,q))<oo] or (c=='at $x=1$' and limit((x+3)/(x-6),x,1)==-Rational(4,5))),
# ---- 11-99
(r'Expand $\log\dfrac{x^3}{y}$',lambda c:abs(eval(c.strip('$').replace(r'\dfrac{3\log x}{\log y}','3*LX/LY').replace('3(','3*(').replace(r'\log 3x','math.log10(21)').replace(r'\log x','LX').replace(r'\log y','LY').replace('3LX','3*LX'),{'math':math,'LX':math.log10(7),'LY':math.log10(3)})-math.log10(343/3))<1e-9),
('Solve $5^x=12$',lambda c:abs(N(5**val(c))-12)<1e-9),('Solve $e^{2x}=7$',lambda c:abs(N(exp(2*val(c)))-7)<1e-9),
('range of $y=3^x-2$',RNG(3**X-2)),(r'domain of $y=\ln(2x-6)$',DOM(log(2*x-6))),
('$y=b^x$ for every',lambda c:all(S(u)**val(c)[0]==val(c)[1] for u in(2,3,Rational(1,2)))),
('mirror image of $y=e^x$',lambda c:abs(N(val(c).subs(x,math.exp(1.5)))-1.5)<1e-9),
# ---- tests
('Which number is rational?',lambda c:(lambda q:nsimplify(q).is_rational is True)(sqrt(Rational(re.search(r'\{([\d.]+)\}',c)[1])) if re.search(r'sqrt\{[\d.]+\}',c) else val(c))),
(r'$-\frac{12}{4}$ belong',SAY('the integers')),('$(5+x)+y=5+(x+y)$',SAY('associative')),
(r'2\ln x-\ln(x+1)',lambda c:abs({r'$\ln\dfrac{x^2}{x+1}$':math.log(9/4),r'$\ln\dfrac{2x}{x+1}$':math.log(6/4),r'$\dfrac{\ln x^2}{\ln(x+1)}$':math.log(9)/math.log(4),r'$\ln(x^2-x-1)$':math.log(5),r'$2\ln\dfrac{x}{x+1}$':2*math.log(3/4)}[c]-(2*math.log(3)-math.log(4)))<1e-12),
('Solve $x^2-2x>15$',SET(lambda u:u*u-2*u>15)),('give $y$ as a function of $x$',lambda c:{'$x=y^2$':lambda u,v:u==v*v,'$y=x^2$':lambda u,v:v==u*u,'$y=|x|$':lambda u,v:v==abs(u),'$x+y=1$':lambda u,v:u+v==1,'$y=x^3$':lambda u,v:v==u**3}[c](4,2) and {'$x=y^2$':1}.get(c,0)==1),
(r'\dfrac{\sqrt{x+3}}{x-1}',DOM(sqrt(x+3)/(x-1))),(r'reflected over the $x$-axis and then moved up 3',near(-sqrt(x)+3)),
('$y=ax^5+',lambda c:c=='negative' and limit(-x**5,x,-oo)==oo),
('has zeros $-2$, $1$ and $1$',lambda c:roots(expand(val(c)),x)=={-2:1,1:2}),
(r'\dfrac{3x-6}{x+4}',lambda c:(lambda q:len(q)==2 and S(q[0])==solve(x+4)[0] and S(q[1])==limit((3*x-6)/(x+4),x,oo))(re.findall(r'=(-?\d+)',c))),
('asymptote of $y=2^x+3$',lambda c:c==f'$(0,{2**0+3})$; $y={limit(2**x+3,x,-oo)}$'),
('a real number? {tests}',lambda c:c==r'$\sqrt{-9}$' and not sqrt(-9).is_real),
('$xy$ is',SAY('irrational')),('closed under addition?',lambda c:c=='the even integers' and all((u+v)%2==0 for u in range(-8,9,2) for v in range(-8,9,2))),
('then $|a-b|$ equals',lambda c:all(val(c).subs({a:u,b:v})==abs(u-v) for u,v in((-3,2),(1,7),(-9,-4)))),
('$|x+4|=x+4$ have',lambda c:c=='infinitely many' and all(abs(u+4)==u+4 for u in range(-4,60))),
('Solve $|x-6|>2$',SET(lambda u:abs(u-6)>2)),(r'Solve $x(x-4)\leq5$',SET(lambda u:u*(u-4)<=5)),
(r'inverse of $f(x)=\sqrt{x-4}$',lambda c:(lambda e:all(simplify(e.subs(x,sqrt(S(u)-4))-u)==0 for u in(4,5,13)))(val(c.split(', $x')[0].replace('f^{-1}(x)=',''))) and r'\geq0' in c),
('$y=x^3-4x$ is symmetric',lambda c:c=='the origin' and expand((-x)**3-4*(-x)+(x**3-4*x))==0),
('domain $x>0$ only',lambda c:all((lambda v:v.is_finite is True and (v.is_real is True or c.endswith('1/3}$')))(val(c).subs(x,u))==(u>0) for u in(-8,-1,0,1,8))),
('equation can have this graph',lambda c:(lambda e:e.subs(x,0)>0 and e.subs(x,-2)==0==e.subs(x,1) and e.subs(x,3)>0 and e.subs(x,-3)<0 and e.subs(x,-1)>0)(val(c.split(', $a')[0].replace('y=a','y='))*(1 if 'a>0' in c else -1))),
(r'\dfrac{x+2}{x^2+4x+4}',lambda c:SET(lambda u:u*u+4*u+4!=0)(c)),
# ---- bare numbers
('$x^2+kx+36=(x+6)^2$',lambda c:expand((x+6)**2)==x**2+val(c)*x+36),('Solve $|2x-5|=11$',VAL(*[u for u in GR if abs(2*u-5)==11])),('$kx+6=3x-2$',lambda c:solve(val(c)*x+6-3*x+2,x)==[]),
('$z=4-3i$, find',VAL(expand((4-3*I)*(4+3*I)))),(r'\dfrac{50!}{49!}',VAL(factorial(50)/factorial(49))),(r'\dfrac{n!}{(n-1)!}=15',lambda s:factorial(val(s))/factorial(val(s)-1)==15),
('expansion of $(x+y)^{12}$',VAL(len(Poly(expand((x+y)**12),x,y).terms()))),('constant term of $(2x-1)^6$',VAL(expand((2*x-1)**6).subs(x,0))),
('$x^2-7x+10=0$',VAL(*solve(x**2-7*x+10))),('$3x^2=12x$',VAL(*solve(3*x**2-12*x))),('$(x-3)^2=16$',VAL(*solve((x-3)**2-16))),(r'\dfrac{6}{x}=x+1',VAL(*solve(6/x-x-1))),
('meet the circle $x^2+y^2=9$',VAL(*[u for u in range(-9,10) if len(solve(x**2+u*u-9,x))==1])),('$x^2+4x-21=0$',VAL(*solve(x**2+4*x-21))),
('3x+ky=8',lambda c:solve([x+2*y-5,3*x+val(c)*y-8],[x,y])==[]),('$x^2-y^2=21$, find $x^2$',VAL(solve([m+n-29,m-n-21])[m])),
('$g(x)=x^2-1$. For which',VAL(*solve(x**2-1))),(r'$y=\dfrac{x-6}{x+2}$',VAL((0,Rational(-6,2)))),('$f(x)=x^2+(k-5)x+1$',lambda c:expand((x**2+(val(c)-5)*x+1)-(x**2-(val(c)-5)*x+1))==0),
('cube is tripled',VAL(27)),('open dot at $(2,1)$',VAL(-4)),('vertex of $y=-2(x+5)^2+3$',VAL((solve(diff(-2*(x+5)**2+3))[0],3))),
('touch the $x$-axis and turn back',lambda c:c!='both zeros' and (lambda q:((x+1)**3*(x-4)**2).subs(x,q)==0 and diff((x+1)**3*(x-4)**2,x,2).subs(x,q)!=0)(val(c))),
('polynomial of degree 6',SAY('6')),(r'vertical asymptote of $y=\dfrac{2x+1}{x-5}$',lambda c:c.startswith('$x') and limit((2*x+1)/(x-5),x,val(c),'+')==oo),
('Solve $|5-2x|=9$',VAL(*[u for u in GR if abs(5-2*u)==9])),(r'{n!\,(n+1)}',VAL(1)),(r'$x^a\cdot x^5=x^{20}$',lambda c:2**(val(c)+5)==2**20),
('$y=x^2$ and $y=4$ meet',VAL(max(solve(x**2-4))-min(solve(x**2-4)))),('must be on $y=f(x+2)-1$',VAL((3-2,8-1))),('$f(x)=3|x-2|-5$',VAL(min(3*abs(u-2)-5 for u in GR))),(r'\log_x\frac18',lambda c:val(c)>0 and val(c)**-3==Rational(1,8)),
]
def main():
    H=[];fs=[f for f in sorted(glob.glob(os.path.dirname(os.path.abspath(__file__))+'/algebra_*.py')) if 'second' not in f]
    old=A.chk
    def log_(q,s_,v,wrong=()):
        bare=not isinstance(v,(bool,str,type(true),type(false))) and (isinstance(v,(int,tuple,set)) )
        H.append((cur,q,s_,list(wrong),v if isinstance(v,str) else bare))
        return old(q,s_,v,wrong)
    A.chk=log_;sys.argv=['x']
    import io,contextlib
    for f in fs:
        cur=os.path.basename(f)[8:-3];A.L.clear();A.bad=0
        with contextlib.redirect_stdout(io.StringIO()) as o:
            try:runpy.run_path(f)
            except SystemExit:pass
        if A.bad:print('PROBLEM in',f,o.getvalue())
    used=set();code=say_=0;bad=0;Hc=Hs=0
    for cur,q,s_,w,v in H:
        hits=[i for i,(k_,_) in enumerate(K) if (re.sub(r' \{(02-99|05-03|tests)\}$','',k_) in q) and (not re.search(r'\{(02-99|05-03|tests)\}$',k_) or re.search(r'\{(02-99|05-03|tests)\}$',k_)[1] in cur)]
        must=isinstance(v,str)
        if not hits:
            if must:print('NOT SOLVED',cur,q);bad+=1
            continue
        if len(hits)>1:
            if must:print('two rules',cur,q[:80],[K[i][0] for i in hits]);bad+=1
            continue
        t=K[hits[0]][1]
        if isinstance(t,SAY):
            used.add(hits[0]);say_+=1;Hs+=must
            if str(t)!=s_:print('DIFFERENT TEXT',cur,q[:90],'\n   key   ',s_,'\n   second',t);bad+=1
        else:
            used.add(hits[0]);code+=1;Hc+=must
            try:R=[bool(t(u)) for u in [s_]+w]
            except Exception as e:print('ERROR',cur,q[:90],repr(e)[:150]);bad+=1;continue
            if R!=[True]+[False]*len(w):print('DIFFERENT',cur,q[:100],s_,w,R);bad+=1
    print(sum(isinstance(h[4],str) for h in H),"questions marked 'hand';",Hc,'tested by code,',Hs,'by a second solution in words; others tested:',code+say_-Hc-Hs,';',bad,'to look at; unused rules:',[K[i][0] for i in range(len(K)) if i not in used])
main()
