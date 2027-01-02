from api import *
# ---- helpers: read the LaTeX of the problem and of the answer, and compare them as numbers ----
import re, cmath
def _py(s):
    s=re.sub(r'\\left|\\right|\\[;,! ]|\$|\\displaystyle|\\quad|\{,\}','',s); s=re.sub(r'\\[dt]frac',r'\\frac',s)
    if r'\div' in s: l,r=s.split(r'\div'); return f'fr({_py(l)},{_py(r)})'
    o=[]; i=0
    def arg(i):
        while s[i]==' ': i+=1
        if s[i]!='{': return s[i],i+1
        d=0; j=i
        while True:
            d+=(s[j]=='{')-(s[j]=='}'); j+=1
            if d==0: return s[i+1:j-1],j
    def atom(t):
        if o and (o[-1][-1] in ')' ): o.append('*')
        o.append(t)
    while i<len(s):
        c=s[i]
        if c==' ': i+=1
        elif c.isdigit(): m=re.match(r'\d+(\.\d+)?',s[i:])[0]; atom(f'N("{m}")'); i+=len(m)
        elif c.isalpha(): atom(f'(v["{c}"])'); i+=1
        elif c in '([': atom('('); i+=1
        elif c in ')]': o.append(')'); i+=1
        elif c in '+-/': o.append(c); i+=1
        elif c=='^': a,i=arg(i+1); o.append(f'**({_py(a)})')
        elif s.startswith(r'\frac',i): a,i=arg(i+5); b,i=arg(i); atom(f'fr({_py(a)},{_py(b)})')
        elif s.startswith(r'\sqrt',i):
            i+=5; n='2'
            if s[i]=='[': j=s.index(']',i); n=s[i+1:j]; i=j+1
            a,i=arg(i); atom(f'rt({_py(a)},{n})')
        elif s.startswith(r'\cdot',i): o.append('*'); i+=5
        elif s.startswith(r'\times',i): o.append('*'); i+=6
        elif s.startswith(r'\pi',i): atom('(PI)'); i+=3
        else: raise ValueError('cannot read '+s[i:])
    return ''.join(o)
def _rt(u,n):
    u=complex(u); u=complex(u.real,0.0) if u.imag==0 else u
    if abs(u.imag)<1e-12 and u.real<0 and n%2: return -(-u.real)**(1/n)
    return cmath.sqrt(u) if n==2 else u**(1/n)
_pts=[dict(zip('abcdhkmnpqrtuvwxyzRL',[1.3+((7*k+3*j*j+j)%17)/6 for j in range(20)])) for k in range(1,6)]
def V(s,**w):
    """number: the LaTeX s with letters replaced"""
    v=dict(i=1j); v.update(w); return complex(eval(_py(s),{'N':lambda t: complex(t),'fr':lambda a,b:a/b,'rt':_rt,'v':v,'PI':pi}))
def close(p,q): return abs(p-q)<=1e-7*max(1,abs(p),abs(q))
def same(p,q): return all(close(V(p,**w),V(q,**w)) for w in _pts)
def SY(s,dens=None):
    """sympy expression from LaTeX; also collects every denominator"""
    def fr(a,b):
        if dens is not None: dens.append(b)
        return a/b
    def rt(u,n): return sp.real_root(u,n) if n%2 else sp.root(u,n)
    return eval(_py(s),{'N':lambda t: sp.Rational(t),'fr':fr,'rt':rt,'v':{**{c:sp.Symbol(c) for c in 'abcdhkmnpqrtuvwxyzRL'},'i':sp.I},'PI':sp.pi})
def match(g,h):
    g=[complex(k) for k in g]; h=[complex(k) for k in h]
    return all(any(close(p,q) for q in h) for p in g) and all(any(close(p,q) for q in g) for p in h)
def e(k,ins,q,a,note='',ok=True):
    """expression problem: the answer must equal the question"""
    k((f'{ins} ${q}$.' if ins else f'${q}$'),f'${a}${note}',same(q,a) and ok)
def split(a):
    g=[];d=0;st=0
    for i,c in enumerate(a):
        if c=='(':
            if d==0: st=i+1
            d+=1
        elif c==')':
            d-=1
            if d==0: g.append(a[st:i])
    return g
