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
def isv(q,h,k,up=True):
    """(h,k) is the vertex of y=q: the curve is the same on both sides of h and opens the right way"""
    v=lambda u: V(q,x=u)
    return close(v(h),k) and all(close(v(h+j),v(h-j)) and ((v(h+j)-k).real>0)==up for j in (1,2.5,4))
def rts(q,*s,var='x'): return match(roots(q,var),list(s))

T('09-069',split=3)
R(r'Get the radical alone. Raise both sides to the power of the index. Solve. Check every answer in the \textbf{original} equation. Squaring can give an extraneous solution.')
F(r'Solve $\sqrt{x+13}=x-7$.', [
 (r'x+13=x^2-\blk x+49', r'Square both sides. $(x-7)^2=(x-7)(x-7)$'),
 (r'0=x^2-15x+\blk', r'Get 0 on one side.'),
 (r'0=(x-\blk)(x-12)', r'Factor.'),
 (r'x=3:\ \sqrt{16}\neq\blk\quad x=12:\ \sqrt{25}=\blk', r'Check both in the original equation.'),
 (r'x=\blk', r'3 is extraneous.')], ['$14$','$36$','$3$','$-4$','$5$','$12$'])
so(P,'',r'\sqrt{x}=9',['81'])
so(P,'',r'\sqrt{x-6}=4',['22'])
so(P,'',r'\sqrt{5x}=10',['20'])
so(P,'',r'\sqrt{4x+1}=7',['12'])
so(P,'',r'\sqrt{x}+6=2',[])
so(P,'',r'2\sqrt{x-3}=10',['28'])
so(P,'',r'\sqrt{x+10}=x-2',['6'],note=r' ($-1$ is extraneous)')
so(P,'',r'\sqrt{4x+21}=x',['7'],note=r' ($-3$ is extraneous)')
P(r'Solve $\sqrt[3]{x+1}=-2$.',r'$x=-9$',same(r'\sqrt[3]{-9+1}','-2'))
so(P,'',r'\sqrt{x+24}-\sqrt{x}=2',['25'])
M(r'Ella solved $\sqrt{x+2}=x$ and wrote $x=2$ or $x=-1$. What went wrong? Write the correct answer.', r'Ella did not check. For $-1$: $\sqrt{1}=1$, not $-1$. Only $x=2$', rts(r'\sqrt{x+2}=x',2))
W(r'A pendulum $L$ meters long takes about $2\sqrt{L}$ seconds to swing over and back. How long is a pendulum that takes 3 seconds?', r'$2\sqrt{L}=3$; $L=2.25$ m', 2*sqrt(2.25)==3)
W(r'On a dry road, a car that slides $d$ feet to a stop was going about $\sqrt{21d}$ mph. A car was going 42 mph. How far did it slide?', r'$21d=1{,}764$; 84 ft', 21*84==42**2)
so(X,'',r'\sqrt{x-5}=3',['14'])
X(r'Solve $\sqrt[3]{x}=-4$.',r'$x=-64$',(-4)**3==-64)
so(X,'',r'\sqrt{2x+3}=x',['3'])

T('09-070',split=3)
R(r'Get the square alone. Take the square root of both sides. Write $\pm$. For a square equal to a negative number, use $i$. A cube has only one real root, so no $\pm$.')
F(r'Solve $2(x-3)^2-50=0$.', [
 (r'2(x-3)^2=\blk', r'Add 50 to both sides.'),
 (r'(x-3)^2=\blk', r'Divide both sides by 2.'),
 (r'x-3=\pm\blk', r'Take the square root. Write $\pm$.'),
 (r'x=\blk\text{ or }x=\blk', r'Add 3: $3+5$ and $3-5$.')], ['$50$','$25$','$5$','$8$','$-2$'])
so(P,'','x^2=100',pm('10'),ans=r'$x=\pm 10$')
so(P,'','x^2=28',pm(r'2\sqrt{7}'),ans=r'$x=\pm 2\sqrt{7}$')
so(P,'','5x^2=45',pm('3'),ans=r'$x=\pm 3$')
so(P,'','x^2+40=4',pm('6i'),ans=r'$x=\pm 6i$')
so(P,'','(x+5)^2=36',['1','-11'])
so(P,'','(x-2)^2=13',[r'2+\sqrt{13}',r'2-\sqrt{13}'],ans=r'$x=2\pm\sqrt{13}$')
so(P,'','4(x-1)^2-9=0',[r'\dfrac{5}{2}',r'-\dfrac{1}{2}'])
so(P,'','(x-7)^2+4=0',['7+2i','7-2i'],ans=r'$x=7\pm 2i$')
so(P,'Find the real solution:','2x^3+9=-7',['-2'],real=True)
P(r'Solve $x^{2/3}=4$.',r'$\sqrt[3]{x}=\pm 2$, so $x=\pm 8$',all(close(V(r'\sqrt[3]{x}',x=u)**2,4) for u in (8,-8)))
M(r'To solve $x^2+9=25$, Pablo wrote $x+3=5$, so $x=2$. What went wrong? Write the correct answer.', r'$\sqrt{x^2+9}$ is not $x+3$. Subtract 9 first: $x^2=16$, $x=\pm 4$', rts('x^2+9=25',4,-4))
W(r'A dropped stone falls $d=16t^2$ feet in $t$ seconds. How long does it take to fall 576 feet?', '6 seconds', 16*6**2==576)
W(r'Amara puts \$2,000 in a savings account. The rate $r$ is paid once a year. After 2 years there is \$2,205. Solve $2{,}000(1+r)^2=2{,}205$.', r'$(1+r)^2=1.1025$; $r=0.05=5\%$', 2000*Q('1.05')**2==2205)
so(X,'','3x^2=48',['4','-4'])
so(X,'','(x+1)^2=64',['7','-9'])
so(X,'Find the real solution:','x^3=216',['6'],real=True)

