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

T('08-060',split=3)
R(r'Take out the greatest perfect-square factor: $\sqrt{ab}=\sqrt{a}\cdot\sqrt{b}$. For letters, divide the exponent by 2. A remainder of 1 stays inside. From Problem 7 on, all variables are positive.')
F(r'Simplify $3\sqrt{80x^3}$.', [
 (r'=3\sqrt{\blk\cdot 5\cdot x^2\cdot x}', r'The greatest perfect square that divides 80.'),
 (r'=3\cdot\blk\cdot\blk\sqrt{5x}', r'Take the roots of the squares.'),
 (r'=\blk x\sqrt{5x}', r'Multiply the outside numbers.')], ['$16$','$4$','$x$','$12$'])
e(P,'Find',r'\sqrt{144}','12')
e(P,'Find',r'\sqrt{\dfrac{49}{100}}',r'\dfrac{7}{10}')
e(P,'Find',r'-\sqrt{64}','-8')
P(r'Find $\sqrt{-16}$.','not a real number',abs(V(r'\sqrt{-16}').imag)>0)
P(r'For which $x$ is $\sqrt{x-9}$ a real number?',r'$x\geq 9$',all((Q(k,2)>=9)==(Q(k,2)-9>=0) for k in range(-60,60)))
P(r'For which $x$ is $\sqrt{15-3x}$ a real number?',r'$x\leq 5$',all((Q(k,2)<=5)==(15-3*Q(k,2)>=0) for k in range(-60,60)))
e(P,'Simplify',r'\sqrt{63}',r'3\sqrt{7}')
e(P,'Simplify',r'4\sqrt{50}',r'20\sqrt{2}')
e(P,'Simplify',r'\sqrt{36x^8}',r'6x^4')
e(P,'Simplify',r'\sqrt{44a^3b^6}',r'2ab^3\sqrt{11a}')
M(r'Isaac simplified $\sqrt{x^9}$ and got $x^3$. What went wrong? Write the correct answer. ($x$ is positive.)', r'Isaac took the root of the exponent. Divide the exponent by 2: $\sqrt{x^8\cdot x}=x^4\sqrt{x}$', same(r'\sqrt{x^9}',r'x^4\sqrt{x}'))
W(r'A stone falls $h$ meters in about $\sqrt{\dfrac{h}{5}}$ seconds. How long does it take to fall 80 meters?', '4 seconds', Q(80,5)==4**2)
W(r'A square field has area 180 m$^2$. Write the exact length of one side in simplest form. Then round to the nearest tenth.', r'$6\sqrt{5}$ m; about 13.4 m', 36*5==180 and round(sqrt(180),1)==13.4)
e(X,'Simplify',r'\sqrt{108}',r'6\sqrt{3}')
e(X,'Simplify',r'2\sqrt{45}',r'6\sqrt{5}')
e(X,'Simplify',r'\sqrt{x^{11}}',r'x^5\sqrt{x}',' ($x>0$)')

T('08-061',split=3)
R(r'For an $n$th root, take out perfect $n$th powers. For letters, divide the exponent by the index. The remainder stays inside. All variables are positive.')
F(r'Simplify $\sqrt[3]{-56x^7}$.', [
 (r'=\sqrt[3]{\blk\cdot 7\cdot x^6\cdot x}', r'Find the perfect cube. It is negative.'),
 (r'=\blk\, x^{\,\blk}\,\sqrt[3]{7x}', r'$7\div 3=\blk$, remainder \blk.'),
 (r'\left(-2x^2\right)^3=\blk\, x^6', r'Check the outside part.')], ['$-8$','$-2$','$2$','2','1','$-8$'])
