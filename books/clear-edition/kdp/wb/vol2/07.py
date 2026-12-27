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

T('07-052',split=3)
R(r'Factor the top and the bottom. Set the \textbf{original} denominator equal to 0 to find the excluded values. Cancel common \textbf{factors}, never terms.')
F(r'Simplify $\dfrac{x^2-4x}{x^2-16}$. State the excluded values.', [
 (r'=\dfrac{x(x-\blk)}{(x-4)(x+\blk)}', r'Factor the top and the bottom.'),
 (r'=\dfrac{x}{x+\blk}', r'Cancel the common factor.'),
 (r'x\neq\blk,\; x\neq\blk', r'Use the original denominator.')], ['$4$','$4$','$4$','$4$','$-4$'])
ex(P,'Find the excluded value of',r'\dfrac{5}{x-7}','',['7'],True)
ex(P,'Find the excluded values of',r'\dfrac{x+2}{x^2-36}','',['6','-6'],True)
ex(P,'Find the excluded values of',r'\dfrac{4}{x^2+x-12}','',['3','-4'],True)
ex(P,'Simplify. State the excluded values.\\par\\vspace{4pt}\\hspace*{1.9em}',r'\dfrac{8x^2}{12x^5}',r'\dfrac{2}{3x^3}',['0'])
ex(P,'Simplify. State the excluded values.\\par\\vspace{4pt}\\hspace*{1.9em}',r'\dfrac{x^2+9x}{x}',r'x+9',['0'])
ex(P,'Simplify. State the excluded values.\\par\\vspace{4pt}\\hspace*{1.9em}',r'\dfrac{x^2-64}{x+8}',r'x-8',['-8'])
ex(P,'Simplify. State the excluded values.\\par\\vspace{4pt}\\hspace*{1.9em}',r'\dfrac{x^2+2x-8}{x^2-4}',r'\dfrac{x+4}{x+2}',['2','-2'])
ex(P,'Simplify. State the excluded values.\\par\\vspace{4pt}\\hspace*{1.9em}',r'\dfrac{5x+15}{x^2+7x+12}',r'\dfrac{5}{x+4}',['-3','-4'])
ex(P,'Simplify. State the excluded values.\\par\\vspace{4pt}\\hspace*{1.9em}',r'\dfrac{x-9}{9-x}',r'-1',['9'])
ex(P,'Simplify. State the excluded values.\\par\\vspace{4pt}\\hspace*{1.9em}',r'\dfrac{x^2-7x+6}{36-x^2}',r'-\dfrac{x-1}{x+6}',['6','-6'])
M(r'Ravi wrote $\dfrac{x+8}{x+2}=\dfrac{8}{2}=4$. What went wrong? Write the correct answer.', r'Ravi cancelled $x$, but here $x$ is a term, not a factor. The fraction cannot be simplified.', sp.gcd(x+8,x+2)==1 and Q(1+8,1+2)!=4)
W(r'A cube-shaped cell has sides $s$. Its surface area is $6s^2$ and its volume is $s^3$. Simplify $\dfrac{6s^2}{s^3}$. Find its value when $s=2$ and when $s=3$. Which cell has more surface for its volume?', r'$\dfrac{6}{s}$; 3 and 2; the smaller cell', Q(6*4,8)==Q(6,2)==3 and Q(6*9,27)==Q(6,3)==2)
W(r'A field has area $x^2+11x+24$ square meters. Its width is $x+3$ meters. Write its length as a fraction and simplify. Find the length when $x=40$.', r'$\dfrac{x^2+11x+24}{x+3}=x+8$; 48 m', same(r'\dfrac{x^2+11x+24}{x+3}','x+8') and 40+8==48)
ex(X,'Find the excluded values of',r'\dfrac{3}{x^2-5x}','',['0','5'],True)
ex(X,'Simplify',r'\dfrac{x^2-49}{x-7}','x+7',['7'])
ex(X,'Simplify',r'\dfrac{2-x}{x-2}','-1',['2'])

