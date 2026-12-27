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

T('06-045',split=3)
R(r'Write the GCF in front. Divide each term by the GCF to get what goes inside the parentheses. If the first term is negative, factor out a negative GCF.')
F(r'Factor out the GCF: \; $16x^4-24x^3+8x^2$', [
 (r'\text{GCF}=\blk x^{\,\blk}\,', r'Largest number, lowest power of $x$.'),
 (r'=8x^2(\blk x^2-\blk x+\blk)', r'Divide each term by $8x^2$.'),
 (r'16x^4-\blk+8x^2', r'Check: multiply back.')], ['$8$','$2$','$2$','$3$','$1$','$24x^3$'])
def g(k,p,q,a): k(f'Find the GCF of ${p}$ and ${q}$.',f'${a}$',sp.expand(sp.gcd(SY(p),SY(q))-SY(a))==0)
g(P,'20x^5','30x^3','10x^3')
g(P,'14a^3b^2','21ab^4','7ab^2')
f(P,'Factor out the GCF:','12x+30','6(2x+5)')
f(P,'Factor out the GCF:','9x^2+6x','3x(3x+2)')
f(P,'Factor out the GCF:','20y^5-4y^3','4y^3(5y^2-1)')
e(P,'Factor out the GCF:','6x^3+15x^2-24x','3x(2x^2+5x-8)',ok=sp.gcd_list([6,15,24])==3)
f(P,'Factor out the GCF:','18a^3b^2-27a^2b^3+9a^2b^2','9a^2b^2(2a-3b+1)')
f(P,'Factor out the GCF:','-7x^2+28x','-7x(x-4)')
f(P,'Factor out the GCF:','5x(x-6)+2(x-6)','(x-6)(5x+2)')
f(P,'Factor out the GCF:','4y^2(y-7)+(y-7)','(y-7)(4y^2+1)')
M(r'Grace factored $12x^3+4x^2$ as $4x^2(3x)$. What went wrong? Write the correct answer.', r'$4x^2\div 4x^2=1$, so 1 must be written inside. $4x^2(3x+1)$', same('12x^3+4x^2','4x^2(3x+1)'))
W(r'A ball kicked up is $40t-5t^2$ meters high after $t$ seconds. Factor out the GCF. Use the factors to find the height after 2 seconds.', r'$5t(8-t)$; $5(2)(6)=60$ m', same('40t-5t^2','5t(8-t)') and 40*2-5*4==60)
W(r'The metal in a can has area $2\pi r^2+2\pi rh$. Factor out the GCF. Find the area for $r=3$ cm and $h=7$ cm. Leave $\pi$ in the answer.', r'$2\pi r(r+h)$; $60\pi$ cm$^2$', same(r'2\pi r^2+2\pi rh',r'2\pi r(r+h)') and 2*9+2*3*7==60)
f(X,'Factor out the GCF:','15x^3+20x^2','5x^2(3x+4)')
f(X,'Factor out the GCF:','-3x^2+12x','-3x(x-4)')
f(X,'Factor out the GCF:','7x(x+2)-5(x+2)','(x+2)(7x-5)')

T('06-046',split=3)
R(r'Group the four terms in pairs. Factor the GCF out of each pair. The two binomials must match. Factor out that binomial. If the third term is negative, factor out a negative number.')
F(r'Factor $3x^3-12x^2-2x+8$.', [
 (r'=(3x^3-12x^2)+(\blk+8)', r'Group in pairs. Keep the minus sign.'),
 (r'=3x^2(x-\blk)-\blk(x-4)', r'GCF of each pair. The binomials match.'),
 (r'=(x-\blk)(3x^2-\blk)', r'Factor out the binomial.')], ['$-2x$','$4$','$2$','$4$','$2$'])