e(P,'Find',r'\sqrt[3]{216}','6')
e(P,'Find',r'\sqrt[3]{-125}','-5')
e(P,'Find',r'\sqrt[4]{625}','5')
P(r'Find $\sqrt[4]{-1}$.','not a real number',all(k**4>=0 for k in range(-9,9)))
e(P,'Simplify',r'\sqrt[3]{192}',r'4\sqrt[3]{3}')
e(P,'Simplify',r'\sqrt[4]{162}',r'3\sqrt[4]{2}')
e(P,'Simplify',r'\sqrt[3]{x^{15}}',r'x^5')
e(P,'Simplify',r'\sqrt[3]{24x^7}',r'2x^2\sqrt[3]{3x}')
e(P,'Simplify',r'\sqrt[4]{32x^{11}}',r'2x^2\sqrt[4]{2x^3}')
e(P,'Simplify',r'\sqrt[3]{-135a^3b^4}',r'-3ab\sqrt[3]{5b}')
M(r'Mei simplified $\sqrt[3]{8x^9}$ and got $2x^6$. What went wrong? Write the correct answer.', r'Mei subtracted 3 from the exponent. Divide by the index: $9\div 3=3$. $2x^3$', same(r'\sqrt[3]{8x^9}','2x^3'))
W(r'A cube-shaped fish tank holds 512 cubic inches of water. How long is one side?', '8 in.', 8**3==512)
W(r'The radius of a ball with volume $V$ is $\sqrt[3]{\dfrac{3V}{4\pi}}$. Find the radius of a ball with volume $36\pi$ cm$^3$.', '3 cm', Q(3*36,4)==3**3)
e(X,'Find',r'\sqrt[3]{-343}','-7')
e(X,'Simplify',r'\sqrt[3]{72}',r'2\sqrt[3]{9}')
e(X,'Simplify',r'\sqrt[4]{81x^5}',r'3x\sqrt[4]{x}',' ($x>0$)')

T('08-062',split=3)
R(r'Simplify each radical first. Then add or subtract the coefficients of like radicals (same index and same radicand). Keep the radical the same. All variables are positive.')
F(r'Simplify $2\sqrt{27}+\sqrt{75}-4\sqrt{3}$.', [
 (r'=2\cdot\blk\sqrt{3}+\blk\sqrt{3}-4\sqrt{3}', r'$\sqrt{27}=\sqrt{9\cdot 3}$ and $\sqrt{75}=\sqrt{25\cdot 3}$'),
 (r'=\blk\sqrt{3}+5\sqrt{3}-4\sqrt{3}', r'Multiply the outside numbers.'),
 (r'=\blk\sqrt{3}', r'Combine the coefficients.')], ['$3$','$5$','$6$','$7$'])
e(P,'Simplify',r'3\sqrt{11}+5\sqrt{11}',r'8\sqrt{11}')
e(P,'Simplify',r'2\sqrt{10}-8\sqrt{10}',r'-6\sqrt{10}')
e(P,'Simplify',r'4\sqrt[3]{5}+\sqrt[3]{5}',r'5\sqrt[3]{5}')
e(P,'Simplify',r'6\sqrt{2}+\sqrt{7}-4\sqrt{2}',r'2\sqrt{2}+\sqrt{7}')
e(P,'Simplify',r'\sqrt{32}+\sqrt{2}',r'5\sqrt{2}')
e(P,'Simplify',r'\sqrt{48}-\sqrt{27}',r'\sqrt{3}')
e(P,'Simplify',r'2\sqrt{24}+\sqrt{150}',r'9\sqrt{6}')
e(P,'Simplify',r'\sqrt{20}+\sqrt{18}-\sqrt{5}',r'\sqrt{5}+3\sqrt{2}')
e(P,'Simplify',r'\sqrt[3]{128}-\sqrt[3]{2}',r'3\sqrt[3]{2}')
e(P,'Simplify',r'\sqrt{16x^3}+x\sqrt{9x}',r'7x\sqrt{x}')
M(r'Luis wrote $\sqrt{5}+\sqrt{7}=\sqrt{12}$. What went wrong? Write the correct answer.', r'Never add the radicands. $\sqrt{5}$ and $\sqrt{7}$ are not like radicals. The sum stays $\sqrt{5}+\sqrt{7}$', not same(r'\sqrt{5}+\sqrt{7}',r'\sqrt{12}') and sp.sqrt(5)+sp.sqrt(7)!=sp.sqrt(12))
W(r'A triangular sail has sides $\sqrt{32}$ m, $\sqrt{50}$ m and $\sqrt{18}$ m. Find its perimeter in simplest form. Then round to the nearest tenth.', r'$12\sqrt{2}$ m; about 17.0 m', same(r'\sqrt{32}+\sqrt{50}+\sqrt{18}',r'12\sqrt{2}') and round(12*sqrt(2),1)==17.0)
W(r'A rectangular pen is $\sqrt{12}$ m wide and $\sqrt{27}$ m long. How much fence goes all around it? Give the exact answer in simplest form.', r'$10\sqrt{3}$ m', same(r'2\sqrt{12}+2\sqrt{27}',r'10\sqrt{3}'))
e(X,'Simplify',r'7\sqrt{3}-2\sqrt{3}',r'5\sqrt{3}')
e(X,'Simplify',r'\sqrt{45}+\sqrt{5}',r'4\sqrt{5}')
e(X,'Simplify',r'\sqrt{98}-\sqrt{8}',r'5\sqrt{2}')