def f(k,ins,q,a,note=''):
    """factoring problem: equal, and every factor in the answer is prime with no common number left"""
    def prime(g): c,l=sp.factor_list(SY(g)); return abs(c)==1 and sum(m for _,m in l)==1
    e(k,ins,q,a,note,all(prime(g) for g in split(a)))
def ex(k,ins,q,a,bad,only=False):
    """rational expression with excluded values bad; they are found from every denominator in the question"""
    D=[]; SY(q,D); X_=sp.Symbol('x'); z=set()
    for d in D: z|=set(sp.solve(sp.numer(sp.together(d)),X_))|set(sp.solve(sp.denom(sp.together(d)),X_))
    ok=match(z,[V(b) for b in bad]); n=r'$x\neq '+r',\,'.join(bad)+'$'
    if only: k(f'{ins} ${q}$.' if ins else f'${q}$',n,ok)
    else: k(f'{ins} ${q}$.' if ins else f'${q}$',f'${a}$, {n}',ok and same(q,a))
def so(k,ins,q,sol,note='',var='x',real=False,sep=True,ans=None,pick=None):
    """equation: sympy solves the question, the list sol must be all of its solutions"""
    l,r=q.split('='); w=sp.Symbol(var); z=[complex(sp.N(g)) for g in sp.solve(SY(l)-SY(r),w)]
    if real: z=[g for g in z if abs(g.imag)<1e-9]
    if pick: z=[g for g in z if pick(g.real)]
    ok=match(z,[V(g) for g in sol])
    a=ans or (' or '.join(f'${var}={g}$' for g in sol) if sol else 'no solution')
    k((f'{ins} ' if ins else 'Solve ')+f'${q}$.',a+note,ok)
def roots(q,var='x'): l,r=q.split('='); return [complex(sp.N(g)) for g in sp.solve(SY(l)-SY(r),sp.Symbol(var))]
def lcd(q,a): return sp.expand(sp.lcm([SY(d) for d in q])-SY(a))==0
def pm(*s): return [g for t in s for g in (t,'-'+t)]
# ---- layout: room around fractions in the answer list, in worked steps and in sentences ----
def _sp(a): return r'\lineskiplimit2pt\lineskip3pt '+a if r'\dfrac' in a else a
def _cf(q): return q.replace(r'\;}{',r'\;\rule[-11pt]{0pt}{1pt}}{\rule{0pt}{19pt}')  # space around the large bar of a complex fraction
def _fit(k,room=False): return lambda q,a,c: k(_cf(q)+(r'\lineskiplimit3pt\lineskip5pt ' if room and 'frac' in q else ''),_sp(a),c)
P,M,W,X=_fit(P),_fit(M,True),_fit(W,True),_fit(X); _F=F
def F(q,st,bl): _F(_cf(q),[(r'\rule[-16pt]{0pt}{39pt}'+a if r'\dfrac' in a else a,b) for a,b in st],[_sp(b) for b in bl])
_R=R
def R(s): _R((r'\lineskiplimit3pt\lineskip4pt ' if 'frac' in s else '')+s)

T('05-038',split=3)
R(r'Same base: multiply, \textbf{add} exponents; divide, \textbf{subtract} exponents. Power of a power: \textbf{multiply} exponents. $x^0=1$ when $x\neq 0$.')
F(r'Simplify $\dfrac{(4x^3y^2)^2}{8x^4y}$.', [
 (r'=\dfrac{16x^{\,\blk}\,y^{\,\blk}\,}{8x^4y}', r'Powers first. Multiply the exponents by 2.'),
 (r'=\blk\, x^{6-4}\,y^{4-\blk}', r'Divide the numbers. Subtract the exponents.'),
 (r'=2x^{\,\blk}\,y^{\,\blk}\,', r'Work out each exponent.')], ['$6$','$4$','$2$','$1$','$2$','$3$'])