T('07-053',split=3)
R(r'Multiply: factor, cancel common factors, then multiply straight across. Divide: multiply by the reciprocal of the second fraction. Exclude every value that makes a denominator \emph{or} the divisor 0.')
F(r'Divide $\dfrac{x^2-25}{6x}\div\dfrac{x+5}{3x^2}$. State the excluded values.', [
 (r'=\dfrac{x^2-25}{6x}\cdot\dfrac{\blk}{x+5}', r'Flip the second fraction.'),
 (r'=\dfrac{(x-\blk)(x+\blk)}{6x}\cdot\dfrac{3x^2}{x+5}', r'Factor. Difference of squares.'),
 (r'=\dfrac{x(x-5)}{\blk}', r'Cancel $(x+5)$ and $3x$.'),
 (r'x\neq 0,\; x\neq\blk', r'From $6x$, $3x^2$ and $x+5$.')], ['$3x^2$','$5$','$5$','$2$','$-5$'])
ex(P,'Multiply. State the excluded values.\\par\\vspace{4pt}\\hspace*{1.9em}',r'\dfrac{x^2}{5}\cdot\dfrac{15}{x^3}',r'\dfrac{3}{x}',['0'])
P(r'Multiply. State the excluded values.\par\vspace{4pt}\hspace*{1.9em}$\dfrac{6a^3}{7b^2}\cdot\dfrac{14b}{9a}$.',r'$\dfrac{4a^2}{3b}$, $a\neq 0$, $b\neq 0$',same(r'\dfrac{6a^3}{7b^2}\cdot\dfrac{14b}{9a}',r'\dfrac{4a^2}{3b}'))
ex(P,'Multiply. State the excluded values.\\par\\vspace{4pt}\\hspace*{1.9em}',r'\dfrac{x+4}{x-1}\cdot\dfrac{x-1}{9}',r'\dfrac{x+4}{9}',['1'])
ex(P,'Multiply. State the excluded values.\\par\\vspace{4pt}\\hspace*{1.9em}',r'\dfrac{x^2-36}{5x}\cdot\dfrac{10x^2}{x-6}',r'2x(x+6)',['0','6'])
ex(P,'Multiply. State the excluded values.\\par\\vspace{4pt}\\hspace*{1.9em}',r'\dfrac{x^2+3x-10}{x^2-25}\cdot\dfrac{x-5}{4x}',r'\dfrac{x-2}{4x}',['0','5','-5'])
ex(P,'Divide. State the excluded values.\\par\\vspace{4pt}\\hspace*{1.9em}',r'\dfrac{8}{x^2}\div\dfrac{4}{x}',r'\dfrac{2}{x}',['0'])
P(r'Divide. State the excluded values.\par\vspace{4pt}\hspace*{1.9em}$\dfrac{a^2}{b}\div a$.',r'$\dfrac{a}{b}$, $a\neq 0$, $b\neq 0$',same(r'\dfrac{a^2}{b}\div a',r'\dfrac{a}{b}'))
ex(P,'Divide. State the excluded values.\\par\\vspace{4pt}\\hspace*{1.9em}',r'\dfrac{x^2-5x}{x+2}\div\dfrac{x-5}{3x+6}',r'3x',['-2','5'])
ex(P,'Divide. State the excluded values.\\par\\vspace{4pt}\\hspace*{1.9em}',r'(x^2-4)\div\dfrac{x+2}{x}',r'x(x-2)',['0','-2'])
ex(P,'Divide. State the excluded values.\\par\\vspace{4pt}\\hspace*{1.9em}',r'\dfrac{x^2+8x+15}{x^2-9}\div\dfrac{x+5}{x-3}',r'1',['3','-3','-5'])
M(r'To multiply $\dfrac{x+5}{4}\cdot\dfrac{8}{x}$, Ada cancelled the $x$ in $x+5$ with the $x$ below and got $2\cdot 5=10$. What went wrong? Write the correct answer.', r'In $x+5$, $x$ is a term, not a factor. Only 4 and 8 cancel: $\dfrac{2(x+5)}{x}$, $x\neq 0$', same(r'\dfrac{x+5}{4}\cdot\dfrac{8}{x}',r'\dfrac{2(x+5)}{x}'))
W(r'A hiker walks $\dfrac{x^2+4x}{3}$ km in $\dfrac{x+4}{6}$ hours. Speed is distance divided by time. Find the speed. What is it when $x=2$?', r'$2x$ km/h; 4 km/h', same(r'\dfrac{x^2+4x}{3}\div\dfrac{x+4}{6}','2x') and Q(12,3)/Q(6,6)==4)
W(r'A sign is $\dfrac{x^2-1}{2}$ feet long and $\dfrac{4}{x+1}$ feet high. Find its area. What is it when $x=4$?', r'$2(x-1)$ ft$^2$; 6 ft$^2$', same(r'\dfrac{x^2-1}{2}\cdot\dfrac{4}{x+1}','2(x-1)') and Q(15,2)*Q(4,5)==6)
e(X,'Multiply',r'\dfrac{x}{8}\cdot\dfrac{4}{x^3}',r'\dfrac{1}{2x^2}',r', $x\neq 0$')
e(X,'Divide',r'\dfrac{9}{x}\div\dfrac{3}{x^2}',r'3x',r', $x\neq 0$')
ex(X,'Divide',r'\dfrac{x^2-1}{5}\div\dfrac{x-1}{10}',r'2(x+1)',['1'])