T('08-063',split=3)
R(r'Multiply (or divide) outside by outside and inside by inside. Then simplify. For two binomials, use FOIL, then combine like radicals. All variables are positive.')
F(r'Multiply $(3+\sqrt{2})(5-\sqrt{2})$.', [
 (r'=15-3\sqrt{2}+\blk\sqrt{2}-\blk', r'First, outer, inner, last. $\sqrt{2}\cdot\sqrt{2}=\blk$'),
 (r'=(15-\blk)+(-3+5)\sqrt{2}', r'Put like terms together.'),
 (r'=\blk+\blk\sqrt{2}', r'Combine.')], ['$5$','$2$','$2$','$2$','$13$','$2$'])
e(P,'Multiply',r'\sqrt{2}\cdot\sqrt{18}','6')
e(P,'Multiply',r'\sqrt{6}\cdot\sqrt{10}',r'2\sqrt{15}')
e(P,'Multiply',r'4\sqrt{3}\cdot 5\sqrt{6}',r'60\sqrt{2}')
e(P,'Simplify',r'(4\sqrt{3})^2','48')
e(P,'Divide',r'\dfrac{\sqrt{98}}{\sqrt{2}}','7')
e(P,'Divide',r'\dfrac{15\sqrt{35}}{3\sqrt{7}}',r'5\sqrt{5}')
e(P,'Divide',r'\dfrac{\sqrt{50x^7}}{\sqrt{2x}}',r'5x^3')
e(P,'Multiply',r'\sqrt{2}(5+\sqrt{14})',r'5\sqrt{2}+2\sqrt{7}')
e(P,'Multiply',r'(2+\sqrt{6})(1-\sqrt{6})',r'-4-\sqrt{6}')
e(P,'Expand',r'(\sqrt{7}-2)^2',r'11-4\sqrt{7}')
M(r'Zara multiplied $(\sqrt{5}+3)(\sqrt{5}-3)$ and got $25-9=16$. What went wrong? Write the correct answer.', r'$\sqrt{5}\cdot\sqrt{5}=5$, not 25. $5-9=-4$', same(r'(\sqrt{5}+3)(\sqrt{5}-3)','-4'))
W(r'A rectangular garden is $\sqrt{12}$ m by $\sqrt{75}$ m. Find its area.', r'$\sqrt{900}=30$ m$^2$', same(r'\sqrt{12}\cdot\sqrt{75}','30'))
W(r'A triangular road sign has base $4\sqrt{3}$ ft and height $\sqrt{6}$ ft. Find its area in simplest form.', r'$6\sqrt{2}$ ft$^2$', same(r'\dfrac{1}{2}\cdot 4\sqrt{3}\cdot\sqrt{6}',r'6\sqrt{2}'))
e(X,'Multiply',r'\sqrt{5}\cdot\sqrt{20}','10')
e(X,'Simplify',r'(2\sqrt{11})^2','44')
e(X,'Divide',r'\dfrac{\sqrt{72}}{\sqrt{8}}','3')

T('08-064',split=3)
R(r'Multiply the top \emph{and} the bottom by the same thing. Bottom $\sqrt{b}$: use $\sqrt{b}$. Bottom $a+\sqrt{b}$: use the conjugate, $a-\sqrt{b}$. Cube root: make the radicand a perfect cube.')
F(r'Rationalize $\dfrac{12}{4-\sqrt{10}}$.', [
 (r'=\dfrac{12}{4-\sqrt{10}}\cdot\dfrac{4+\sqrt{\blk}}{4+\sqrt{\blk}}', r'Multiply by the conjugate.'),
 (r'=\dfrac{12(4+\sqrt{10})}{16-\blk}', r'$(a-\sqrt{b})(a+\sqrt{b})=a^2-b$'),
 (r'=\dfrac{12(4+\sqrt{10})}{\blk}=2(4+\sqrt{10})', r'Subtract. Then divide 12.'),
 (r'=\blk+\blk\sqrt{10}', r'Distribute.')], ['$10$','$10$','$10$','$6$','$8$','$2$'])