f(P,'Factor','x^3+4x^2+3x+12','(x+4)(x^2+3)')
f(P,'Factor','2x^3+10x^2+x+5','(x+5)(2x^2+1)')
f(P,'Factor','5x^3-x^2+15x-3','(5x-1)(x^2+3)')
f(P,'Factor','ab+4a+3b+12','(b+4)(a+3)')
f(P,'Factor','x^3-7x^2-2x+14','(x-7)(x^2-2)')
f(P,'Factor','8xy+4x-6y-3','(2y+1)(4x-3)')
f(P,'Factor completely:','x^3+5x^2-9x-45','(x+5)(x-3)(x+3)')
f(P,'Factor completely:','9x^3-18x^2-x+2','(x-2)(3x-1)(3x+1)')
f(P,'Factor completely:','3x^3+3x^2+12x+12','3(x+1)(x^2+4)')
f(P,'Factor completely:','2x^3-8x^2-2x+8','2(x-4)(x-1)(x+1)')
M(r'To factor $x^3+2x^2-5x-10$, Mateo wrote $x^2(x+2)-5(x-2)$. What went wrong? Write the correct answer.', r'$-5$ times $+2$ is $-10$, so the second pair is $-5(x+2)$. $(x+2)(x^2-5)$', same('x^3+2x^2-5x-10','(x+2)(x^2-5)'))
W(r'A box has volume $x^3+2x^2+4x+8$ cubic inches. Its height is $x+2$ inches. Factor to find the area of its base.', r'$(x+2)(x^2+4)$; the base is $x^2+4$ in.$^2$', same('x^3+2x^2+4x+8','(x+2)(x^2+4)'))
W(r'A wall has area $xy+5x+2y+10$ square feet. Factor to find its length and its height.', r'$x+2$ ft and $y+5$ ft', same('xy+5x+2y+10','(x+2)(y+5)'))
f(X,'Factor','x^3+6x^2+5x+30','(x+6)(x^2+5)')
f(X,'Factor','ab-2a+7b-14','(b-2)(a+7)')
f(X,'Factor completely:','x^3-x^2-16x+16','(x-1)(x-4)(x+4)')

T('06-047',split=3)
R(r'Find two numbers that \textbf{multiply to give} $a\cdot c$ and \textbf{add to give} $b$. When $a=1$, those numbers go into the two factors. Look for a GCF first.')
F(r'Factor $x^2-4x-21$.', [
 (r'a\cdot c=\blk,\quad b=\blk', r'Read $a$, $b$ and $c$. Here $a=1$.'),
 (r'(\blk)(3)=-21,\quad \blk+3=-4', r'The same number goes in both blanks.'),
 (r'=(x-\blk)(x+\blk)', r'Put the numbers into the factors.')], ['$-21$','$-4$','$-7$','$-7$','$7$','$3$'])
f(P,'Factor','x^2+8x+15','(x+3)(x+5)')
f(P,'Factor','x^2+11x+28','(x+4)(x+7)')
f(P,'Factor','x^2-10x+24','(x-4)(x-6)')
f(P,'Factor','x^2-12x+27','(x-3)(x-9)')
f(P,'Factor','x^2+5x-14','(x+7)(x-2)')
f(P,'Factor','x^2-x-42','(x-7)(x+6)')
P('Factor $x^2+2x+8$, or write \\emph{prime}.','prime (no pair multiplies to 8 and adds to 2)',sp.Poly(x**2+2*x+8).is_irreducible)
f(P,'Factor completely:','3x^2-15x-72','3(x-8)(x+3)')
f(P,'Factor completely:','2x^3+14x^2+20x','2x(x+2)(x+5)')
f(P,'Factor','x^2+3xy-18y^2','(x+6y)(x-3y)')
M(r'Yuki factored $x^2-9x+18$ as $(x-3)(x+6)$. What went wrong? Write the correct answer.', r'$(-3)(6)=-18$, not 18. Both numbers must be negative. $(x-3)(x-6)$', same('x^2-9x+18','(x-3)(x-6)'))
W(r'A vegetable plot has area $x^2+15x+50$ square feet. Factor to find its sides. Then find the sides when $x=20$.', r'$x+5$ ft and $x+10$ ft; 25 ft and 30 ft', same('x^2+15x+50','(x+5)(x+10)') and 25*30==20**2+15*20+50)
W(r'About the year 820, al-Khwarizmi wrote a book in Baghdad that gave algebra its name. One of his problems is $x^2+10x=39$. Factor $x^2+10x-39$.', r'$(x+13)(x-3)$', same('x^2+10x-39','(x+13)(x-3)'))
f(X,'Factor','x^2-7x-18','(x-9)(x+2)')
f(X,'Factor','x^2+14x+45','(x+5)(x+9)')
f(X,'Factor completely:','4x^2-24x+32','4(x-2)(x-4)')