T('09-071',split=3)
R(r'Move the constant to the right. Take half of $b$, then square it. Add that to \textbf{both} sides. Write the left side as a square. Take square roots. If $a\neq 1$, divide by $a$ first.')
F(r'Solve $x^2-8x+5=0$ by completing the square.', [
 (r'x^2-8x=\blk', r'Move the constant to the right.'),
 (r'x^2-8x+\blk=-5+\blk', r'Half of $-8$, squared. Add to both sides.'),
 (r'(x-\blk)^2=11', r'Write the left side as a square.'),
 (r'x=\blk\pm\sqrt{\blk}', r'Take square roots. Add 4.')], ['$-5$','$16$','$16$','$4$','$4$','$11$'])
P(r'What number completes the square? \; $x^2+14x+\underline{\hspace{.4in}}$',r'$49$',same('x^2+14x+49','(x+7)^2'))
P(r'What number completes the square? \; $x^2-9x+\underline{\hspace{.4in}}$',r'$\dfrac{81}{4}$',same(r'x^2-9x+\dfrac{81}{4}',r'(x-\dfrac{9}{2})^2'))
def cs(k,q,s,ans=None): so(k,'Complete the square to solve',q,s,ans=ans)
cs(P,'x^2+10x-11=0',['1','-11'])
cs(P,'x^2-12x+20=0',['10','2'])
cs(P,'x^2-6x-5=0',[r'3+\sqrt{14}',r'3-\sqrt{14}'],r'$x=3\pm\sqrt{14}$')
cs(P,'x^2+8x+10=0',[r'-4+\sqrt{6}',r'-4-\sqrt{6}'],r'$x=-4\pm\sqrt{6}$')
cs(P,'x^2-2x+26=0',['1+5i','1-5i'],r'$x=1\pm 5i$')
cs(P,'2x^2-4x-30=0',['5','-3'])
cs(P,'2x^2+8x+3=0',[r'-2+\dfrac{\sqrt{10}}{2}',r'-2-\dfrac{\sqrt{10}}{2}'],r'$x=-2\pm\dfrac{\sqrt{10}}{2}$')
P(r'Write $y=x^2-10x+28$ in vertex form. What is the vertex?',r'$y=(x-5)^2+3$; $(5,3)$',same('x^2-10x+28','(x-5)^2+3') and isv('x^2-10x+28',5,3))
M(r'To solve $x^2+6x=7$, Nina added 36 to both sides. What went wrong? Write the correct answer.', r'Take half of 6 first, then square: add 9. $(x+3)^2=16$, so $x=1$ or $x=-7$', rts('x^2+6x=7',1,-7) and same('x^2+6x+9','(x+3)^2'))
W(r'A garden is 8 feet longer than it is wide. Its area is 50 ft$^2$. Complete the square to find the exact width. Then round to the nearest tenth.', r'$w=-4+\sqrt{66}$ ft; about 4.1 ft', any(close(g,-4+sqrt(66)) for g in roots('w(w+8)=50','w')) and round(-4+sqrt(66),1)==4.1)
W(r'A drone is $h=t^2-6t+14$ meters high after $t$ seconds. Complete the square. When is it lowest, and how high is it then?', r'$h=(t-3)^2+5$; at 3 seconds, 5 m', same('t^2-6t+14','(t-3)^2+5') and isv('x^2-6x+14',3,5))
X(r'What number completes the square for $x^2-16x$?',r'$64$',same('x^2-16x+64','(x-8)^2'))
X(r'Complete the square to solve $x^2+2x-24=0$.',r'$x=4$ or $x=-6$',rts('x^2+2x-24=0',4,-6))
X(r'Write $y=x^2+6x+4$ in vertex form.',r'$y=(x+3)^2-5$',same('x^2+6x+4','(x+3)^2-5'))