e(P,'Rationalize',r'\dfrac{1}{\sqrt{6}}',r'\dfrac{\sqrt{6}}{6}')
e(P,'Rationalize',r'\dfrac{14}{\sqrt{7}}',r'2\sqrt{7}')
e(P,'Rationalize',r'\dfrac{\sqrt{5}}{\sqrt{3}}',r'\dfrac{\sqrt{15}}{3}')
e(P,'Rationalize',r'\dfrac{6}{\sqrt{15}}',r'\dfrac{2\sqrt{15}}{5}')
e(P,'Rationalize',r'\dfrac{7}{3\sqrt{5}}',r'\dfrac{7\sqrt{5}}{15}')
e(P,'Rationalize',r'\dfrac{10}{\sqrt{5x}}',r'\dfrac{2\sqrt{5x}}{x}',', $x>0$')
e(P,'Rationalize',r'\dfrac{5}{\sqrt[3]{25}}',r'\sqrt[3]{5}')
e(P,'Rationalize',r'\dfrac{3}{2-\sqrt{3}}',r'6+3\sqrt{3}')
e(P,'Rationalize',r'\dfrac{4}{\sqrt{7}+\sqrt{3}}',r'\sqrt{7}-\sqrt{3}')
e(P,'Rationalize',r'\dfrac{\sqrt{2}}{3-\sqrt{2}}',r'\dfrac{3\sqrt{2}+2}{7}')
M(r'To rationalize $\dfrac{2}{3+\sqrt{5}}$, Sam multiplied the top and the bottom by $\sqrt{5}$ and got $\dfrac{2\sqrt{5}}{3\sqrt{5}+5}$. What went wrong? Write the correct answer.', r'There is still a root on the bottom. Use the conjugate, $3-\sqrt{5}$: $\dfrac{2(3-\sqrt{5})}{9-5}=\dfrac{3-\sqrt{5}}{2}$', same(r'\dfrac{2}{3+\sqrt{5}}',r'\dfrac{3-\sqrt{5}}{2}'))
W(r'A square floor has a diagonal of 10 feet. Each side is $\dfrac{10}{\sqrt{2}}$ feet. Rationalize. Then round to the nearest tenth.', r'$5\sqrt{2}$ ft; about 7.1 ft', same(r'\dfrac{10}{\sqrt{2}}',r'5\sqrt{2}') and round(5*sqrt(2),1)==7.1)
W(r'A road sign is a triangle with three equal sides. Its height is 27 inches. Each side is $\dfrac{54}{\sqrt{3}}$ inches. Rationalize. Then round to the nearest inch.', r'$18\sqrt{3}$ in.; about 31 in.', same(r'\dfrac{54}{\sqrt{3}}',r'18\sqrt{3}') and near(18*sqrt(3)*sqrt(3)/2,27) and round(18*sqrt(3))==31)
e(X,'Rationalize',r'\dfrac{15}{\sqrt{3}}',r'5\sqrt{3}')
e(X,'Rationalize',r'\dfrac{\sqrt{7}}{\sqrt{2}}',r'\dfrac{\sqrt{14}}{2}')
e(X,'Rationalize',r'\dfrac{1}{\sqrt{5}-2}',r'\sqrt{5}+2')

T('08-065',split=3)
R(r'$x^{m/n}=\left(\sqrt[n]{x}\right)^m$: the bottom number is the root, the top number is the power. A negative exponent means 1 over the power. All variables are positive.')
F(r'Evaluate $32^{-3/5}$.', [
 (r'=\dfrac{1}{32^{3/5}}', r'Negative exponent: \blk{} over the power.'),
 (r'=\dfrac{1}{\left(\sqrt[5]{32}\right)^{\,\blk}\,}', r'The root is \blk. The power is on top.'),
 (r'=\dfrac{1}{\blk^3}=\dfrac{1}{\blk}', r'Take the root first. Then cube.')], ['1','$3$','5','$2$','$8$'])