T('06-048',split=3)
R(r'Find two numbers that multiply to give $a\cdot c$ and add to give $b$. Use them to split the middle term. Then factor by grouping.')
F(r'Factor $3x^2-7x-6$.', [
 (r'a\cdot c=\blk,\quad b=-7', r'Multiply $3(-6)$.'),
 (r'(-9)(\blk)=-18,\quad -9+\blk=-7', r'The same number goes in both blanks.'),
 (r'=3x^2-9x+2x-6', r'Split the middle term.'),
 (r'=3x(x-\blk)+\blk(x-3)', r'Group. Factor out each GCF.'),
 (r'=(x-3)(\blk+2)', r'Factor out $(x-3)$.')], ['$-18$','$2$','$2$','$3$','$2$','$3x$'])
f(P,'Factor','2x^2+9x+4','(2x+1)(x+4)')
f(P,'Factor','5x^2+13x+6','(5x+3)(x+2)')
f(P,'Factor','4x^2+12x+5','(2x+1)(2x+5)')
f(P,'Factor','2x^2-11x+15','(2x-5)(x-3)')
f(P,'Factor','6x^2-13x+6','(2x-3)(3x-2)')
f(P,'Factor','3x^2+10x-8','(3x-2)(x+4)')
f(P,'Factor','5x^2-8x-4','(5x+2)(x-2)')
f(P,'Factor','8x^2-2x-3','(4x-3)(2x+1)')
f(P,'Factor completely:','6x^3+14x^2-12x','2x(3x-2)(x+3)')
f(P,'Factor','4x^2+4xy-3y^2','(2x+3y)(2x-y)')
M(r'Elena factored $2x^2+x-6$ as $(2x+3)(x-2)$. What went wrong? Write the correct answer.', r'The signs are switched: $(2x+3)(x-2)$ has middle term $-x$. $(2x-3)(x+2)$', same('2x^2+x-6','(2x-3)(x+2)') and same('(2x+3)(x-2)','2x^2-x-6'))
W(r'A flag has area $2x^2+13x+15$ square inches. Factor to find its sides.', r'$2x+3$ in.\ and $x+5$ in.', same('2x^2+13x+15','(2x+3)(x+5)'))
W(r'A diver is $-5t^2+9t+2$ meters above the water after $t$ seconds. Factor this. Use the factors to find the height after 1 second.', r'$-(5t+1)(t-2)$; $-(6)(-1)=6$ m', same('-5t^2+9t+2','-(5t+1)(t-2)') and -5+9+2==6)
f(X,'Factor','3x^2+8x+4','(3x+2)(x+2)')
f(X,'Factor','2x^2-7x-4','(2x+1)(x-4)')
f(X,'Factor','7x^2-15x+2','(7x-1)(x-2)')

T('06-049',split=3)
R(r'$a^2-b^2=(a-b)(a+b)$ \qquad $a^2\pm 2ab+b^2=(a\pm b)^2$\\[3pt] $a^3+b^3=(a+b)(a^2-ab+b^2)$ \qquad $a^3-b^3=(a-b)(a^2+ab+b^2)$')
F(r'Factor $27x^3+125$.', [
 (r'=(\blk)^3+(\blk)^3', r'Write each term as a cube.'),
 (r'=(3x+5)\left((3x)^2-(3x)(5)+5^2\right)', r'Signs: plus, minus, \blk.'),
 (r'=(3x+5)(\blk x^2-\blk x+\blk)', r'Work out each term.')], ['$3x$','$5$','plus','$9$','$15$','$25$'])