e(P,'Simplify',r'x^4\cdot x^3',r'x^7')
e(P,'Simplify',r'(6a^2)(3a^5)',r'18a^7')
e(P,'Simplify',r'(-2m^3n)(7mn^4)',r'-14m^4n^5')
e(P,'Simplify',r'\dfrac{y^{11}}{y^6}',r'y^5')
e(P,'Simplify',r'\dfrac{28x^9}{7x^4}',r'4x^5')
e(P,'Simplify',r'9p^0',r'9')
e(P,'Simplify',r'(n^3)^6',r'n^{18}')
e(P,'Simplify',r'(2c^4d)^5',r'32c^{20}d^5')
e(P,'Simplify',r'\left(\dfrac{x^3}{4}\right)^2',r'\dfrac{x^6}{16}')
e(P,'Simplify',r'\dfrac{(3a^2b^3)^3}{9a^4b}',r'3a^2b^8')
M(r'Priya simplified $(3x^4)^2$ and got $3x^8$. What went wrong? Write the correct answer.', r'The 3 must be squared too. $9x^8$', same('(3x^4)^2','9x^8') and not same('(3x^4)^2','3x^8'))
W(r'The number of bacteria in a dish doubles every hour. After 5 hours there are $2^5$ times as many as at the start. Write the number of times as many after 3 more hours as one power of 2. Then find its value.', r'$2^5\cdot 2^3=2^8$; 256 times as many', 2**5*2**3==2**8==256)
W(r'A cube-shaped box has sides $2x$ cm long. Write its volume with no parentheses. Find the volume when $x=5$.', r'$8x^3$ cm$^3$; 1,000 cm$^3$', same('(2x)^3','8x^3') and 8*5**3==1000)
e(X,'Simplify',r'(5x^3)(2x^6)',r'10x^9')
e(X,'Simplify',r'(3a^2b)^3',r'27a^6b^3')
e(X,'Simplify',r'\dfrac{(2x^4)^3}{4x^5}',r'2x^7')

T('05-039',split=3)
R(r'A factor with a negative exponent moves across the fraction bar. Its exponent becomes positive: \; $x^{-n}=\dfrac{1}{x^n}$ \; and \; $\dfrac{1}{x^{-n}}=x^n$.')
F(r'Simplify $(3a^{-2}b^4)^{-2}$.', [
 (r'=3^{-2}\,a^{(-2)(\blk)}\,b^{4(\blk)}', r'The power goes on every factor.'),
 (r'=3^{-2}\,a^{\,\blk}\,\,b^{\,\blk}\,', r'Multiply the exponents.'),
 (r'=\dfrac{a^4}{\blk\,b^{\,\blk}\,}', r'Move $3^{-2}$ and $b$ down. $3^2=9$')], ['$-2$','$-2$','$4$','$-8$','$9$','$8$'])
e(P,'Evaluate',r'6^{-2}',r'\dfrac{1}{36}')
e(P,'Evaluate',r'\dfrac{1}{4^{-3}}',r'64')
e(P,'Evaluate',r'\left(\dfrac{2}{5}\right)^{-2}',r'\dfrac{25}{4}')
e(P,'Evaluate',r'2^{-1}+5^{-1}',r'\dfrac{7}{10}')
e(P,'Write with positive exponents:',r'9x^{-3}',r'\dfrac{9}{x^3}')
e(P,'Write with positive exponents:',r'\dfrac{4a^{-2}}{c^{-5}}',r'\dfrac{4c^5}{a^2}')
e(P,'Simplify',r'\dfrac{x^3}{x^{10}}',r'\dfrac{1}{x^7}')
e(P,'Simplify',r'\dfrac{14m^{-1}n^4}{21m^3n^{-2}}',r'\dfrac{2n^6}{3m^4}')
e(P,'Simplify',r'(5y)^{-3}',r'\dfrac{1}{125y^3}')
e(P,'Simplify',r'\left(\dfrac{x^{-4}}{2y^3}\right)^{-2}',r'4x^8y^6')
M(r'Leo wrote $2^{-4}=-16$. What went wrong? Write the correct answer.', r'A negative exponent does not make the answer negative. It means 1 over the power. $2^{-4}=\dfrac{1}{16}$', Q(2)**-4==Q(1,16))
W(r'A medicine in the blood drops to half every hour. After $n$ hours the fraction left is $2^{-n}$. What fraction is left after 6 hours?', r'$2^{-6}=\dfrac{1}{64}$', Q(2)**-6==Q(1,64) and Q(1,2)**6==Q(1,64))
W(r'One milliliter is $10^{-3}$ liter. Write $10^{-3}$ as a fraction. How many milliliters are in 1 liter?', r'$\dfrac{1}{1{,}000}$; 1,000 mL', Q(10)**-3==Q(1,1000) and 1/Q(10)**-3==1000)
e(X,'Evaluate',r'3^{-3}',r'\dfrac{1}{27}')
e(X,'Write with positive exponents:',r'5x^{-2}y',r'\dfrac{5y}{x^2}')
e(X,'Simplify',r'(2x^{-1})^{-3}',r'\dfrac{x^3}{8}')