T('07-054',split=3)
R(r'Factor every denominator. The LCD has \textbf{every different factor}, each with its \textbf{greatest exponent}. To rewrite a fraction, multiply the top \emph{and} the bottom by the missing factor.')
F(r'Rewrite $\dfrac{4}{x^2-6x}$ and $\dfrac{7}{x-6}$ with their LCD. State the excluded values.', [
 (r'x^2-6x=\blk(x-6)', r'Factor the first denominator.'),
 (r'\text{LCD}=x(x-\blk)', r'Use every different factor one time.'),
 (r'\dfrac{7}{x-6}\cdot\dfrac{\blk}{\blk}=\dfrac{\blk}{x(x-6)}', r'The second is missing $x$. The first is ready.'),
 (r'x\neq 0,\; x\neq\blk', r'The LCD can never be 0.')], ['$x$','$6$','$x$','$x$','$7x$','$6$'])
def lc(k,q,a): k('Find the LCD of '+' and '.join(f'${g}$' for g in q)+'.',f'${a}$',lcd([re.match(r'\\dfrac\{.*?\}\{(.*)\}$',g)[1] for g in q],a))
lc(P,[r'\dfrac{1}{9}',r'\dfrac{1}{15}'],'45')
lc(P,[r'\dfrac{2}{x^4}',r'\dfrac{3}{x^2}'],'x^4')
lc(P,[r'\dfrac{1}{8x}',r'\dfrac{1}{20x}'],'40x')
lc(P,[r'\dfrac{5}{9a^2b}',r'\dfrac{2}{12ab^3}'],'36a^2b^3')
lc(P,[r'\dfrac{1}{x+7}',r'\dfrac{1}{x-4}'],'(x+7)(x-4)')
lc(P,[r'\dfrac{1}{x^2-49}',r'\dfrac{1}{x-7}'],'(x-7)(x+7)')
lc(P,[r'\dfrac{1}{x^2+6x+8}',r'\dfrac{1}{x^2+8x+16}'],'(x+2)(x+4)^2')
lc(P,[r'\dfrac{1}{3x-3}',r'\dfrac{1}{x^2-1}'],'3(x-1)(x+1)')
P(r'Rewrite with the LCD. State the excluded values.\par\vspace{4pt}\hspace*{1.9em}$\dfrac{3}{4x}$ and $\dfrac{1}{6x^2}$',r'$\dfrac{9x}{12x^2}$ and $\dfrac{2}{12x^2}$, $x\neq 0$',lcd(['4x','6x^2'],'12x^2') and same(r'\dfrac{3}{4x}',r'\dfrac{9x}{12x^2}') and same(r'\dfrac{1}{6x^2}',r'\dfrac{2}{12x^2}'))
P(r'Rewrite with the LCD. State the excluded values.\par\vspace{4pt}\hspace*{1.9em}$\dfrac{2}{x+5}$ and $\dfrac{4}{x^2+5x}$',r'$\dfrac{2x}{x(x+5)}$ and $\dfrac{4}{x(x+5)}$, $x\neq 0,\,-5$',lcd(['x+5','x^2+5x'],'x(x+5)') and same(r'\dfrac{2}{x+5}',r'\dfrac{2x}{x(x+5)}') and same(r'\dfrac{4}{x^2+5x}',r'\dfrac{4}{x(x+5)}'))
M(r'Tom says the LCD of $\dfrac{1}{x^2-4}$ and $\dfrac{1}{x+2}$ is $(x^2-4)(x+2)$. What went wrong? Write the correct answer.', r'$x^2-4=(x-2)(x+2)$ already has the factor $x+2$. Use it one time. LCD $=(x-2)(x+2)$', lcd(['x^2-4','x+2'],'(x-2)(x+2)'))
W(r'One warning light flashes every 8 seconds. Another flashes every 14 seconds. They flash together now. In how many seconds do they next flash together?', '56 seconds', math.lcm(8,14)==56)
W(r'To find how a lens bends light, you add $\dfrac{1}{x}$ and $\dfrac{1}{x+10}$. Rewrite both fractions with their LCD.', r'$\dfrac{x+10}{x(x+10)}$ and $\dfrac{x}{x(x+10)}$', same(r'\dfrac{1}{x}',r'\dfrac{x+10}{x(x+10)}') and same(r'\dfrac{1}{x+10}',r'\dfrac{x}{x(x+10)}') and lcd(['x','x+10'],'x(x+10)'))
lc(X,[r'\dfrac{1}{6x^2}',r'\dfrac{1}{9x}'],'18x^2')
lc(X,[r'\dfrac{1}{x-8}',r'\dfrac{1}{x+1}'],'(x-8)(x+1)')
lc(X,[r'\dfrac{1}{x^2-100}',r'\dfrac{1}{x+10}'],'(x-10)(x+10)')