T('09-072',split=3)
R(r'If $ax^2+bx+c=0$, then $x=\dfrac{-b\pm\sqrt{b^2-4ac}}{2a}$. The discriminant is $b^2-4ac$. Positive: two real solutions. Zero: one. Negative: no real solutions.')
F(r'Solve $3x^2-4x-2=0$ with the quadratic formula.', [
 (r'a=3,\quad b=\blk,\quad c=\blk', r'Read $a$, $b$ and $c$ with their signs.'),
 (r'b^2-4ac=16+\blk=\blk', r'Find the discriminant.'),
 (r'x=\dfrac{4\pm\sqrt{40}}{\blk}=\dfrac{4\pm 2\sqrt{10}}{6}', r'$-b$ is 4. The bottom is $2a$.'),
 (r'x=\dfrac{2\pm\sqrt{\blk}}{3}', r'Divide every term by 2.')], ['$-4$','$-2$','$24$','$40$','$6$','$10$'])
P(r'Write $3x^2=7-2x$ in standard form. Give $a$, $b$ and $c$.',r'$3x^2+2x-7=0$; $a=3$, $b=2$, $c=-7$',same('3x^2-(7-2x)','3x^2+2x-7'))
P(r'Find the discriminant of $2x^2-5x+4=0$. How many real solutions are there?',r'$25-32=-7$; none',(-5)**2-4*2*4==-7)
P(r'Find the discriminant of $x^2-10x+25=0$. How many real solutions are there?',r'$100-100=0$; one',(-10)**2-4*25==0)
def qf(k,q,s,ans=None): so(k,'Use the formula to solve',q,s,ans=ans)
qf(P,'x^2-9x+18=0',['6','3'])
qf(P,'2x^2+7x+3=0',[r'-\dfrac{1}{2}','-3'])
qf(P,'x^2+x-3=0',[r'\dfrac{-1+\sqrt{13}}{2}',r'\dfrac{-1-\sqrt{13}}{2}'],r'$x=\dfrac{-1\pm\sqrt{13}}{2}$')
qf(P,'x^2-8x+9=0',[r'4+\sqrt{7}',r'4-\sqrt{7}'],r'$x=4\pm\sqrt{7}$')
qf(P,'9x^2+6x+1=0',[r'-\dfrac{1}{3}'])
qf(P,'x^2-2x+17=0',['1+4i','1-4i'],r'$x=1\pm 4i$')
P(r'For which $k$ does $x^2-10x+k=0$ have exactly one solution?',r'$100-4k=0$; $k=25$',[k for k in range(-99,99) if (-10)**2-4*k==0]==[25])
M(r'To solve $x^2-6x+1=0$, Theo wrote $\dfrac{6\pm\sqrt{32}}{2}=6\pm 2\sqrt{2}$. What went wrong? Write the correct answer.', r'Theo did not divide the 6 by 2. $\dfrac{6\pm 4\sqrt{2}}{2}=3\pm 2\sqrt{2}$', rts('x^2-6x+1=0',3+2*sqrt(2),3-2*sqrt(2)))
W(r'A ball thrown up has height $h=-5t^2+18t+2$ meters after $t$ seconds. When does it hit the ground? Round to the nearest tenth of a second.', '3.7 seconds', [round(g.real,1) for g in roots('-5t^2+18t+2=0','t') if g.real>0]==[3.7])
W(r'The golden ratio is the positive solution of $x^2-x-1=0$. Find the exact value. Then round to three decimal places.', r'$\dfrac{1+\sqrt{5}}{2}$; about 1.618', any(close(g,(1+sqrt(5))/2) for g in roots('x^2-x-1=0')) and round((1+sqrt(5))/2,3)==1.618)
X(r'Use the quadratic formula to solve $2x^2-3x-5=0$.',r'$x=\dfrac{5}{2}$ or $x=-1$',rts('2x^2-3x-5=0',2.5,-1))
X(r'Use the quadratic formula to solve $x^2-4x+2=0$.',r'$x=2\pm\sqrt{2}$',rts('x^2-4x+2=0',2+sqrt(2),2-sqrt(2)))
X(r'Find the discriminant of $3x^2+x+1=0$.',r'$1-12=-11$',1-4*3==-11)

T('09-073',split=3)
R(r'Let $u$ be the repeated part. Write the equation with $u^2$ and $u$. Solve for $u$. Then put the repeated part back and solve for $x$. Check for extraneous solutions.')
F(r'Solve $x^4-11x^2+18=0$.', [
 (r'\text{Let }u=\blk', r'$x^4$ is $u^2$.'),
 (r'u^2-11u+\blk=0', r'Write with $u$.'),
 (r'(u-2)(u-\blk)=0', r'Factor.'),
 (r'x^2=2\text{ or }x^2=\blk', r'Put $x^2$ back.'),
 (r'x=\pm\sqrt{\blk}\text{ or }x=\pm\blk', r'Take square roots. Four solutions.')], ['$x^2$','$18$','$9$','$9$','$2$','$3$'])