f(P,'Factor','x^2-121','(x-11)(x+11)')
f(P,'Factor','36x^2-49','(6x-7)(6x+7)')
f(P,'Factor','100-9y^2','(10-3y)(10+3y)')
f(P,'Factor','x^2+16x+64','(x+8)^2')
f(P,'Factor','25x^2-20x+4','(5x-2)^2')
f(P,'Factor','9a^2+24ab+16b^2','(3a+4b)^2')
f(P,'Factor','x^3-64','(x-4)(x^2+4x+16)')
f(P,'Factor','8x^3+125','(2x+5)(4x^2-10x+25)')
f(P,'Factor completely:','5x^2-45','5(x-3)(x+3)')
f(P,'Factor completely:','x^4-1','(x-1)(x+1)(x^2+1)')
M(r'Noor factored $x^2+25$ as $(x+5)^2$. What went wrong? Write the correct answer.', r'$(x+5)^2=x^2+10x+25$. A sum of squares is prime, so $x^2+25$ is prime.', sp.Poly(x**2+25).is_irreducible and same('(x+5)^2','x^2+10x+25'))
W(r'A square metal plate has sides $x$ cm long. A square hole with sides 4 cm is cut out. Write the area left in factored form. Find it when $x=16$.', r'$(x-4)(x+4)$; $12\times 20=240$ cm$^2$', same('x^2-4^2','(x-4)(x+4)') and 16**2-4**2==12*20==240)
W(r'One cube has sides $x$ feet long. Another has sides 2 feet long. Write the sum of their volumes. Then factor it.', r'$x^3+8=(x+2)(x^2-2x+4)$ ft$^3$', same('x^3+2^3','(x+2)(x^2-2x+4)'))
f(X,'Factor','81x^2-16','(9x-4)(9x+4)')
f(X,'Factor','x^2-20x+100','(x-10)^2')
f(X,'Factor','x^3+64','(x+4)(x^2-4x+16)')

T('06-050',split=3)
R(r'Move every term to one side so the other side is 0. Factor completely. Set each factor equal to 0 and solve.')
F(r'Solve $3x^2+x=10$.', [
 (r'3x^2+x-\blk=0', r'Get 0 on one side.'),
 (r'(3x-\blk)(x+\blk)=0', r'Multiply to $-30$. Add to 1: $6$ and $-5$.'),
 (r'3x-5=0\text{ or }x+\blk=0', r'Set each factor equal to 0.'),
 (r'x=\blk\text{ or }x=\blk', r'Solve each equation.')], ['$10$','$5$','$2$','$2$',r'$\dfrac{5}{3}$','$-2$'])
so(P,'','(x-6)(x+9)=0',['6','-9'])
so(P,'','x(4x-3)=0',['0',r'\dfrac{3}{4}'])
so(P,'','x^2-2x-24=0',['6','-4'])
so(P,'','x^2+9x+14=0',['-2','-7'])
so(P,'','x^2-14x+49=0',['7'])
so(P,'','5x^2+20x=0',['0','-4'])
so(P,'','x^2=11x',['0','11'])
so(P,'','2x^2+5x=3',[r'\dfrac{1}{2}','-3'])
so(P,'','(x+2)(x-5)=8',['6','-3'])
so(P,'','x^3-2x^2-8x=0',['0','4','-2'])
M(r'Hana solved $x^2=6x$ by dividing both sides by $x$. Hana wrote $x=6$. What went wrong? Write the correct answer.', r'Dividing by $x$ loses the solution 0. $x(x-6)=0$, so $x=0$ or $x=6$', match(roots('x^2=6x'),[0,6]))
W(r'A ball is kicked from the ground. Its height after $t$ seconds is $30t-5t^2$ meters. When is it back on the ground?', r'$5t(6-t)=0$; after 6 seconds', match(roots('30t-5t^2=0','t'),[0,6]))
W(r'Everyone in a room of $n$ people shakes hands once with everyone else. There are $\dfrac{n(n-1)}{2}$ handshakes. How many people make 45 handshakes?', r'$n^2-n-90=(n-10)(n+9)=0$; 10 people', comb(10,2)==45 and match(roots(r'n^2-n-90=0','n'),[10,-9]))
so(X,'','(x+3)(x-8)=0',['-3','8'])
so(X,'','x^2+2x-35=0',['5','-7'])
so(X,'','x^2=15x',['0','15'])