T('05-040',split=3)
R(r'The front number is at least 1 and less than 10. Large numbers have a positive exponent. Small numbers have a negative exponent. Multiply: add the exponents. Divide: subtract them.')
F(r'Multiply $(7\times 10^{-4})(6\times 10^9)$.', [
 (r'=(\blk\times 6)\times 10^{-4+\blk}', r'Front numbers together. Powers of 10 together.'),
 (r'=\blk\times 10^5', r'Multiply. Add the exponents.'),
 (r'=4.2\times 10^{\,\blk}\,\times 10^5', r'42 is too large.'),
 (r'=4.2\times 10^{\,\blk}\,', r'Add the exponents.')], ['$7$','$9$','$42$','$1$','$6$'])
def sci(a): m,p=re.match(r'([\d.]+)\\times 10\^\{?(-?\d+)\}?$',a).groups(); return 1<=float(m)<10
e(P,'Write in scientific notation:',r'832{,}000',r'8.32\times 10^5',ok=sci(r'8.32\times 10^5'))
e(P,'Write in scientific notation:',r'0.0047',r'4.7\times 10^{-3}',ok=sci(r'4.7\times 10^{-3}'))
e(P,'Write in standard form:',r'5.09\times 10^4',r'50{,}900')
P(r'Write in standard form: $6.2\times 10^{-5}$.','0.000062',Q('6.2')*Q(10)**-5==Q('0.000062'))
e(P,'Write in scientific notation:',r'36\times 10^7',r'3.6\times 10^8',ok=sci(r'3.6\times 10^8'))
e(P,'Multiply',r'(3\times 10^6)(2\times 10^{-2})',r'6\times 10^4')
e(P,'Multiply',r'(8\times 10^5)(2.5\times 10^4)',r'2\times 10^{10}')
e(P,'Divide',r'\dfrac{9.6\times 10^8}{3.2\times 10^3}',r'3\times 10^5')
P(r'Divide $\dfrac{1.5\times 10^4}{5\times 10^9}$.',r'$3\times 10^{-6}$',Q('1.5')*10**4/(5*10**9)==3*Q(10)**-6)
P(r'Which is larger, $5.1\times 10^{-7}$ or $4.9\times 10^{-6}$?',r'$4.9\times 10^{-6}$',Q('4.9')*Q(10)**-6>Q('5.1')*Q(10)**-7)
M(r'Amina wrote $0.00093=9.3\times 10^{4}$. What went wrong? Write the correct answer.', r'0.00093 is a small number, so the exponent is negative. $9.3\times 10^{-4}$', Q('9.3')*Q(10)**-4==Q('0.00093'))
W(r'A red blood cell is about $8\times 10^{-6}$ m wide. How many fit side by side in a line $2\times 10^{-2}$ m long?', r'$2.5\times 10^3$, or 2,500 cells', Q(2)*Q(10)**-2/(8*Q(10)**-6)==2500)
W(r'Mars is about $2.25\times 10^8$ km from Earth, on average. Light travels $3\times 10^5$ km each second. How many seconds does light take to go from Earth to Mars?', r'$7.5\times 10^2$, or 750 seconds', Q('2.25')*10**8/(3*10**5)==750)
X(r'Write $0.000508$ in scientific notation.',r'$5.08\times 10^{-4}$',Q('5.08')*Q(10)**-4==Q('0.000508'))
e(X,'Multiply',r'(4\times 10^3)(5\times 10^6)',r'2\times 10^{10}')
e(X,'Divide',r'\dfrac{7.2\times 10^9}{9\times 10^2}',r'8\times 10^6')