e(P,'Evaluate',r'64^{1/2}','8')
e(P,'Evaluate',r'125^{2/3}','25')
e(P,'Evaluate',r'36^{-1/2}',r'\dfrac{1}{6}')
e(P,'Evaluate',r'\left(\dfrac{8}{27}\right)^{2/3}',r'\dfrac{4}{9}')
e(P,'Write with a rational exponent:',r'\sqrt[6]{x^5}',r'x^{5/6}')
e(P,'Write as a radical:',r'x^{4/9}',r'\sqrt[9]{x^4}')
e(P,'Simplify',r'x^{1/5}\cdot x^{1/2}',r'x^{7/10}')
e(P,'Simplify',r'\dfrac{x^{7/8}}{x^{1/4}}',r'x^{5/8}')
e(P,'Simplify',r'\left(8x^9\right)^{1/3}',r'2x^3')
P(r'Solve $x^{3/4}=27$, \; $x\geq 0$.',r'$x=27^{4/3}=81$',close(V('81^{3/4}'),27))
M(r'Nia wrote $8^{-1/3}=-2$. What went wrong? Write the correct answer.', r'A negative exponent does not make the answer negative. $\dfrac{1}{\sqrt[3]{8}}=\dfrac{1}{2}$', same('8^{-1/3}',r'\dfrac{1}{2}'))
W(r'Kepler published this law in 1619: a planet $a$ times as far from the sun as Earth goes around the sun in $a^{3/2}$ years. How many years does it take when $a=4$? When $a=9$?', '8 years; 27 years', close(V('4^{3/2}'),8) and close(V('9^{3/2}'),27))
W(r'The energy an animal uses grows about like $m^{3/4}$, where $m$ is its mass. One animal has 16 times the mass of another. About how many times as much energy does it use?', r'$16^{3/4}=8$ times', close(V('16^{3/4}'),8))
e(X,'Evaluate',r'16^{5/4}','32')
e(X,'Evaluate',r'100^{-1/2}',r'\dfrac{1}{10}')
e(X,'Simplify',r'x^{2/3}\cdot x^{1/6}',r'x^{5/6}',' ($x>0$)')

T('08-066',split=3)
R(r'Write each radical with a rational exponent. Use a common denominator. It is the new index. Write as one radical. All variables are positive.')
F(r'Write $\sqrt[3]{x^2}\cdot\sqrt[4]{x}$ as one radical.', [
 (r'=x^{2/3}\cdot x^{1/\blk}', r'Power over root.'),
 (r'=x^{8/12}\cdot x^{\blk/12}', r'Common denominator: 12'),
 (r'=x^{\blk/12}', r'Same base, so add the exponents.'),
 (r'=\sqrt[12]{x^{\,\blk}\,}', r'The new index is \blk.')], ['$4$','$3$','$11$','$11$','12'])