so(P,'','x^4-26x^2+25=0',pm('1','5'),ans=r'$x=\pm 1$ or $x=\pm 5$')
so(P,'','x^4-20x^2+64=0',pm('2','4'),ans=r'$x=\pm 2$ or $x=\pm 4$')
so(P,'','x^4-8x^2-9=0',pm('3','i'),ans=r'$x=\pm 3$ or $x=\pm i$')
so(P,'',r'x-9\sqrt{x}+20=0',['16','25'])
so(P,'',r'x+\sqrt{x}-12=0',['9'],note=r' ($\sqrt{x}=-4$ is impossible)')
so(P,'','(x-4)^2-6(x-4)+8=0',['6','8'])
so(P,'','(2x+1)^2-2(2x+1)-35=0',['3','-3'])
P(r'Find the real solutions of $x^{2/3}-x^{1/3}-6=0$.',r'$x=27$ or $x=-8$',rts('u^2-u-6=0',3,-2,var='u') and all(close(V(r'(\sqrt[3]{x})^2-\sqrt[3]{x}-6',x=g),0) for g in (27,-8)))
so(P,'','x^{-2}-7x^{-1}+10=0',[r'\dfrac{1}{2}',r'\dfrac{1}{5}'])
so(P,'Find the real solutions of','x^6-28x^3+27=0',['1','3'],real=True)
M(r'To solve $x^4-5x^2-36=0$, Omar let $u=x^2$ and wrote the answer $9$ or $-4$. What went wrong? Write the correct answer.', r'Those are values of $u$, not $x$. $x^2=9$ or $x^2=-4$, so $x=\pm 3$ or $x=\pm 2i$', rts('x^4-5x^2-36=0',3,-3,2j,-2j))
W(r'A rectangular window has area 12 ft$^2$ and diagonal 5 ft. Its width $w$ satisfies $w^4-25w^2+144=0$. Find its dimensions.', '3 ft by 4 ft', match([g for g in roots('w^4-25w^2+144=0','w') if g.real>0],[3,4]) and 3*4==12 and 9+16==25)
W(r'A number minus 4 times its square root is 21. Find the number.', r'$x-4\sqrt{x}=21$; 49', rts(r'x-4\sqrt{x}=21',49))
so(X,'','x^4-37x^2+36=0',pm('1','6'),ans=r'$x=\pm 1$ or $x=\pm 6$')
so(X,'',r'x-8\sqrt{x}+15=0',['9','25'])
so(X,'','(x+1)^2-9(x+1)+14=0',['1','6'])

T('09-074',split=3)
R(r'Name the width $w$. Write the length with $w$. Set the area equal to the number given. Solve. Reject a negative length. If the perimeter is $P$, the length is $\dfrac{P}{2}-w$.')
F(r'A rectangle has perimeter 36 ft and area 80 ft$^2$. Find its dimensions.', [
 (r'\text{length}=\blk-w', r'Half the perimeter is width plus length.'),
 (r'w(\blk-w)=80', r'Width times length.'),
 (r'w^2-18w+\blk=0', r'Get 0 on one side.'),
 (r'(w-8)(w-\blk)=0', r'Factor.'),
 (r'\text{8 ft by }\blk\text{ ft}', r'Check: perimeter 36, area 80.')], ['$18$','$18$','$80$','$10$','10'])
def re_(w,l,area,**k):
    """rectangle: area right; per = perimeter, more = length minus width, diag = diagonal"""
    return w*l==area and ('per' not in k or 2*(w+l)==k['per']) and ('more' not in k or l-w==k['more']) and ('diag' not in k or w*w+l*l==k['diag']**2)