T('07-055',split=3)
R(r'Rewrite each fraction with the LCD. Add or subtract the numerators only. Keep the denominator. Simplify. When you subtract, put parentheses around the whole second numerator.')
F(r'Subtract $\dfrac{5}{x-4}-\dfrac{2}{x+1}$. State the excluded values.', [
 (r'=\dfrac{5(x+\blk)-2(x-\blk)}{(x-4)(x+1)}', r'Multiply each top by its missing factor.'),
 (r'=\dfrac{5x+5-2x+\blk}{(x-4)(x+1)}', r'Distribute. $-2\cdot(-4)$ is positive.'),
 (r'=\dfrac{\blk x+\blk}{(x-4)(x+1)}', r'Combine like terms.'),
 (r'x\neq 4,\; x\neq\blk', r'The denominator can never be 0.')], ['$1$','$4$','$8$','$3$','$13$','$-1$'])
ex(P,'Add. State the excluded values.\\par\\vspace{4pt}\\hspace*{1.9em}',r'\dfrac{7}{x}+\dfrac{2}{x}',r'\dfrac{9}{x}',['0'])
ex(P,'Add. State the excluded values.\\par\\vspace{4pt}\\hspace*{1.9em}',r'\dfrac{3x}{x+2}+\dfrac{6}{x+2}',r'3',['-2'])
ex(P,'Subtract. State the excluded values.\\par\\vspace{4pt}\\hspace*{1.9em}',r'\dfrac{4x+3}{x-5}-\dfrac{x-2}{x-5}',r'\dfrac{3x+5}{x-5}',['5'])
ex(P,'Subtract. State the excluded values.\\par\\vspace{4pt}\\hspace*{1.9em}',r'\dfrac{x^2}{x-7}-\dfrac{49}{x-7}',r'x+7',['7'])
ex(P,'Add. State the excluded values.\\par\\vspace{4pt}\\hspace*{1.9em}',r'\dfrac{3}{x}+\dfrac{8}{x^2}',r'\dfrac{3x+8}{x^2}',['0'])
ex(P,'Subtract. State the excluded values.\\par\\vspace{4pt}\\hspace*{1.9em}',r'\dfrac{5}{4x}-\dfrac{1}{6x^2}',r'\dfrac{15x-2}{12x^2}',['0'])
ex(P,'Add. State the excluded values.\\par\\vspace{4pt}\\hspace*{1.9em}',r'\dfrac{2}{x-5}+\dfrac{3}{x+1}',r'\dfrac{5x-13}{(x-5)(x+1)}',['5','-1'])
ex(P,'Add. State the excluded values.\\par\\vspace{4pt}\\hspace*{1.9em}',r'\dfrac{x}{x^2-16}+\dfrac{1}{x+4}',r'\dfrac{2(x-2)}{(x-4)(x+4)}',['4','-4'])
ex(P,'Add. State the excluded values.\\par\\vspace{4pt}\\hspace*{1.9em}',r'\dfrac{3x}{x-2}+\dfrac{6}{2-x}',r'3',['2'])
ex(P,'Subtract. State the excluded values.\\par\\vspace{4pt}\\hspace*{1.9em}',r'\dfrac{2}{x-3}-\dfrac{12}{x^2-9}',r'\dfrac{2}{x+3}',['3','-3'])
M(r'Fatima wrote $\dfrac{2}{x}+\dfrac{3}{5}=\dfrac{5}{x+5}$. What went wrong? Write the correct answer.', r'Never add the denominators. The LCD is $5x$: $\dfrac{10}{5x}+\dfrac{3x}{5x}=\dfrac{3x+10}{5x}$, $x\neq 0$', same(r'\dfrac{2}{x}+\dfrac{3}{5}',r'\dfrac{3x+10}{5x}'))
W(r'Two resistors of $x$ ohms and $x+6$ ohms are joined in parallel. Then $\dfrac{1}{R}=\dfrac{1}{x}+\dfrac{1}{x+6}$. Write the right side as one fraction. Find $R$ when $x=3$.', r'$\dfrac{2x+6}{x(x+6)}$; $\dfrac{1}{R}=\dfrac{12}{27}$, so $R=2.25$ ohms', same(r'\dfrac{1}{x}+\dfrac{1}{x+6}',r'\dfrac{2x+6}{x(x+6)}') and 1/(Q(1,3)+Q(1,9))==Q(9,4))
W(r'Kenji walks 6 miles at $v$ mph and jogs back at $v+2$ mph. The total time is $\dfrac{6}{v}+\dfrac{6}{v+2}$ hours. Write it as one fraction. Find the time when $v=4$.', r'$\dfrac{12v+12}{v(v+2)}$; 2.5 hours', same(r'\dfrac{6}{v}+\dfrac{6}{v+2}',r'\dfrac{12v+12}{v(v+2)}') and Q(6,4)+Q(6,6)==Q(5,2))
ex(X,'Add',r'\dfrac{1}{x}+\dfrac{4}{3x}',r'\dfrac{7}{3x}',['0'])
ex(X,'Subtract',r'\dfrac{x}{x-6}-\dfrac{6}{x-6}',r'1',['6'])
ex(X,'Add',r'\dfrac{1}{x}+\dfrac{1}{x+2}',r'\dfrac{2x+2}{x(x+2)}',['0','-2'])