e(P,'Simplify',r'\sqrt[10]{x^5}',r'\sqrt{x}')
e(P,'Simplify',r'\sqrt[12]{x^8}',r'\sqrt[3]{x^2}')
e(P,'Simplify',r'\sqrt[4]{9x^2}',r'\sqrt{3x}')
e(P,'Simplify',r'\sqrt[6]{x^8}',r'x\sqrt[3]{x}')
e(P,'Write as one radical:',r'\sqrt{x}\cdot\sqrt[8]{x}',r'\sqrt[8]{x^5}')
e(P,'Write as one radical:',r'\sqrt[3]{x}\cdot\sqrt[9]{x^4}',r'\sqrt[9]{x^7}')
e(P,'Write as one radical:',r'\dfrac{\sqrt{x}}{\sqrt[5]{x}}',r'\sqrt[10]{x^3}')
e(P,'Write as one radical:',r'\sqrt[4]{\sqrt{x}}',r'\sqrt[8]{x}')
e(P,'Write as one radical:',r'\sqrt{2}\cdot\sqrt[3]{7}',r'\sqrt[6]{392}')
P(r'Which is greater, $\sqrt{6}$ or $\sqrt[3]{15}$?',r'$\sqrt[3]{15}$, since $\sqrt[6]{225}>\sqrt[6]{216}$',15**2==225 and 6**3==216 and 15**(1/3)>sqrt(6))
M(r'Jonas wrote $\sqrt[3]{x}\cdot\sqrt{x}=\sqrt[5]{x^2}$. What went wrong? Write the correct answer.', r'Jonas added the indexes. Add the exponents: $x^{1/3+1/2}=x^{5/6}=\sqrt[6]{x^5}$', same(r'\sqrt[3]{x}\cdot\sqrt{x}',r'\sqrt[6]{x^5}'))
W(r'On a piano, going up one key multiplies the frequency of the note by $\sqrt[12]{2}$. Going up 4 keys multiplies it by $\left(\sqrt[12]{2}\right)^4$. Write this as a radical with the smallest index.', r'$2^{4/12}=2^{1/3}=\sqrt[3]{2}$', same(r'\left(\sqrt[12]{2}\right)^4',r'\sqrt[3]{2}'))
W(r'A cube holds 10 cm$^3$. Each side is $\sqrt[3]{10}$ cm. The diagonal of one face is $\sqrt{2}\cdot\sqrt[3]{10}$ cm. Write this as one radical.', r'$\sqrt[6]{800}$ cm', same(r'\sqrt{2}\cdot\sqrt[3]{10}',r'\sqrt[6]{800}'))
e(X,'Simplify',r'\sqrt[8]{x^2}',r'\sqrt[4]{x}',' ($x>0$)')
e(X,'Write as one radical:',r'\sqrt{x}\cdot\sqrt[6]{x}',r'\sqrt[3]{x^2}',' ($x>0$)')
e(X,'Write as one radical:',r'\sqrt{2}\cdot\sqrt[4]{7}',r'\sqrt[4]{28}')

T('08-067',split=3)
R(r'$(x-h)^2+(y-k)^2=r^2$ is a circle with center $(h,k)$ and radius $r$. If the equation is multiplied out, complete the square for $x$ and for $y$. Add the same numbers to both sides.')
F(r'Find the center and radius of $x^2+y^2+4x-10y+13=0$.', [
 (r'x^2+4x+y^2-10y=\blk', r'Group. Move the number to the right.'),
 (r'x^2+4x+\blk+y^2-10y+\blk=-13+4+25', r'Half of each middle number, squared. Add to both sides.'),
 (r'(x+2)^2+(y-5)^2=\blk', r'Write each group as a square.'),
 (r'\text{center }(\blk,5),\quad r=\blk', r'Change the signs. Take the square root.')], ['$-13$','$4$','$25$','$16$','$-2$','$4$'])
def on(q,h,k,r2):
    """points all around the circle satisfy the equation q"""
    l,r=q.split('='); return all(close(V(l,x=h+sqrt(r2)*cos(j),y=k+sqrt(r2)*sin(j)),V(r)) for j in range(7))