P(r'A rectangle is 6 m longer than it is wide. Its area is 55 m$^2$. Find its dimensions.','5 m by 11 m',re_(5,11,55,more=6))
P(r'A rectangle is 8 cm longer than it is wide. Its area is 105 cm$^2$. Find its dimensions.','7 cm by 15 cm',re_(7,15,105,more=8))
P(r'The length of a rectangle is 5 times its width. Its area is 180 m$^2$. Find its dimensions.','6 m by 30 m',re_(6,30,180) and 30==5*6)
P(r'The length of a rectangle is 2 ft more than 3 times its width. Its area is 56 ft$^2$. Find its dimensions.','4 ft by 14 ft',re_(4,14,56) and 14==3*4+2)
P(r'A rectangle is 6 in.\ longer than it is wide. Its area is 11 in.$^2$. Find its exact dimensions.',r'$-3+2\sqrt{5}$ in.\ by $3+2\sqrt{5}$ in.',same(r'(-3+2\sqrt{5})(3+2\sqrt{5})','11') and same(r'(3+2\sqrt{5})-(-3+2\sqrt{5})','6'))
P(r'A rectangle has perimeter 32 m and area 60 m$^2$. Find its dimensions.','6 m by 10 m',re_(6,10,60,per=32))
P(r'A rectangle has perimeter 46 ft and area 120 ft$^2$. Find its dimensions.','8 ft by 15 ft',re_(8,15,120,per=46))
P(r'A 5 in.\ by 7 in.\ photo has a frame of equal width all around. Photo and frame together cover 99 in.$^2$. How wide is the frame?','2 in.',rts('(5+2x)(7+2x)=99',2,-8))
P(r'An 8 ft by 11 ft rug lies in a room with a strip of bare floor of equal width all around it. The room has area 154 ft$^2$. How wide is the strip?','1.5 ft',rts('(8+2x)(11+2x)=154',1.5,-11))
P(r'A rectangle is 4 in.\ longer than it is wide. Its diagonal is 20 in. Find its dimensions.','12 in.\\ by 16 in.',re_(12,16,192,more=4,diag=20))
M(r'A rectangle has perimeter 22 cm and area 28 cm$^2$. Rosa wrote $w(22-w)=28$. What went wrong? Find the dimensions.', r'Width plus length is half the perimeter: $w(11-w)=28$. 4 cm by 7 cm', re_(4,7,28,per=22))
W(r'Farid has 40 m of fence for three sides of a pen. A wall is the fourth side. The pen must have area 192 m$^2$. Find both possible sizes.\par\vspace{3pt}\centering\begin{tikzpicture}[scale=.13,font=\scriptsize]\fill[black!30] (-2,12) rectangle (18,13);\draw[thick] (0,12)--(0,0)--(16,0)--(16,12);\node[left] at (0,6){$w$};\node[right] at (16,6){$w$};\node[below] at (8,0){$40-2w$};\node[above] at (8,13){wall};\end{tikzpicture}', r'$w(40-2w)=192$; 8 m by 24 m, or 12 m by 16 m', rts('w(40-2w)=192',8,12,var='w') and 40-16==24 and 40-24==16)
W(r'A TV screen measures 50 inches along its diagonal. It is 10 inches wider than it is high. Find its height and width.', '30 in.\\ high and 40 in.\\ wide', re_(30,40,1200,more=10,diag=50))
X(r'A rectangle is $w$ by $w+7$. Its area is 60. Find $w$.',r'$5$',rts('w(w+7)=60',5,-12,var='w'))
X(r'A rectangle has perimeter 20 and area 24. Find its sides.','4 and 6',re_(4,6,24,per=20))
X(r'A rectangle is $w$ by $4w$. Its area is 100. Find $w$.',r'$5$',5*4*5==100)

T('09-075',split=3)
R(r'A person who does a job in $n$ hours does $\dfrac{1}{n}$ of it each hour. Add the rates. Subtract a rate that works against. The total is $\dfrac{1}{t}$, where $t$ is the time together.')
F(r'Two pumps together fill a tank in 8 h. Alone, the slow pump takes 12 h longer than the fast one. Find each time.', [
 (r'\dfrac{1}{x}+\dfrac{1}{x+12}=\dfrac{1}{\blk}', r'Add the rates.'),
 (r'8(\blk)+8x=x(x+12)', r'Multiply every term by the LCD.'),
 (r'0=x^2-4x-\blk', r'Get 0 on one side.'),
 (r'0=(x-\blk)(x+8)', r'Factor. Reject the negative time.'),
 (r'\text{fast }\blk\text{ h, slow }\blk\text{ h}', r'Add 12 for the slow pump.')], ['$8$','$x+12$','$96$','$12$','12','24'])
def tog(*k): return 1/sum(Q(1,1)/Q(j) for j in k)
P(r'Leila does a job in 7 hours. What part does Leila do in 1 hour? In 3 hours?',r'$\dfrac{1}{7}$; $\dfrac{3}{7}$',3*Q(1,7)==Q(3,7))
P(r'One worker takes 5 h for a job. Another takes 20 h. How long do they take together?','4 h',tog(5,20)==4)
P(r'One worker takes 4 h for a job. Another takes 7 h. How long do they take together?',r'$\dfrac{28}{11}$ h (about 2.5 h)',tog(4,7)==Q(28,11) and round(28/11,1)==2.5)
P(r'Three taps can fill a tub in 10, 15 and 30 minutes. How long do they take together?','5 min',tog(10,15,30)==5)
P(r'Two painters together take 4 h. One alone takes 5 h. How long does the other take alone?','20 h',tog(5,20)==4)
P(r'Two crews together take 6 days. One alone takes 9 days. How long does the other take alone?','18 days',tog(9,18)==6)
P(r'A pipe fills a pool in 8 h. A drain empties it in 24 h. Both are open. How long does the pool take to fill?','12 h',tog(8,-24)==12)
P(r'A tap fills a sink in 12 min. With a leak it takes 20 min. How long would the leak take to empty the full sink?','30 min',tog(12,-30)==20)
P(r'Two people together take 3 h. Alone, one takes 8 h longer than the other. Find each time.','4 h and 12 h',tog(4,12)==3 and 12-4==8)
P(r'Two crews together take 10 days. One alone takes twice as long as the other. Find each time.','15 days and 30 days',tog(15,30)==10)
M(r'One hose fills a pool in 6 h. Another takes 12 h. Jin says together they take the average, 9 h. What went wrong? Write the correct answer.', r'Two hoses must be faster than one. Add the rates: $\dfrac{1}{6}+\dfrac{1}{12}=\dfrac{1}{4}$, so 4 h', tog(6,12)==4)
W(r'Two printers together print a school yearbook in 12 hours. Alone, the new printer is 7 hours faster than the old one. Find each time.', 'new: 21 h; old: 28 h', tog(21,28)==12 and 28-21==7)
W(r'Resistors in parallel follow the same rule: $\dfrac{1}{R}=\dfrac{1}{R_1}+\dfrac{1}{R_2}$. Find $R$ for 20 ohms and 30 ohms.', '12 ohms', tog(20,30)==12)
X(r'One pump takes 6 h. Another takes 30 h. How long do they take together?','5 h',tog(6,30)==5)
X(r'Two people take 2 h together. One takes 10 h alone. Find the other time.','2.5 h',tog(10,Q(5,2))==2)
X(r'A tap fills a tub in 6 min. A drain empties it in 10 min. Both open: how long?','15 min',tog(6,-10)==15)