T('05-041',split=3)
R(r'Standard form: highest exponent first. To add, combine like terms. To subtract, change \textbf{every} sign in the second polynomial, then add.')
F(r'Subtract $(7x^2-3x+4)-(2x^2+5x-9)$.', [
 (r'=7x^2-3x+4-2x^2-\blk+\blk', r'Change all three signs.'),
 (r'=(7x^2-2x^2)+(-3x-5x)+(4+\blk)', r'Put like terms together.'),
 (r'=\blk x^2-\blk x+\blk', r'Combine.')], ['$5x$','$9$','$9$','$5$','$8$','$13$'])
P(r'Write in standard form. Give the degree and the leading coefficient: \; $8x-3x^5+x^2$',r'$-3x^5+x^2+8x$; degree 5; leading coefficient $-3$',sp.Poly(8*x-3*x**5+x**2).degree()==5 and sp.Poly(8*x-3*x**5+x**2).LC()==-3)
P(r'Classify by number of terms. Give the degree: \; $7x^2-4$',r'binomial, degree 2',len(sp.Poly(7*x**2-4).terms())==2 and sp.Poly(7*x**2-4).degree()==2)
P(r'Evaluate $x^2-6x+2$ at $x=5$.',r'$-3$',(x**2-6*x+2).subs(x,5)==-3)
P(r'Evaluate $-2x^2+3x+1$ at $x=-3$.',r'$-26$',(-2*x**2+3*x+1).subs(x,-3)==-26)
e(P,'Add',r'(6x-7)+(3x+2)',r'9x-5')
e(P,'Add',r'(2x^2+9x-3)+(5x^2-4x+8)',r'7x^2+5x+5')
e(P,'Add',r'(x^3-6x+2)+(3x^3+7x^2-x)',r'4x^3+7x^2-7x+2')
e(P,'Subtract',r'(8x+3)-(5x-6)',r'3x+9')
e(P,'Subtract',r'(6x^2-x-4)-(x^2+3x-9)',r'5x^2-4x+5')
e(P,'Subtract',r'(7ab^2+3a^2b)-(2ab^2-4a^2b)',r'5ab^2+7a^2b')
M(r'Chen simplified $(5x^2+2x)-(3x^2-6x)$ and got $2x^2-4x$. What went wrong? Write the correct answer.', r'The sign of $-6x$ was not changed. $5x^2+2x-3x^2+6x=2x^2+8x$', same('(5x^2+2x)-(3x^2-6x)','2x^2+8x'))
W(r'A field is $3x+10$ yards long and $2x-5$ yards wide. Write its perimeter. Find the perimeter when $x=30$.', r'$10x+10$ yd; 310 yd', same('2(3x+10)+2(2x-5)','10x+10') and 10*30+10==310)
W(r'A bakery sells $n$ loaves for $6n$ dollars. Making them costs $2n+150$ dollars. Write the profit (sales minus cost). Find the profit for 100 loaves.', r'$4n-150$ dollars; \$250', same('6n-(2n+150)','4n-150') and 6*100-(2*100+150)==250)
X(r'Evaluate $3x^2-2x$ at $x=-4$.',r'$56$',(3*x**2-2*x).subs(x,-4)==56)
e(X,'Subtract',r'(4x^2-x)-(x^2-5x)',r'3x^2+4x')
e(X,'Add',r'(2x^2-7)+(5x^2+x+3)',r'7x^2+x-4')

T('05-042',split=3)
R(r'Multiply \textbf{every} term of the first polynomial by \textbf{every} term of the second. Then combine like terms. For two binomials use FOIL: First, Outer, Inner, Last.')
F(r'Multiply $(x+4)(x^2-2x+5)$.', [
 (r'=x(x^2-2x+5)+\blk(x^2-2x+5)', r'Multiply by $x$. Then multiply by the second term.'),
 (r'=x^3-2x^2+\blk+\blk-8x+\blk', r'Six products.'),
 (r'=x^3+\blk x^2-\blk x+20', r'Combine like terms.')], ['$4$','$5x$','$4x^2$','$20$','$2$','$3$'])