T('07-056',split=3)
R(r'The large bar means divide. One fraction over one fraction: multiply by the reciprocal of the bottom. A sum or difference inside: multiply the top and the bottom by the LCD of all the small fractions.')
F(r'Simplify $\dfrac{\;1+\dfrac{4}{x}\;}{1-\dfrac{16}{x^2}}$. State the excluded values.', [
 (r'\text{LCD}=\blk', r'Look at every small denominator.'),
 (r'=\dfrac{x^2+\blk}{x^2-\blk}', r'Multiply every term by the LCD.'),
 (r'=\dfrac{x(x+4)}{(x-4)(x+4)}=\dfrac{x}{x-\blk}', r'Factor. Cancel.'),
 (r'x\neq 0,\; x\neq\blk,\; x\neq\blk', r'No denominator can be 0.')], ['$x^2$','$4x$','$16$','$4$','$4$','$-4$'])
ex(P,'Simplify. State the excluded values.\\par\\vspace{4pt}\\hspace*{1.9em}',r'\dfrac{\;\dfrac{x}{5}\;}{\dfrac{x}{20}}',r'4',['0'])
P(r'Simplify. State the excluded values.\par\vspace{4pt}\hspace*{1.9em}$\dfrac{\;\dfrac{7}{a}\;}{\dfrac{14}{b}}$.',r'$\dfrac{b}{2a}$, $a\neq 0$, $b\neq 0$',same(r'\dfrac{\dfrac{7}{a}}{\dfrac{14}{b}}',r'\dfrac{b}{2a}'))
e(P,'Simplify',r'\dfrac{\;\dfrac{5}{6}\;}{10}',r'\dfrac{1}{12}')
ex(P,'Simplify. State the excluded values.\\par\\vspace{4pt}\\hspace*{1.9em}',r'\dfrac{\;\dfrac{x^2-1}{4x}\;}{\dfrac{x+1}{8}}',r'\dfrac{2(x-1)}{x}',['0','-1'])
e(P,'Simplify',r'\dfrac{\;\dfrac{1}{2}+\dfrac{2}{5}\;}{\dfrac{3}{10}}',r'3')
e(P,'Simplify',r'\dfrac{\;3-\dfrac{1}{2}\;}{5}',r'\dfrac{1}{2}')
ex(P,'Simplify. State the excluded values.\\par\\vspace{4pt}\\hspace*{1.9em}',r'\dfrac{\;\dfrac{5}{x}-\dfrac{1}{2x}\;}{\dfrac{3}{4x}}',r'6',['0'])
ex(P,'Simplify. State the excluded values.\\par\\vspace{4pt}\\hspace*{1.9em}',r'\dfrac{\;1-\dfrac{25}{x^2}\;}{1-\dfrac{5}{x}}',r'\dfrac{x+5}{x}',['0','5'])
P(r'Simplify. State the excluded values.\par\vspace{4pt}\hspace*{1.9em}$\dfrac{\;\dfrac{2}{a}+\dfrac{2}{b}\;}{\dfrac{1}{ab}}$.',r'$2a+2b$, $a\neq 0$, $b\neq 0$',same(r'\dfrac{\dfrac{2}{a}+\dfrac{2}{b}}{\dfrac{1}{ab}}','2a+2b'))
ex(P,'Simplify. State the excluded values.\\par\\vspace{4pt}\\hspace*{1.9em}',r'\dfrac{\;\dfrac{1}{x+3}-\dfrac{1}{3}\;}{x}',r'-\dfrac{1}{3(x+3)}',['0','-3'])
M(r'Diego simplified $\dfrac{\;\dfrac{3}{x}\;}{\dfrac{6}{x}}$ and got $\dfrac{18}{x^2}$. What went wrong? Write the correct answer.', r'Diego multiplied the fractions. The bar means divide: $\dfrac{3}{x}\cdot\dfrac{x}{6}=\dfrac{1}{2}$, $x\neq 0$', same(r'\dfrac{\dfrac{3}{x}}{\dfrac{6}{x}}',r'\dfrac{1}{2}'))
W(r'A driver goes to work at 40 mph and back on the same road at 60 mph. The average speed is $\dfrac{2}{\frac{1}{40}+\frac{1}{60}}$. Find it.', '48 mph', 2/(Q(1,40)+Q(1,60))==48)
W(r'Two resistors in parallel have total $\dfrac{1}{\frac{1}{x}+\frac{1}{y}}$ ohms. Simplify. Find the total for $x=6$ and $y=12$.', r'$\dfrac{xy}{x+y}$; 4 ohms', same(r'\dfrac{1}{\frac{1}{x}+\frac{1}{y}}',r'\dfrac{xy}{x+y}') and Q(72,18)==4)
ex(X,'Simplify',r'\dfrac{\dfrac{x}{4}}{\dfrac{x}{6}}',r'\dfrac{3}{2}',['0'])
e(X,'Simplify',r'\dfrac{2+\dfrac{1}{3}}{7}',r'\dfrac{1}{3}')
ex(X,'Simplify',r'\dfrac{1-\dfrac{1}{x}}{\dfrac{1}{x}}',r'x-1',['0'])