T('09-076',split=3)
R(r'Write two equations. Solve one for a letter. Substitute into the other to get one quadratic equation. Solve it. Find the partner of each answer. Check both equations.')
F(r'Solve $xy=28$ and $(x+1)(y-1)=24$.', [
 (r'xy-x+y-1=24', r'Multiply out the second equation.'),
 (r'\blk-x+y-1=24\;\longrightarrow\; y=x-\blk', r'Put 28 in place of $xy$.'),
 (r'x(x-3)=28\;\longrightarrow\;(x-7)(x+\blk)=0', r'Substitute. Factor.'),
 (r'x=7,\ y=\blk\text{ or }x=-4,\ y=\blk', r'Find the partner of each answer.')], ['$28$','$3$','$4$','$4$','$-7$'])
def sy2(eqs,sol):
    """sympy solves the pair; sol lists every (x,y)"""
    g=sp.solve([SY(j.split('=')[0])-SY(j.split('=')[1]) for j in eqs],[sp.Symbol('x'),sp.Symbol('y')])
    k=[(complex(p),complex(q)) for p,q in g]; h=[tuple(V(str(u)) for u in s) for s in sol]
    t=lambda A,B: all(any(close(p[0],q[0]) and close(p[1],q[1]) for q in B) for p in A)
    return t(k,h) and t(h,k)
P(r'The sum of two numbers is 14. Their product is 45. Find them.','5 and 9',sy2(['x+y=14','xy=45'],[(5,9),(9,5)]))
P(r'The sum of two numbers is 16. Their product is 48. Find them.','4 and 12',sy2(['x+y=16','xy=48'],[(4,12),(12,4)]))
P(r'The sum of two numbers is 3. Their product is $-40$. Find them.',r'8 and $-5$',sy2(['x+y=3','xy=-40'],[(8,-5),(-5,8)]))
P(r'The sum of two numbers is 10. Their product is 22. Find them.',r'$5+\sqrt{3}$ and $5-\sqrt{3}$',sy2(['x+y=10','xy=22'],[(r'5+\sqrt{3}',r'5-\sqrt{3}'),(r'5-\sqrt{3}',r'5+\sqrt{3}')]))
P(r'Solve $xy=42$ and $x+y=13$.',r'$(6,7)$ or $(7,6)$',sy2(['xy=42','x+y=13'],[(6,7),(7,6)]))
P(r'The difference of two numbers is 4. Their product is 77. Find both pairs.',r'11 and 7, or $-7$ and $-11$',sy2(['x-y=4','xy=77'],[(11,7),(-7,-11)]))
P(r'The difference of two positive numbers is 9. Their product is 52. Find them.','13 and 4',sy2(['x-y=9','xy=52'],[(13,4),(-4,-13)]))
P(r'Multiply out $(x+4)(y-2)$. Then find its value when $xy=30$ and $y=x+1$, $x>0$.',r'$xy-2x+4y-8$; $x=5$, $y=6$, so $36$',same('(x+4)(y-2)','xy-2x+4y-8') and sy2(['xy=30','y=x+1'],[(5,6),(-6,-5)]) and (5+4)*(6-2)==36)
P(r'Solve $xy=45$ and $y=5x$.',r'$(3,15)$ or $(-3,-15)$',sy2(['xy=45','y=5x'],[(3,15),(-3,-15)]))
P(r'Solve $xy=54$ and $(x+1)(y+1)=70$.',r'$(6,9)$ or $(9,6)$',sy2(['xy=54','(x+1)(y+1)=70'],[(6,9),(9,6)]))
M(r'Two numbers have a difference of 2 and a product of 24. Ken says they are 6 and $-4$. What went wrong? Write the correct answers.', r'$6(-4)=-24$ and $6-(-4)=10$. Find the partner with $y=x-2$: 6 and 4, or $-4$ and $-6$', sy2(['x-y=2','xy=24'],[(6,4),(-4,-6)]))
W(r'Clay tablets from ancient Babylon have problems like this one. The length and the width of a field add to 27. The area is 180. Find the length and the width.', '15 and 12', sy2(['x+y=27','xy=180'],[(15,12),(12,15)]))
W(r'A hall has 120 chairs in equal rows. With 2 more rows and 2 fewer chairs in each row, there are still 120 chairs. How many rows are there now, and how many chairs in each?', r'$xy=120$ and $(x+2)(y-2)=120$; 10 rows of 12', sy2(['xy=120','(x+2)(y-2)=120'],[(10,12),(-12,-10)]))
X(r'Two numbers have sum 17 and product 60. Find them.','5 and 12',sy2(['x+y=17','xy=60'],[(5,12),(12,5)]))
X(r'Two numbers have sum $-2$ and product $-48$. Find them.',r'6 and $-8$',sy2(['x+y=-2','xy=-48'],[(6,-8),(-8,6)]))
X(r'Two positive numbers have difference 3 and product 70. Find them.','10 and 7',sy2(['x-y=3','xy=70'],[(10,7),(-7,-10)]))