e(P,'Multiply',r'4x(x-6)',r'4x^2-24x')
e(P,'Multiply',r'-2x^2(3x^2+x-5)',r'-6x^4-2x^3+10x^2')
e(P,'Multiply',r'(x+8)(x+3)',r'x^2+11x+24')
e(P,'Multiply',r'(x-9)(x+2)',r'x^2-7x-18')
e(P,'Multiply',r'(x-3)(x-10)',r'x^2-13x+30')
e(P,'Multiply',r'(3x+2)(x-5)',r'3x^2-13x-10')
e(P,'Multiply',r'(4x-1)(2x-7)',r'8x^2-30x+7')
e(P,'Multiply',r'(a-2b)(3a+5b)',r'3a^2-ab-10b^2')
e(P,'Multiply',r'(x-2)(x^2+6x-1)',r'x^3+4x^2-13x+2')
e(P,'Multiply',r'(x+1)(x-2)(x+5)',r'x^3+4x^2-7x-10')
M(r'Sofia multiplied $(x-3)(x+7)$ and got $x^2+4x+21$. What went wrong? Write the correct answer.', r'The last product is $(-3)(7)=-21$, not $+21$. $x^2+4x-21$', same('(x-3)(x+7)','x^2+4x-21'))
W(r'A garden is $x+5$ feet wide and $2x+1$ feet long. Write its area with no parentheses. Find the area when $x=10$.', r'$2x^2+11x+5$ ft$^2$; 315 ft$^2$', same('(x+5)(2x+1)','2x^2+11x+5') and 15*21==315)
W(r'A shipping box is $x$ inches high, $x+2$ inches wide and $x+4$ inches long. Write its volume with no parentheses.', r'$x^3+6x^2+8x$ in.$^3$', same('x(x+2)(x+4)','x^3+6x^2+8x'))
e(X,'Multiply',r'3x(2x-5)',r'6x^2-15x')
e(X,'Multiply',r'(x+9)(x-6)',r'x^2+3x-54')
e(X,'Multiply',r'(2x+3)(3x-1)',r'6x^2+7x-3')

T('05-043',split=3)
R(r'$(a+b)^2=a^2+2ab+b^2$ \quad $(a-b)^2=a^2-2ab+b^2$ \quad $(a+b)(a-b)=a^2-b^2$\\[3pt] $(a+b)^3=a^3+3a^2b+3ab^2+b^3$ \quad $(a-b)^3=a^3-3a^2b+3ab^2-b^3$')
F(r'Expand $(4x-5)^2$.', [
 (r'a=\blk,\quad b=\blk', r'Use the pattern $(a-b)^2$.'),
 (r'=(4x)^2-2(\blk)(\blk)+5^2', r'Put $a$ and $b$ in the pattern.'),
 (r'=\blk x^2-\blk x+25', r'Square the 4 also.')], ['$4x$','$5$','$4x$','$5$','$16$','$40$'])
e(P,'Expand',r'(x+9)^2',r'x^2+18x+81')
e(P,'Expand',r'(3x+2)^2',r'9x^2+12x+4')
e(P,'Expand',r'(x-11)^2',r'x^2-22x+121')
e(P,'Expand',r'(4a-3b)^2',r'16a^2-24ab+9b^2')
e(P,'Multiply',r'(x+6)(x-6)',r'x^2-36')
e(P,'Multiply',r'(7x+2)(7x-2)',r'49x^2-4')
e(P,'Multiply',r'(3a-8b)(3a+8b)',r'9a^2-64b^2')
e(P,'Expand',r'(x+4)^3',r'x^3+12x^2+48x+64')
e(P,'Expand',r'(2x-1)^3',r'8x^3-12x^2+6x-1')
P(r'Use a special product to find $62\times 58$.',r'$(60+2)(60-2)=3{,}600-4=3{,}596$',62*58==3600-4==3596)
M(r'Omar expanded $(2x+7)^2$ and got $4x^2+49$. What went wrong? Write the correct answer.', r'The middle term $2(2x)(7)=28x$ is missing. $4x^2+28x+49$', same('(2x+7)^2','4x^2+28x+49'))
W(r'A square patio has sides $x$ feet long. Every side is made 3 feet longer. Write the new area with no parentheses. By how much did the area grow?', r'$x^2+6x+9$ ft$^2$; it grew by $6x+9$ ft$^2$', same('(x+3)^2','x^2+6x+9') and same('(x+3)^2-x^2','6x+9'))
W(r'A hall floor has 104 rows with 96 tiles in each row. Use a special product to find the number of tiles.', r'$(100+4)(100-4)=10{,}000-16=9{,}984$ tiles', 104*96==10000-16==9984)
e(X,'Expand',r'(x-12)^2',r'x^2-24x+144')
e(X,'Multiply',r'(5x+6)(5x-6)',r'25x^2-36')
X(r'Use a special product to find $71\times 69$.',r'$4{,}900-1=4{,}899$',71*69==70**2-1==4899)