T('07-057',split=3)
R(r'Cross multiply: if $\dfrac{a}{b}=\dfrac{c}{d}$, then $ad=bc$. Then solve. If you get $x^2$, move everything to one side and factor. The variable can never make a denominator 0.')
F(r'Solve $\dfrac{x+1}{4}=\dfrac{6}{x-1}$, \; $x\neq 1$.', [
 (r'(x+1)(x-1)=\blk', r'Cross multiply.'),
 (r'x^2-\blk=0', r'Expand. Move everything to one side.'),
 (r'(x-\blk)(x+\blk)=0', r'Factor.'),
 (r'x=\blk\text{ or }x=\blk', r'Neither is 1, so both are allowed.')], ['$24$','$25$','$5$','$5$','$5$','$-5$'])
so(P,'',r'\dfrac{x}{4}=\dfrac{15}{10}',['6'])
so(P,'',r'\dfrac{8}{3}=\dfrac{40}{x}',['15'])
so(P,'',r'\dfrac{x-5}{6}=\dfrac{4}{3}',['13'])
so(P,'',r'\dfrac{x}{7}=\dfrac{x+6}{9}',['21'])
so(P,'',r'\dfrac{x+8}{5}=\dfrac{x-2}{3}',['17'])
so(P,'',r'\dfrac{7}{x+3}=\dfrac{4}{x-3}',['11'])
so(P,'',r'\dfrac{x-4}{x+1}=\dfrac{2}{3}',['14'])
so(P,'',r'\dfrac{4}{x}=\dfrac{x}{25}',['10','-10'])
so(P,'',r'\dfrac{x}{7}=\dfrac{4}{x-3}',['7','-4'])
so(P,'',r'\dfrac{x+4}{3}=\dfrac{8}{x+2}',['2','-8'])
M(r'Chloe solved $\dfrac{x}{3}=\dfrac{5}{6}$ by writing $5x=18$. What went wrong? Write the correct answer.', r'Chloe did not multiply across the equal sign. $6\cdot x=3\cdot 5$, so $x=\dfrac{5}{2}$', match(roots(r'\dfrac{x}{3}=\dfrac{5}{6}'),[2.5]))
W(r'On a map, 3 cm stands for 45 km. Two towns are 8 cm apart on the map. How far apart are they?', '120 km', Q(45,3)*8==120)
W(r'A liquid medicine has 250 mg in every 5 mL. A nurse needs 400 mg. How many mL is that?', '8 mL', Q(5,250)*400==8)
so(X,'',r'\dfrac{x}{9}=\dfrac{10}{15}',['6'])
so(X,'',r'\dfrac{x+2}{5}=\dfrac{8}{4}',['8'])
so(X,'',r'\dfrac{3}{x}=\dfrac{x}{12}',['6','-6'])