T('06-051',split=3)
R(r'Write an equation. Get 0 on one side. Factor and solve. Reject any solution that does not fit the problem, such as a negative length or a negative time.')
F(r'A rectangle is 6 m longer than it is wide. Its area is 91 m$^2$. Find its dimensions.', [
 (r'w(w+\blk)=91', r'Width times length.'),
 (r'w^2+6w-\blk=0', r'Multiply. Get 0 on one side.'),
 (r'(w+13)(w-\blk)=0', r'Factor.'),
 (r'w=\blk\text{ or }w=7', r'Reject the negative width.'),
 (r'\text{7 m by }\blk\text{ m}', r'Find the length. Check: the area is 91.')], ['$6$','$91$','$7$','$-13$','13'])
P(r'The product of two consecutive positive integers is 90. Find them.','9 and 10',9*10==90)
P(r'The product of two consecutive positive even integers is 80. Find them.','8 and 10',8*10==80)
P(r'The square of a number is 12 more than the number. Find the number. (Two answers.)',r'4 or $-3$',match(roots('n^2=n+12','n'),[4,-3]))
P(r'The square of a number is 21 more than 4 times the number. Find the number. (Two answers.)',r'7 or $-3$',match(roots('n^2=4n+21','n'),[7,-3]))
P(r'A rectangle is 3 cm longer than it is wide. Its area is 70 cm$^2$. Find its dimensions.','7 cm by 10 cm',10-7==3 and 7*10==70)
P(r'The length of a rectangle is 1 m more than twice its width. Its area is 36 m$^2$. Find its dimensions.','4 m by 9 m',2*4+1==9 and 4*9==36)
P(r'The base of a triangle is 2 in.\ longer than its height. The area is 24 in.$^2$. Find the height.','6 in.',Q(1,2)*6*(6+2)==24)
P(r'A kicked ball has height $h=-16t^2+48t$ feet after $t$ seconds. When is it back on the ground?','3 seconds',match(roots('-16t^2+48t=0','t'),[0,3]))
P(r'A stone is dropped. Its height is $h=-16t^2+64$ feet. When does it hit the ground?','2 seconds',match(roots('-16t^2+64=0','t'),[2,-2]))
P(r'A toy rocket has height $h=-5t^2+35t$ meters. When is it 60 m high? (Two answers.)','3 seconds and 4 seconds',match(roots('-5t^2+35t=60','t'),[3,4]))
M(r'The product of two consecutive positive odd integers is 63. Lucas wrote $n(n+1)=63$. What went wrong? Find the integers.', r'Odd integers are 2 apart: $n(n+2)=63$. The integers are 7 and 9.', 7*9==63 and match(roots('n(n+2)=63','n'),[7,-9]))
W(r'An 8 ft by 10 ft garden has a path of width $x$ all around it. Garden and path together cover 168 ft$^2$. How wide is the path?\par\vspace{3pt}\centering\begin{tikzpicture}[scale=.16,font=\scriptsize]\fill[black!15] (0,0) rectangle (14,12);\draw[thick] (0,0) rectangle (14,12);\draw[thick,fill=white] (2,2) rectangle (12,10);\node at (7,3.4){10 ft};\node at (4.4,6.4){8 ft};\draw[<->] (12,6)--(14,6);\node[right] at (14,6){$x$};\end{tikzpicture}', r'$(8+2x)(10+2x)=168$; 2 ft', match(roots('(8+2x)(10+2x)=168'),[2,-11]))
W(r'A square of side $x$ in.\ is cut from each corner of a 10 in.\ by 14 in.\ metal sheet. The sides are folded up to make a tray. The bottom has area 60 in.$^2$. Find $x$.', r'$(10-2x)(14-2x)=60$; 2 in.\ (10 is too large)', match(roots('(10-2x)(14-2x)=60'),[2,10]))
X(r'The product of two consecutive positive integers is 110. Find them.','10 and 11',10*11==110)
X(r'Find the positive number $n$ with $n^2=3n+28$.',r'$7$',match(roots('n^2=3n+28','n'),[7,-4]))
X(r'A rectangle is $w$ by $w+2$. Its area is 48. Find $w$.',r'$6$',match(roots('w(w+2)=48','w'),[6,-8]))