T('05-044')
R(r'Monomial below: divide \textbf{each} term. Long division: divide, multiply, subtract, bring down. Synthetic division by $x-c$: bring down, multiply by $c$, add. Write 0 for a missing term.')
F(r'Divide $(x^3-5x^2+2x+8)\div(x-4)$. Use synthetic division.', [
 (r'\begin{array}[t]{@{}r|rrrr@{}}4&1&-5&2&8\\&&4&\blk&\blk\\\hline&1&\blk&\blk&0\end{array}', r'$c=4$. Multiply by 4, then add. Work one column at a time.'),
 (r'=x^2-x-\blk', r'The quotient starts one degree lower.'),
 (r'P(4)=64-80+8+8=\blk', r'Check: the remainder is $P(4)$.')], ['$-4$','$-8$','$-1$','$-2$','$2$','$0$'])
e(P,'Divide',r'\dfrac{8x^3-12x}{4x}',r'2x^2-3')
e(P,'Divide',r'\dfrac{18a^4b^3+6a^2b}{6a^2b}',r'3a^2b^2+1')
e(P,'Divide',r'(x^2+8x+15)\div(x+5)',r'x+3')
e(P,'Divide',r'(2x^2-5x-12)\div(x-4)',r'2x+3')
e(P,'Divide',r'(x^2+3x+8)\div(x+1)',r'x+2+\dfrac{6}{x+1}')
e(P,'Divide',r'(x^3+8)\div(x+2)',r'x^2-2x+4')
e(P,'Use synthetic division:',r'(x^3-4x^2+x+6)\div(x-2)',r'x^2-2x-3')
e(P,'Use synthetic division:',r'(2x^3+7x^2-10)\div(x+3)',r'2x^2+x-3-\dfrac{1}{x+3}')
P(r'Find the remainder when $x^3-3x^2+5$ is divided by $x+1$.',r'$P(-1)=-1-3+5=1$',sp.rem(x**3-3*x**2+5,x+1,x)==1)
P(r'For what value of $k$ is $x-2$ a factor of $x^2+kx-14$?',r'$k=5$',sp.rem(x**2+5*x-14,x-2,x)==0)
M(r'Kofi divided $(x^3-2x+5)\div(x-1)$. In the synthetic division Kofi wrote only the coefficients $1,\,-2,\,5$. What went wrong? Write the correct answer.', r'There is no $x^2$ term, so write 0 for it: $1,\,0,\,-2,\,5$. The answer is $x^2+x-1+\dfrac{4}{x-1}$', same(r'(x^3-2x+5)\div(x-1)',r'x^2+x-1+\dfrac{4}{x-1}'))
W(r'A solar panel has area $2x^2+11x+15$ square feet. It is $x+3$ feet wide. How long is it?', r'$2x+5$ ft', same(r'(2x^2+11x+15)\div(x+3)','2x+5'))
W(r'A water tank holds $x^3+6x^2+11x+6$ cubic meters. It is $x+1$ meters high. Write the area of its base.', r'$x^2+5x+6$ m$^2$', same(r'(x^3+6x^2+11x+6)\div(x+1)','x^2+5x+6'))
e(X,'Divide',r'\dfrac{15x^3-10x^2}{5x^2}',r'3x-2')
e(X,'Divide',r'(x^2+9x+20)\div(x+4)',r'x+5')
X(r'Find the remainder when $x^3-2x+7$ is divided by $x-2$.',r'$11$',sp.rem(x**3-2*x+7,x-2,x)==11)