T('07-058',split=3)
R(r'Write the excluded values. Multiply \textbf{every} term by the LCD. Solve. Throw out any answer that is an excluded value.')
F(r'Solve $\dfrac{5}{x}+\dfrac{1}{4}=\dfrac{3}{2}$.', [
 (r'x\neq\blk,\quad \text{LCD}=4x', r'Excluded value. LCD of $x$, 4 and 2.'),
 (r'20+\blk=\blk', r'Multiply every term by $4x$.'),
 (r'20=\blk\;\longrightarrow\; x=\blk', r'Subtract $x$. Divide by 5.'),
 (r'\tfrac{5}{4}+\tfrac{1}{4}=\tfrac{6}{4}=\blk', r'Check in the original equation.')], ['$0$','$x$','$6x$','$5x$','$4$',r'$\frac{3}{2}$'])
so(P,'',r'\dfrac{20}{x}=5',['4'])
so(P,'',r'\dfrac{x+3}{4}=2',['5'])
so(P,'',r'\dfrac{2}{x}+\dfrac{1}{5}=\dfrac{3}{5}',['5'])
so(P,'',r'\dfrac{7}{x}-\dfrac{1}{3}=\dfrac{5}{3x}',['16'])
so(P,'',r'x+\dfrac{12}{x}=7',['3','4'])
so(P,'',r'x-\dfrac{14}{x}=5',['7','-2'])
so(P,'',r'\dfrac{2}{x-1}+\dfrac{3}{x+1}=\dfrac{9}{x^2-1}',['2'])
so(P,'Solve. Check for extraneous solutions.\\par\\vspace{4pt}\\hspace*{1.9em}',r'\dfrac{x}{x-7}=\dfrac{7}{x-7}+2',[],ans='$x=7$ is extraneous; no solution')
so(P,'Solve. Check for extraneous solutions.\\par\\vspace{4pt}\\hspace*{1.9em}',r'\dfrac{x^2}{x+2}=\dfrac{4}{x+2}',['2'],note=' ($x=-2$ is extraneous)')
so(P,'Solve. Check for extraneous solutions.\\par\\vspace{4pt}\\hspace*{1.9em}',r'\dfrac{x}{x+4}+\dfrac{1}{x-4}=\dfrac{8}{x^2-16}',['-1'],note=' ($x=4$ is extraneous)')
M(r'Ben solved $\dfrac{x^2}{x-3}=\dfrac{9}{x-3}$ and wrote $x=3$ or $x=-3$. What went wrong? Write the correct answer.', r'3 makes the denominator 0, so it is extraneous. $x=-3$', match(roots(r'\dfrac{x^2}{x-3}=\dfrac{9}{x-3}'),[-3]))
W(r'One printer prints a school newspaper in 9 minutes. Another takes 18 minutes. Solve $\dfrac{1}{9}+\dfrac{1}{18}=\dfrac{1}{x}$ to find how long they take together.', '6 minutes', Q(1,9)+Q(1,18)==Q(1,6))
W(r'Maya has made 12 of 20 free throws. Maya makes the next $x$ free throws in a row and reaches 75 percent. Solve $\dfrac{12+x}{20+x}=\dfrac{3}{4}$.', r'$x=12$ free throws', Q(12+12,20+12)==Q(3,4))
so(X,'',r'\dfrac{18}{x}=6',['3'])
so(X,'',r'\dfrac{1}{x}+\dfrac{1}{2}=\dfrac{5}{6}',['3'])
so(X,'',r'x+\dfrac{10}{x}=7',['2','5'])