T('09-077',split=3)
R(r'Revenue is price times number sold. Time is distance divided by speed. With a current or wind, \textbf{add} its speed when it helps and \textbf{subtract} it when it is against you.')
F(r'A shop sells 70 mugs a week at \$10 each. Each \$1 increase loses 5 sales. Which price gives a revenue of \$720?', [
 (r'(10+x)(70-\blk x)=720', r'New price times new number sold.'),
 (r'700+20x-5x^2=\blk', r'Multiply out.'),
 (r'x^2-4x+\blk=0', r'Get 0 on one side. Divide by $-5$.'),
 (r'x=\blk', r'$(x-2)(x-2)=0$'),
 (r'\text{price}=\$\blk', r'Check: \$12 times 60 is \$720.')], ['$5$','$720$','$4$','$2$','12'])
P(r'A shop sells 45 caps at \$12 each. What is the revenue?',r'\$540',45*12==540)
P(r'At a price of $p$ dollars, a shop sells $160-4p$ hats. Write the revenue $R$. Find it when $p=15$.',r'$R=p(160-4p)$; \$1,500',15*(160-60)==1500)
P(r'Revenue is $p(120-4p)$ dollars. Which prices $p$ give \$800?',r'\$10 or \$20',rts('p(120-4p)=800',10,20,var='p'))
P(r'A shop sells 90 candles at \$8 each. Each \$1 increase loses 6 sales. Which prices give a revenue of \$792?',r'\$11 or \$12',rts('(8+x)(90-6x)=792',3,4))
P(r'A shop sells 40 shirts at \$20 each. Each \$1 \emph{decrease} adds 4 sales. Which price gives a revenue of \$900?',r'\$15',rts('(20-x)(40+4x)=900',5))
P(r'A boat goes 14 mph in still water. The current is 4 mph. How long does it take to go 30 miles upstream?',r'$30\div 10=3$ h',Q(30,14-4)==3)
P(r'A boat goes 9 mph in still water. It goes 36 miles upstream and 36 miles back in 9 hours in all. Find the speed of the current.','3 mph',Q(36,6)+Q(36,12)==9 and rts(r'\dfrac{36}{9-c}+\dfrac{36}{9+c}=9',3,-3,var='c'))
P(r'A plane flies 250 mph in still air. It flies 600 miles against the wind and 600 miles back with it in 5 hours in all. Find the speed of the wind.','50 mph',Q(600,200)+Q(600,300)==5)
P(r'The current is 4 km/h. A boat goes 48 km upstream and 48 km back in 5 hours in all. Find its speed in still water.','20 km/h',rts(r'\dfrac{48}{b-4}+\dfrac{48}{b+4}=5',20,-0.8,var='b'))
P(r'A cyclist rides 36 miles. At 3 mph faster, the ride takes 1 hour less. Find the first speed.','9 mph',rts(r'\dfrac{36}{r}-\dfrac{36}{r+3}=1',9,-12,var='r'))
M(r'A boat goes 10 mph in still water. The current is 2 mph. For 24 miles up and 24 miles back, Tara wrote $\frac{24}{10}+\frac{24}{10}=4.8$ h. What went wrong? Write the correct answer.', r'Tara left out the current. $\frac{24}{8}+\frac{24}{12}=3+2=5$ h', Q(24,8)+Q(24,12)==5)
W(r'A food truck sells 120 bowls a day at \$9 each. Each \$1 increase loses 10 sales. Which prices give a revenue of \$1,100?', r'$(9+x)(120-10x)=1{,}100$; \$10 or \$11', rts('(9+x)(120-10x)=1100',1,2))
W(r'A train goes 240 km. If it went 20 km/h faster, the trip would take 1 hour less. How fast does it go?', '60 km/h', rts(r'\dfrac{240}{r}-\dfrac{240}{r+20}=1',60,-80,var='r'))
X(r'Revenue is $p(18-p)$ dollars. Which prices $p$ give \$80?',r'\$8 or \$10',rts('p(18-p)=80',8,10,var='p'))
X(r'A boat goes 12 mph. The current is 3 mph. Find its speed upstream.','9 mph',12-3==9)
X(r'How long does it take to go 30 miles at 12 mph?','2.5 h',Q(30,12)==Q(5,2))