def ce(k,ins,q,h,l,r2,rt,extra=''): k(f'{ins} ${q}$.'+extra,f'center $({h},{l})$, $r={rt}$',on(q,h,l,r2) and close(V(rt)**2,r2))
ce(P,'Find the center and radius of','(x-3)^2+(y+8)^2=36',3,-8,36,'6')
ce(P,'Find the center and radius of','(x+1)^2+y^2=100',-1,0,100,'10')
ce(P,'Find the center and radius of','(x-5)^2+(y+5)^2=28',5,-5,28,r'2\sqrt{7}')
P(r'Write the equation of the circle with center $(-6,2)$ and radius 5.',r'$(x+6)^2+(y-2)^2=25$',on('(x+6)^2+(y-2)^2=25',-6,2,25))
P(r'Write the equation of the circle with center $(1,-4)$ that passes through $(4,0)$.',r'$(x-1)^2+(y+4)^2=25$',on('(x-1)^2+(y+4)^2=25',1,-4,(4-1)**2+(0+4)**2))
P(r'A diameter has endpoints $(-2,1)$ and $(6,7)$. Write the equation of the circle.',r'$(x-2)^2+(y-4)^2=25$',on('(x-2)^2+(y-4)^2=25',(-2+6)/2,(1+7)/2,(6-2)**2+(7-4)**2))
ce(P,'Find the center and radius of','x^2+y^2-2x+12y+1=0',1,-6,36,'6')
ce(P,'Find the center and radius of','x^2+y^2+14y+40=0',0,-7,9,'3')
gr=r'\par\vspace{3pt}\centering\grid[.33]{6}'
ce(P,'Find the center and radius. Then graph','(x-1)^2+(y+2)^2=9',1,-2,9,'3',gr)
ce(P,'Find the center and radius. Then graph','x^2+y^2+4x-2y-11=0',-2,1,16,'4',gr)
M(r'Aisha wrote $(x+4)^2+(y-3)^2=5$ for the circle with center $(4,-3)$ and radius 5. What went wrong? Write the correct answer.', r'The signs are not changed, and 5 is not squared. $(x-4)^2+(y+3)^2=25$', on('(x-4)^2+(y+3)^2=25',4,-3,25))
W(r'A cell tower stands at $(3,-2)$ on a map in kilometers. It reaches 10 km in every direction. Write the equation of the edge of its area. Does it reach a house at $(9,5)$?', r'$(x-3)^2+(y+2)^2=100$. Yes: $36+49=85<100$', on('(x-3)^2+(y+2)^2=100',3,-2,100) and (9-3)**2+(5+2)**2==85)
ce(X,'Find the center and radius of','(x+7)^2+(y-4)^2=64',-7,4,64,'8')
X(r'Write the equation of the circle with center $(0,5)$, radius 3.',r'$x^2+(y-5)^2=9$',on('x^2+(y-5)^2=9',0,5,9))
X(r'Is $(-5,12)$ on the circle $x^2+y^2=169$?',r'Yes: $25+144=169$',(-5)**2+12**2==169)

T('08-068',split=3)
R(r'Treat $i$ like a variable. At the end change $i^2$ to $-1$. Powers of $i$: divide the exponent by 4 and use the remainder. To divide, multiply the top and the bottom by the conjugate of the bottom.')
F(r'Divide $\dfrac{3+4i}{2-i}$.', [
 (r'=\dfrac{3+4i}{2-i}\cdot\dfrac{2+\blk}{2+\blk}', r'Multiply by the conjugate of the bottom.'),
 (r'=\dfrac{6+3i+8i+4i^2}{4+\blk}', r'FOIL on top. $a^2+b^2$ on the bottom.'),
 (r'=\dfrac{\blk+11i}{5}', r'$4i^2=\blk$'),
 (r'=\dfrac{2}{5}+\dfrac{\blk}{5}i', r'Write as $a+bi$.')], ['$i$','$i$','$1$','$2$','$-4$','$11$'])
e(P,'Simplify',r'\sqrt{-49}','7i')
e(P,'Simplify',r'\sqrt{-27}',r'3i\sqrt{3}')
e(P,'Simplify',r'\sqrt{-5}\cdot\sqrt{-20}','-10')
e(P,'Simplify',r'i^{29}','i')
e(P,'Simplify',r'i^{50}','-1')
e(P,'Simplify',r'(5-3i)+(2+8i)','7+5i')
e(P,'Simplify',r'(1+6i)-(4-2i)','-3+8i')
e(P,'Multiply',r'(2+5i)(3-i)','11+13i')
e(P,'Expand',r'(4-i)^2','15-8i')
e(P,'Divide',r'\dfrac{6+2i}{1+i}','4-2i')
M(r'Ivan multiplied $(3+2i)(3-2i)$ and got $9-4=5$. What went wrong? Write the correct answer.', r'$-4i^2=-4(-1)=+4$, so $9+4=13$', same('(3+2i)(3-2i)','13'))
W(r'In an electric circuit, voltage is current times impedance. The current is $2+i$ amps and the impedance is $3-4i$ ohms. Find the voltage.', r'$10-5i$ volts', same('(2+i)(3-4i)','10-5i'))
W(r'In 1572, Rafael Bombelli printed rules for numbers like $2+i$ in his algebra book. He used the cube $(2+i)^3$. Find it. (First find $(2+i)^2$.)', r'$(2+i)^2=3+4i$; $(2+i)^3=2+11i$', same('(2+i)^2','3+4i') and same('(2+i)^3','2+11i'))
e(X,'Simplify',r'\sqrt{-36}','6i')
e(X,'Simplify',r'i^{14}','-1')
e(X,'Multiply',r'(2+i)(4+3i)','5+10i')