T('07-059',split=3)
R(r'Multiply by conversion factors. Place each factor so the unit you do \emph{not} want is on opposite sides of the bar and cancels. A square unit needs the factor squared.')
F(r'Convert 108 kilometers per hour to meters per second.', [
 (r'\dfrac{108\text{ km}}{1\text{ h}}\cdot\dfrac{\blk\text{ m}}{1\text{ km}}\cdot\dfrac{1\text{ h}}{\blk\text{ s}}', r'One factor for km. One factor for h.'),
 (r'=\dfrac{108\cdot 1{,}000}{3{,}600}\,\dfrac{\blk}{\blk}', r'km and h cancel. Which units are left?'),
 (r'=\blk\text{ m/s}', r'Divide: $108{,}000\div 3{,}600$.')], ['1,000','3,600','m','s','30'])
P(r'Convert 132 inches to feet.','11 ft',Q(132,12)==11)
P(r'Convert 3,400 g to kilograms.','3.4 kg',Q(3400,1000)==Q('3.4'))
P(r'Convert 2.5 days to hours.','60 h',Q('2.5')*24==60)
P(r'Convert 3 miles to feet.','15,840 ft',3*5280==15840)
P(r'Convert 1.2 km to centimeters.','120,000 cm',Q('1.2')*1000*100==120000)
P(r'Convert 36 km/h to meters per second.','10 m/s',Q(36*1000,3600)==10)
P(r'Convert 45 miles per hour to feet per second.','66 ft/s',Q(45*5280,3600)==66)
P(r'A pump moves 20 gallons per minute. How many quarts does it move in 3 hours?','14,400 qt',20*4*60*3==14400)
P(r'Convert $4\text{ yd}^2$ to square feet.',r'36 ft$^2$',4*3**2==36)
P(r'Convert $70{,}000\text{ cm}^2$ to square meters.',r'7 m$^2$',Q(70000,100**2)==7)
M(r'To change 300 minutes to hours, Kwame wrote $300\cdot 60=18{,}000$ hours. What went wrong? Write the correct answer.', r'The minutes do not cancel. Put 60 min on the bottom: $300\text{ min}\cdot\dfrac{1\text{ h}}{60\text{ min}}=5$ hours', Q(300,60)==5)
W(r'A patient gets 125 mL of fluid every hour. How many liters is that in one day?', '3 L', Q(125*24,1000)==3)
W(r'Sound travels about 343 meters per second in air. How many kilometers per hour is that?', '1,234.8 km/h', Q(343*3600,1000)==Q('1234.8'))
X(r'Convert 6.5 hours to minutes.','390 min',Q('6.5')*60==390)
X(r'Convert 20 m/s to kilometers per hour.','72 km/h',Q(20*3600,1000)==72)
X(r'Convert $2\text{ m}^2$ to square centimeters.',r'20,000 cm$^2$',2*100**2==20000)