T('09-078',split=3)
R(r'$y=a(x-h)^2+k$ has vertex $(h,k)$. From $y=ax^2+bx+c$, the vertex is at $x=-\dfrac{b}{2a}$. If $a>0$ it opens up. If $a<0$ it opens down. $x$-intercepts: set $y=0$.')
F(r'Find the vertex and the range of $y=2x^2-12x+11$.', [
 (r'x=-\dfrac{-12}{2(\blk)}=\blk', r'Use $x=-\dfrac{b}{2a}$.'),
 (r'y=2(\blk)^2-12(3)+11=\blk', r'Put 3 in for $x$.'),
 (r'\text{vertex }(3,-7);\quad\text{range }y\geq\blk', r'$a>0$, so it opens up.')], ['$2$','$3$','$3$','$-7$','$-7$'])
P(r'Find the vertex of $y=(x+5)^2+2$.',r'$(-5,2)$',isv('(x+5)^2+2',-5,2))
P(r'Find the vertex of $y=-2(x-1)^2+6$. Does it open up or down?',r'$(1,6)$; down',isv('-2(x-1)^2+6',1,6,False))
P(r'Find the axis of symmetry of $y=x^2+10x+1$.',r'$x=-5$',isv('x^2+10x+1',-5,-24))
P(r'Find the $x$-intercepts and the $y$-intercept of $y=x^2-7x+12$.',r'$(3,0)$, $(4,0)$; $(0,12)$',rts('x^2-7x+12=0',3,4) and close(V('x^2-7x+12',x=0),12))
P(r'How many $x$-intercepts does $y=2x^2+3x+4$ have?',r'$9-32=-23$; none',9-32==-23 and all(abs(g.imag)>1e-6 for g in roots('2x^2+3x+4=0')))
P(r'Find the vertex and the range of $y=-x^2+6x-2$.',r'$(3,7)$; $y\leq 7$',isv('-x^2+6x-2',3,7,False))
P(r'A parabola has vertex $(1,-2)$ and passes through $(3,10)$. Write its equation.',r'$y=3(x-1)^2-2$',isv('3(x-1)^2-2',1,-2) and close(V('3(x-1)^2-2',x=3),10))
P(r'A parabola has $x$-intercepts $-3$ and 1 and passes through $(0,6)$. Write its equation.',r'$y=-2(x+3)(x-1)$',all(close(V('-2(x+3)(x-1)',x=p),q) for p,q in ((-3,0),(1,0),(0,6))))
gr=r'\par\vspace{3pt}\centering\grid[.33]{6}'
P(r'Mark the vertex and the $x$-intercepts. Then graph $y=x^2-4x$.'+gr,r'vertex $(2,-4)$; $(0,0)$ and $(4,0)$; opens up',isv('x^2-4x',2,-4) and rts('x^2-4x=0',0,4))
P(r'Mark the vertex and the $x$-intercepts. Then graph $y=-x^2+2x+3$.'+gr,r'vertex $(1,4)$; $(-1,0)$ and $(3,0)$; opens down',isv('-x^2+2x+3',1,4,False) and rts('-x^2+2x+3=0',-1,3))
M(r'Bea says $y=-(x-2)^2+5$ has a minimum of 5. What went wrong? Write the correct answer.', r'$a=-1$ is negative, so the parabola opens down. 5 is the maximum.', isv('-(x-2)^2+5',2,5,False))
W(r'A toy rocket is $h=-16t^2+96t+6$ feet high after $t$ seconds. When is it highest, and how high is it then?', '3 seconds; 150 ft', isv('-16x^2+96x+6',3,150,False))
W(r'Kofi has 60 m of fence for a rectangular garden. The area is $w(30-w)$. Find the greatest area.', r'$w=15$ m; 225 m$^2$', isv('x(30-x)',15,225,False))
X(r'Find the vertex of $y=(x-9)^2-4$.',r'$(9,-4)$',isv('(x-9)^2-4',9,-4))
X(r'Find the axis of symmetry of $y=x^2-8x+3$.',r'$x=4$',isv('x^2-8x+3',4,-13))
X(r'Find the maximum of $y=-x^2+8x$.',r'$16$',isv('-x^2+8x',4,16,False))
