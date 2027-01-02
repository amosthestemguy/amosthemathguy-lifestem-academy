"""New problems for the theme books: Power Practice (end of every chapter) and the Mastery Test.
Every problem is made by a rule and its answer is worked out by code. Most answers are then checked a second way (assert).
python3 themes/fresh.py  runs every maker 200 times and prints three samples of each."""
import random,math,re
from decimal import Decimal as Dec,ROUND_HALF_UP
from fractions import Fraction as Q
import sympy as sp
G={}
def g(*codes):
    def d(f):
        for c in codes: G[c]=f
        return f
    return d
x,y,z,n_,t_,h_=sp.symbols('x y z n t h',real=True)
D=lambda s:f'${s}$'
un=lambda k,w:f'{k} {w}'+('' if k==1 else 's')
def nz(r,a,b): 
    while 1:
        k=r.randint(a,b)
        if k: return k
def cm(k): return f'{k:,}'.replace(',','{,}')
def fr(q):
    q=Q(q)
    if q.denominator==1: return cm(q.numerator)
    return ('-' if q<0 else '')+r'\frac{%d}{%d}'%(abs(q.numerator),q.denominator)
def dec(v,k=2): 
    s=f'{float(v):,.{k}f}'
    if '.' in s: s=s.rstrip('0').rstrip('.')
    return s.replace(',','{,}')
def usd(v): return r'\$'+(cm(int(v)) if abs(v-round(v))<1e-9 else f'{float(v):,.2f}'.replace(',','{,}'))
def term(c,v,first=False):
    """one signed term: coefficient c (Fraction) times the letters v"""
    c=Q(c);s=('-' if c<0 else '') if first else (' - ' if c<0 else ' + ');a=abs(c)
    return s+((fr(a) if a!=1 or not v else '')+v)
def pol(cs,v='x'):
    o='';d=len(cs)-1
    for i,c in enumerate(cs):
        if c: e=d-i;o+=term(c,'' if e==0 else v if e==1 else f'{v}^{{{e}}}',not o)
    return o or '0'
def lin(a,b,v='x'): return pol([a,b],v)
def lc(ts):
    o=''
    for c,v in ts:
        if c:o+=term(c,v,not o)
    return o or '0'
def pw(v,e): return '' if e==0 else v if e==1 else f'{v}^{{{e}}}'
def mul(*ps):
    p=[1]
    for q in ps:
        o=[0]*(len(p)+len(q)-1)
        for i,a in enumerate(p):
            for j,b in enumerate(q): o[i+j]+=a*b
        p=o
    return p
def add(p,q,s=1):
    m=max(len(p),len(q));p=[0]*(m-len(p))+list(p);q=[0]*(m-len(q))+list(q);return [a+s*b for a,b in zip(p,q)]
def roots(rs,v='x'): 
    rs=sorted(set(rs));return D(f'{v}='+fr(rs[0])) + ''.join(' or '+D(f'{v}='+fr(k)) for k in rs[1:])
def surd(n):
    """n = k*k*m, m square-free"""
    k=max(i for i in range(1,int(n**.5)+1) if n%(i*i)==0);return k,n//k**2
def rt(k,m): return cm(k) if m==1 else ('' if k==1 else str(k))+r'\sqrt{%d}'%m
def tex(e): return sp.latex(e,ln_notation=True)
NAMES=['Ada','Musa','Lena','Diego','Mei','Ravi','Sara','Kofi','Emma','Tunde','Yuki','Omar']

# ---------- arithmetic
@g('f00-01')
def _(r): a,b=r.randint(1,9),r.randint(1,9);return f'Write the number: {un(a,"ten")} and {un(b,"one")}.',str(10*a+b)
@g('f00-02')
def _(r): a=[r.randint(1,9),0,r.randint(1,9)];r.random()<.5 and a.__setitem__(1,r.randint(1,9));return f'Write the number: {un(a[0],"hundred")}, {un(a[1],"ten")} and {un(a[2],"one")}.',str(a[0]*100+a[1]*10+a[2])
@g('f00-03')
def _(r): k=r.randint(100,9999);return f'Is {k:,} odd or even?','even' if k%2==0 else 'odd'
@g('f00-04')
def _(r): a,b=r.randint(2,9),r.randint(2,9);return r'Find the missing number: $%d+\square=%d$'%(a,a+b),str(b)
@g('f00-05')
def _(r): a,b=r.randint(3,12),r.randint(3,12);return D(rf'{a}\times{b}'),str(a*b)
@g('f00-06')
def _(r): b=r.randint(3,9);q=r.randint(4,12);k=r.randint(1,b-1);return f'Divide. Give the remainder: ${b*q+k}\\div{b}$',f'{q} remainder {k}'
@g('f01-01')
def _(r):
    ds=r.sample(range(1,10),5);i=r.randrange(4);k=int(''.join(map(str,ds)));return f'What is the value of the {ds[i]} in {k:,}?',f'{ds[i]*10**(4-i):,}'
@g('f01-02')
def _(r):
    a,b=sorted((r.randint(1200,9800),r.randint(1200,9800)),reverse=True);return (D(f'{cm(a)}+{cm(b)}'),D(cm(a+b))) if r.random()<.5 else (D(f'{cm(a)}-{cm(b)}'),D(cm(a-b)))
@g('f01-03')
def _(r):
    a,b=r.randint(23,98),r.randint(12,48);return (D(rf'{a}\times{b}'),D(cm(a*b))) if r.random()<.5 else (D(rf'{cm(a*b)}\div{b}'),str(a))
@g('f01-04')
def _(r):
    while 1:
        k=r.choice([2,2,3,4,6,8,9,12])*r.choice([5,7,9,10,11,14,15,21])*r.choice([1,2,3])
        f=sp.factorint(k)
        if 40<k<500: return f'Write {k} as a product of primes.',D(r'\times'.join(f'{p}^{{{e}}}' if e>1 else str(p) for p,e in f.items()))
@g('f01-05')
def _(r):
    a,b,c,d=r.randint(2,9),r.randint(2,9),r.randint(2,6),r.randint(2,9);k=r.randrange(3)
    if k==0:return D(rf'{a+b*c}-{b}\times{c}+{d}'),str(a+d)
    if k==1:return D(rf'{a}+{b}({c}+{d})'),str(a+b*(c+d))
    return D(rf'{b*c*d}\div{b}+{a}^2'),str(c*d+a*a)
@g('f01-06')
def _(r): a,b=r.randint(12,60),r.randint(12,90);return (f'Solve: $x+{a}={a+b}$',D(f'x={b}')) if r.random()<.5 else (f'Solve: $x-{a}={b}$',D(f'x={a+b}'))
@g('f01-07')
def _(r): a,b=r.randint(3,12),r.randint(4,15);return (f'Solve: ${a}x={a*b}$',D(f'x={b}')) if r.random()<.5 else (rf'Solve: $\dfrac{{x}}{{{a}}}={b}$',D(f'x={a*b}'))
@g('f01-08','a104')
def _(r):
    while 1:
        v=[r.randint(3,30) for _ in range(7)]
        if sum(v)%7==0: s=sorted(v);return 'Find the mean and the median: $'+',\\ '.join(map(str,v))+'$',f'mean {sum(v)//7}, median {s[3]}'
@g('f01-09')
def _(r):
    k=r.randint(1234,98765);p=r.choice([10,100,1000]);
    if k%p==p//2:k+=1
    return f'Round {k:,} to the nearest {p:,}.',f'{(k+p//2)//p*p:,}'
@g('f01-10')
def _(r):
    k=r.choice([r.randint(14,399),r.randint(1400,2026)]);m=k;o=''
    for v,s in [(1000,'M'),(900,'CM'),(500,'D'),(400,'CD'),(100,'C'),(90,'XC'),(50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')]:
        while m>=v:o+=s;m-=v
    return (f'Write {k} in Roman numerals.',o) if r.random()<.5 else (f'What number is {o}?',str(k))
@g('f01-11')
def _(r): k=r.randint(1000,9999);d=r.choice([3,4,6,9]);return f'Is {k:,} divisible by {d}?','yes' if k%d==0 else 'no'
@g('f01-12')
def _(r): k=r.randint(3,12);a,b=r.sample([2,3,4,5,7],2);a*=k;b*=k;return f'Find the GCF and the LCM of {a} and {b}.',f'GCF {math.gcd(a,b)}, LCM {math.lcm(a,b)}'
@g('f01-14')
def _(r):
    k=r.randint(4,20);c=r.randint(3,10);return r.choice([(D(f'{k}^2'),str(k*k)),(D(rf'\sqrt{{{k*k}}}'),str(k)),(D(f'{c}^3'),cm(c**3)),(D(rf'\sqrt[3]{{{c**3}}}'),str(c))])
@g('f02-01')
def _(r): v=r.sample(range(-19,16),4);return 'Write in order, smallest first: $'+',\\ '.join(map(str,v))+'$','$'+',\\ '.join(map(str,sorted(v)))+'$'
def p_(k): return f'({k})' if k<0 else str(k)
@g('f02-02')
def _(r): a,b=nz(r,-30,30),nz(r,-30,-3);return D(f'{a}+({b})'),D(cm(a+b))
@g('f02-03')
def _(r): a,b=nz(r,-25,25),nz(r,-25,25);return D(f'{a}-{p_(b)}'),D(cm(a-b))
@g('f02-04')
def _(r):
    a,b=nz(r,-12,12),nz(r,-12,-2);return (D(f'{p_(a)}({b})'),D(cm(a*b))) if r.random()<.5 else (D(rf'{a*b}\div({b})'),D(str(a)))
@g('f02-05')
def _(r): a,b,c,d=r.randint(2,9),r.randint(2,9),r.randint(2,6),r.randint(2,9);return r.choice([(D(f'-{a}+{b}(-{c})'),D(str(-a-b*c))),(D(f'(-{c})^2-{a}({b}-{b+d})'),D(str(c*c+a*d))),(D(rf'\frac{{-{c*d}-{c*a}}}{{{c}}}'),D(str(-d-a)))])
@g('f02-06','a001')
def _(r):
    a,s=nz(r,-12,-2),nz(r,-15,15);return r.choice([(f'Solve: ${a}x={a*s}$',D(f'x={s}')),(f'Solve: $x{term(-a,"")}={s-a}$',D(f'x={s}')),(rf'Solve: $\dfrac{{x}}{{{a}}}={s}$',D(f'x={a*s}'))])

# ---------- expressions and equations
@g('f03-01')
def _(r):
    a,b,v=r.randint(2,9),r.randint(3,15),r.choice('nxkm');return r.choice([(f'Write as an expression: {b} more than {a} times ${v}$.',D(f'{a}{v}+{b}')),(f'Write as an expression: {b} less than {a} times ${v}$.',D(f'{a}{v}-{b}')),(f'Write as an expression: {a} times the sum of ${v}$ and {b}.',D(f'{a}({v}+{b})'))])
@g('f03-02')
def _(r): a,b,c,k=nz(r,-5,5),nz(r,-6,6),nz(r,-9,9),nz(r,-4,4);return f'Find the value of ${pol([a,b,c])}$ when $x={k}$.',D(str(a*k*k+b*k+c))
@g('f03-03')
def _(r): a,b,c=nz(r,-8,8),nz(r,2,7),nz(r,-9,9);return (f'Simplify ${a if a!=-1 else "-"}({lin(b,c)})$.' if a!=1 else f'Simplify $3({lin(b,c)})$.'),D(lin(a*b,a*c) if a!=1 else lin(3*b,3*c))
@g('f03-04')
def _(r): a,b,c,d=nz(r,-9,9),nz(r,-9,9),nz(r,-9,9),nz(r,-9,9);return f'Simplify ${lc([(a,"x"),(b,"y"),(c,"x"),(d,"y")])}$.',D(lc([(a+c,'x'),(b+d,'y')]))
@g('f03-05','a002')
def _(r): a,b,s=nz(r,-9,9),nz(r,-15,15),nz(r,-9,9);a=a if abs(a)>1 else 4;return f'Solve: ${lin(a,b)}={a*s+b}$',D(f'x={s}')
@g('a003')
def _(r):
    a,b,c,s=r.randint(2,7),nz(r,-6,6),nz(r,-9,9),nz(r,-9,9)
    if a==c:c=-c
    e=a*(s+b)-c*s;assert sp.solve(a*(x+b)-(c*x+e),x)==[s];return f'Solve: ${a}({lin(1,b)})={lin(c,e)}$',D(f'x={s}')
@g('f03-06','a004')
def _(r):
    a,b=r.sample([2,3,4,5,6],2);m=math.lcm(a,b);s=m*nz(r,-4,4);k=s//a+s//b;return rf'Solve: $\dfrac{{x}}{{{a}}}+\dfrac{{x}}{{{b}}}={k}$',D(f'x={s}')
@g('f03-07')
def _(r):
    a,b,k=r.randint(3,9),r.randint(4,20),r.randint(5,14);return r.choice([(f'{a} times a number, plus {b}, is {a*k+b}. Find the number.',str(k)),(f'Two numbers add to {2*k+b}. One is {b} more than the other. Find both.',f'{k} and {k+b}'),(f'{r.choice(NAMES)} pays \\${b} to join a club and \\${a} for each visit. The total is \\${a*k+b}. How many visits?',str(k))])
@g('f03-08','a097')
def _(r): a,d=nz(r,-9,12),nz(r,-7,9);return 'Find a rule for the $n$th term: $'+',\\ '.join(str(a+d*i) for i in range(4))+r',\ \dots$',D(f'a_n={lin(d,a-d,"n")}')
@g('f03-10','a005')
def _(r):
    a,b=r.randint(2,9),r.randint(2,12);return r.choice([(f'Solve for $x$: $y={a}x-{b}$',D(rf'x=\frac{{y+{b}}}{{{a}}}')),(f'Solve for $w$: $P=2w+{a}h$',D(rf'w=\frac{{P-{a}h}}{{2}}')),(rf'Solve for $h$: $V=\dfrac{{bh}}{{{a}}}$',D(rf'h=\frac{{{a}V}}{{b}}')),(rf'Solve for $t$: $d={a}t+{b}k$',D(rf't=\frac{{d-{b}k}}{{{a}}}'))])
@g('f03-11','a025')
def _(r):
    a,b,s=nz(r,-8,8),nz(r,-12,12),nz(r,-7,7);a=a if abs(a)>1 else -3;o=r.choice(['<','>',r'\le',r'\ge']);f={'<':'>','>':'<',r'\le':r'\ge',r'\ge':r'\le'}
    return f'Solve: ${lin(a,b)} {o} {a*s+b}$',D(f'x {o if a>0 else f[o]} {s}')
@g('a006')
def _(r): a,b,k=r.randint(1,4),nz(r,-9,9),r.randint(3,15);s=[Q(k-b,a),Q(-k-b,a)];return f'Solve: $|{lin(a,b)}|={k}$',roots(s)
@g('a026')
def _(r): a,b,l,h=r.randint(2,5),nz(r,-9,9),r.randint(-6,0),r.randint(1,7);return f'Solve: ${a*l+b}<{lin(a,b)}\\le {a*h+b}$',D(rf'{l}<x\le {h}')
@g('a027')
def _(r): b,k=nz(r,-8,8),r.randint(2,9);return (f'Solve: $|{lin(1,b)}|<{k}$',D(f'{-k-b}<x<{k-b}')) if r.random()<.5 else (rf'Solve: $|{lin(1,b)}|\ge {k}$',D(rf'x\le {-k-b}')+' or '+D(rf'x\ge {k-b}'))
@g('f04-08')
def _(r): a,b=r.choice([(2,3),(3,4),(4,5),(5,6),(3,8)]);s=a*r.randint(2,9);k=s//a*b;return rf'Solve: $\dfrac{{{a}}}{{{b}}}x={s}$',D(f'x={k}')
@g('f05-06')
def _(r): a,s=r.randint(12,45),r.randint(3,19);b=r.randint(11,99);return f'Solve: ${a/10}x+{b/10}={dec(Q(a*s+b,10),1)}$',D(f'x={s}')

# ---------- fractions, decimals, percent, ratio
def ff(r,m=9): d=r.randint(3,m);return Q(r.randint(1,d-1),d)
@g('f04-01')
def _(r): f=ff(r);k=r.randint(3,9);return rf'Simplify $\frac{{{f.numerator*k}}}{{{f.denominator*k}}}$.',D(fr(f))
@g('f04-02')
def _(r): a,b=ff(r),ff(r,12);return D(fr(a)+r'\times'+fr(b)),D(fr(a*b))
@g('f04-03')
def _(r): a,b=ff(r),ff(r,12);return D(fr(a)+r'\div'+fr(b)),D(fr(a/b))
@g('f04-04')
def _(r):
    a,b=ff(r),ff(r,12)
    while a.denominator==b.denominator or a==b:b=ff(r,12)
    return (D(fr(a)+'+'+fr(b)),D(fr(a+b))) if r.random()<.5 else (D(fr(max(a,b))+'-'+fr(min(a,b))),D(fr(abs(a-b))))
def mx(q): w=q.numerator//q.denominator;f=q-w;return (str(w) if w else '')+(fr(f) if f else '')
@g('f04-05')
def _(r): a,b=r.randint(1,4)+ff(r,6),r.randint(1,3)+ff(r,6);return D(mx(a)+r'\times '+mx(b)),D(mx(a*b))
@g('f04-06')
def _(r): a,b=r.randint(4,8)+ff(r,8),r.randint(1,3)+ff(r,8);return r.choice([(D(mx(a)+'+'+mx(b)),D(mx(a+b))),(D(mx(a)+'-'+mx(b)),D(mx(a-b)))])
@g('f04-07')
def _(r): a,b,c=ff(r,6),ff(r,6),ff(r,6);return D(fr(a)+'+'+fr(b)+r'\times'+fr(c)),D(fr(a+b*c))
@g('f05-01')
def _(r): v=r.sample([0.3,0.29,0.309,0.32,0.03,0.092,0.4,0.041,0.39,0.299,0.034,0.31],4);return 'Write in order, smallest first: $'+',\\ '.join(map(str,v))+'$','$'+',\\ '.join(map(str,sorted(v)))+'$'
@g('f05-02')
def _(r): a,b=r.randint(1200,9000),r.randint(110,890);return (D(f'{a/100}+{b/10}'),D(dec(Q(a+10*b,100)))) if r.random()<.5 else (D(f'{r.randint(91,150)}'+f'-{a/100}'),None)
@g('f05-03')
def _(r): a,b=r.randint(12,98),r.randint(11,79);return D(rf'{a/10}\times{b/100}'),D(dec(Q(a*b,1000),3))
@g('f05-04')
def _(r): b,q=r.randint(3,24),r.randint(12,95);return D(rf'{dec(Q(b*q,100),2)}\div{b/10}'),D(dec(Q(q,10),1))
@g('f05-05')
def _(r): d=r.choice([4,5,8,20,25,40]);k=r.choice([i for i in range(1,d) if math.gcd(i,d)==1]);q=Q(k,d);return (f'Write ${fr(q)}$ as a decimal.',D(dec(q,3))) if r.random()<.5 else (f'Write {dec(q,3)} as a fraction.',D(fr(q)))
@g('f05-07')
def _(r): k=r.randint(20,220);a=int(k**.5);return (f'Between which two whole numbers is $\\sqrt{{{k}}}$?',f'{a} and {a+1}') if a*a!=k else (D(rf'\sqrt{{{k}}}'),str(a))
TR=[(3,4,5),(5,12,13),(8,15,17),(7,24,25),(20,21,29),(9,40,41)]
@g('f05-08','g085')
def _(r):
    a,b,c=r.choice(TR);k=r.randint(1,4);a,b,c=a*k,b*k,c*k;return r.choice([(f'A right triangle has legs {a} and {b}. Find the hypotenuse.',str(c)),(f'A right triangle has a leg of {a} and a hypotenuse of {c}. Find the other leg.',str(b))])
@g('f05-09')
def _(r): k=r.randint(10000,99999);n=r.choice([1,2,3]);v=Dec(k).scaleb(-3).quantize(Dec(1).scaleb(-n),ROUND_HALF_UP);return f'Round {k/1000} to {n} decimal place'+('s' if n>1 else '')+'.',str(v)
@g('f06-01')
def _(r): a,b=r.sample(range(2,10),2);k=r.randint(3,12);d=math.gcd(a,b);return f'Simplify the ratio {a*k} : {b*k}.',f'{a//d} : {b//d}'
@g('f06-02','a057')
def _(r): a,b=r.sample(range(2,10),2);k=r.randint(3,9);return rf'Solve: $\dfrac{{{a}}}{{{b}}}=\dfrac{{x}}{{{b*k}}}$',D(f'x={a*k}')
@g('f06-06')
def _(r): a,b=r.sample(range(2,8),2);k=r.randint(5,40);return f'Share \\${(a+b)*k} in the ratio {a} : {b}.',f'\\${a*k} and \\${b*k}'
@g('f06-07')
def _(r):
    a,b=r.randint(3,8),r.randint(9,15);c=r.randint(2,6);d=r.choice([(4,6,12),(3,8,6),(5,12,10),(6,10,15),(4,9,12)])
    return (f'{a} notebooks cost \\${a*c}. What do {b} notebooks cost?',f'\\${b*c}') if r.random()<.5 else (f'{d[0]} people finish a job in {d[1]} days. How long would {d[2]} people take at the same speed?',f'{dec(Q(d[0]*d[1],d[2]))} days')
@g('f06-08','a008')
def _(r): v,t=r.choice([48,50,60,64,72,80]),r.choice([Q(3,2),Q(5,2),2,3,Q(7,2),4]);return r.choice([(f'A bus travels {dec(v*t)} km in {dec(t)} hours. Find its average speed.',f'{v} km/h'),(f'How long does it take to drive {dec(v*t)} miles at {v} miles per hour?',f'{dec(t)} hours')])
@g('a007','f06-10')
def _(r):
    a,k,b=r.randint(2,6),r.randint(3,9),r.randint(7,12);c=r.choice([(3,8,6),(4,9,12),(5,12,10),(2,18,9)]);return (f'$y$ varies directly as $x$, and $y={a*k}$ when $x={a}$. Find $y$ when $x={b}$.',D(f'y={b*k}')) if r.random()<.5 else (f'$y$ varies inversely as $x$, and $y={c[1]}$ when $x={c[0]}$. Find $y$ when $x={c[2]}$.',D(f'y={fr(Q(c[0]*c[1],c[2]))}'))
@g('f06-11')
def _(r): k,a,b,c,d=r.randint(2,5),*[r.randint(2,7) for _ in range(4)];return f'$z$ varies jointly as $x$ and $y$, and $z={k*a*b}$ when $x={a}$ and $y={b}$. Find $z$ when $x={c}$ and $y={d}$.',D(f'z={k*c*d}')
@g('f07-01')
def _(r): d=r.choice([4,5,10,20,25,50,8]);k=r.choice([i for i in range(1,d) if math.gcd(i,d)==1]);q=Q(k,d);return (f'Write ${fr(q)}$ as a percent.',dec(q*100,1)+r'\%') if r.random()<.5 else (f'Write {dec(q*100,1)}\\% as a fraction.',D(fr(q)))
@g('f07-02')
def _(r): p,b=r.choice([5,15,20,25,30,40,60,75]),r.randrange(40,600,20);v=Q(p*b,100);return r.choice([(f'What is {p}\\% of {b}?',dec(v)),(f'{dec(v)} is what percent of {b}?',f'{p}\\%'),(f'{dec(v)} is {p}\\% of what number?',str(b))])
@g('f07-03','m04-03')
def _(r): p,b=r.choice([10,15,20,25,30]),r.randrange(20,240,4);return f'A coat costs \\${b}. It is on sale for {p}\\% off. Find the sale price.',usd(Q(b*(100-p),100))
@g('f07-04')
def _(r): p,b=r.choice([5,10,12,20,25,40]),r.randrange(50,900,50);u=r.random()<.5;return f'A number changes from {b} to {dec(Q(b*(100+(p if u else -p)),100))}. Find the percent change.',f'{p}\\% '+('increase' if u else 'decrease')
@g('f07-05')
def _(r): P,R,T=r.randrange(400,5000,100),r.randint(2,9),r.randint(2,6);return f'Find the simple interest on \\${P:,} at {R}\\% a year for {T} years.'.replace(',','{,}',1) if P>999 else f'Find the simple interest on \\${P} at {R}\\% a year for {T} years.',usd(Q(P*R*T,100))
@g('f07-07')
def _(r): b,p,q=r.randrange(100,900,100),r.choice([10,20,25,50]),r.choice([10,20,30]);return f'A price of \\${b} goes up {p}\\%, then down {q}\\%. Find the new price.',usd(Q(b*(100+p)*(100-q),10000))
@g('f07-08','m04-04')
def _(r): c,p=r.randrange(20,400,20),r.choice([10,15,20,25,40]);g_=r.random()<.6;s=Q(c*(100+(p if g_ else -p)),100);return f'A shop buys a bag for {usd(c)} and sells it for {usd(s)}. Find the percent {"profit" if g_ else "loss"}.',f'{p}\\%'
@g('f07-09')
def _(r): b,p=r.randrange(2000,20000,1000),r.choice([10,20,5]);return f'A machine costs {usd(b)}. It loses {p}\\% of its value each year. Find its value after 2 years.',usd(Q(b*(100-p)**2,10000))
@g('m05-02')
def _(r): P,R,T=r.randrange(500,6000,500),r.randint(3,8),r.randint(3,8);return f'Find the amount when {usd(P)} is saved at {R}\\% compounded every year for {T} years.',usd(round(P*(1+R/100)**T,2))
@g('m05-03')
def _(r): P,R,T=r.randrange(500,6000,500),r.randint(2,8),r.randint(2,9);return f'{usd(P)} grows at {R}\\% compounded continuously for {T} years. Find the amount.',usd(round(P*math.exp(R*T/100),2))
@g('m05-05')
def _(r): F,R,T=r.randrange(2000,12000,1000),r.randint(3,8),r.randint(3,9);return f'How much must you save today at {R}\\% compounded every year to have {usd(F)} in {T} years?',usd(round(F/(1+R/100)**T,2))
@g('f05-10','l01-01')
def _(r):
    k=r.randint(2,60);s=int(k**.5)**2==k;d=r.choice([3,7,9,11]);return r.choice([(rf'Is $\sqrt{{{k}}}$ rational or irrational?','rational' if s else 'irrational'),(rf'Is $\dfrac{{{r.randint(1,20)}}}{{{d}}}$ rational or irrational?','rational'),(rf'Is ${r.randint(2,9)}\pi$ rational or irrational?','irrational')])

# ---------- exponents, bases, logarithms
@g('f09-01','a038')
def _(r):
    a,b,m,n=r.randint(2,6),r.randint(2,5),r.randint(3,8),r.randint(2,7);k=r.randrange(4)
    if k==0:return f'Simplify ${a}x^{{{m}}}\\cdot {b}x^{{{n}}}$.',D(f'{a*b}x^{{{m+n}}}')
    if k==1:return rf'Simplify $\dfrac{{{a*b}x^{{{m+n}}}}}{{{b}x^{{{n}}}}}$.',D(f'{a}x^{{{m}}}')
    if k==2:return f'Simplify $({b}x^{{{m}}})^3$.',D(f'{b**3}x^{{{3*m}}}')
    return f'Simplify $(x^{{{m}}}y^{{{n}}})^{{{b}}}$.',D(f'x^{{{m*b}}}y^{{{n*b}}}')
@g('f09-02','a039')
def _(r):
    b,n=r.randint(2,6),r.randint(1,3);m,k=r.randint(2,5),r.randint(6,9);q,(c,s)=r.choice([2,3]),(r.randint(2,5),r.choice([1,2]))
    return r.choice([(D(f'{b}^{{-{n}}}'),D(fr(Q(1,b**n)))),(rf'Write with a positive exponent: $\dfrac{{x^{{{m}}}}}{{x^{{{k}}}}}$',D(rf'\frac{{1}}{{{pw("x",k-m)}}}')),(D(rf'\left(\tfrac{{1}}{{{b}}}\right)^{{-{n}}}'),str(b**n))])
@g('f09-03','a040')
def _(r):
    a,n=r.randint(11,98),r.randint(3,8);b,m=r.choice([2,3,4]),r.randint(2,5);a+= a%10==0
    s=str(a*10**(n-1));return r.choice([(f'Write {int(s):,} in scientific notation.',D(rf'{a/10}\times10^{{{n}}}')),(rf'Write $(2\times10^{{{n}}})({b}\times10^{{{m}}})$ in scientific notation.',D(rf'{2*b}\times10^{{{n+m}}}')),(f'Write ${"0."+"0"*(m-1)+str(a)}$ in scientific notation.',D(rf'{a/10}\times10^{{-{m}}}'))])
def base(n,b):
    o=''
    while n:o=str(n%b)+o;n//=b
    return o or '0'
def bs(n,b): return rf'{base(n,b)}_{{{b}}}'
@g('f09-04')
def _(r): k=r.randint(9,63);return (f'Write {k} in base two.',D(bs(k,2))) if r.random()<.5 else (f'Write ${bs(k,2)}$ in base ten.',str(k))
@g('f09-05')
def _(r): b=r.randint(3,9);k=r.randint(20,200);return (f'Write {k} in base {b}.',D(bs(k,b))) if r.random()<.5 else (f'Write ${bs(k,b)}$ in base ten.',str(k))
@g('f09-06')
def _(r): b=r.randint(3,8);a,c=r.randint(20,60),r.randint(8,19);return r.choice([(D(bs(a,b)+'+'+bs(c,b)),D(bs(a+c,b))),(D(bs(a,b)+'-'+bs(c,b)),D(bs(a-c,b)))])
@g('s01-02')
def _(r): m=r.randint(5,12);a=r.randint(20,99);d=r.randint(20,200);w=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'];i=r.randrange(7);return (rf'Find ${a} \bmod {m}$.',str(a%m)) if r.random()<.5 else (f'Today is {w[i]}. What day will it be in {d} days?',w[(i+d)%7])
@g('m01-05')
def _(r): d=r.randint(6,13);k=r.randint(100,400);return f'What is the remainder when {k} is divided by {d}?',str(k%d)
@g('f09-07','a082','g013')
def _(r): b,e=r.choice([(2,5),(2,6),(3,4),(4,3),(5,3),(10,4),(6,2),(7,2),(2,7),(3,3),(5,2),(8,2),(9,2)]);return (D(rf'\log_{{{b}}}{b**e}'),str(e)) if r.random()<.6 else (D(rf'\log_{{{b}}}\tfrac{{1}}{{{b**e}}}'),D(f'-{e}'))
@g('a083')
def _(r): b,e=r.randint(2,9),r.randint(2,4);return (f'Write as a logarithm: ${b}^{{{e}}}={b**e}$',D(rf'\log_{{{b}}}{b**e}={e}')) if r.random()<.5 else (rf'Write as a power: $\log_{{{b}}}{b**e}={e}$',D(f'{b}^{{{e}}}={b**e}'))
@g('f09-08','a084','g015')
def _(r):
    b,k=r.choice([(2,4),(2,5),(3,3),(3,4),(6,2),(10,2)]);v=b**k;a=r.choice([i for i in range(2,v) if v%i==0]);m,n=r.randint(2,5),r.randint(2,5);c=r.randint(2,9)
    return r.choice([(rf'Evaluate $\log_{{{b}}}{a}+\log_{{{b}}}{v//a}$.',str(k)),(rf'Evaluate $\log_{{{b}}}{v*c}-\log_{{{b}}}{c}$.',str(k)),(rf'Expand $\log(x^{{{m}}}y^{{{n}}})$.',D(rf'{m}\log x+{n}\log y')),(rf'Write as one logarithm: ${m}\log x-{n}\log y$',D(rf'\log\frac{{x^{{{m}}}}}{{y^{{{n}}}}}'))])
@g('a086','f09-09','s02-01')
def _(r):
    b,e=r.choice([(2,5),(2,4),(3,4),(3,3),(5,3),(2,6),(5,2)]);a=r.randint(1,3);c=r.randint(-4,4);s=Q(e-c,a);return f'Solve: ${b}^{{{lin(a,c)}}}={b**e}$',D(f'x={fr(s)}')
@g('g016')
def _(r):
    b,k=r.randint(3,9),r.randint(20,300);a=r.randint(2,5)
    return r.choice([(f'Solve to 3 decimal places: ${b}^x={k}$',D(f'x={math.log(k)/math.log(b):.3f}')),(f'Solve to 3 decimal places: $e^{{{a}x}}={k}$',D(f'x={math.log(k)/a:.3f}'))])
@g('a087','s02-02')
def _(r): b,e=r.choice([(2,3),(2,5),(3,2),(4,2),(5,2),(3,3),(10,2)]);a,c=r.randint(1,4),nz(r,-7,7);return rf'Solve: $\log_{{{b}}}({lin(a,c)})={e}$',D(f'x={fr(Q(b**e-c,a))}')
@g('a080','g011')
def _(r): a,p,t=r.randrange(200,5000,100),r.randint(2,15),r.randint(3,9);u=r.random()<.5;return f'A town of {cm(a)} people {"grows" if u else "shrinks"} {p}\\% each year. About how many people will there be in {t} years?',cm(round(a*(1+(p if u else -p)/100)**t))
@g('a081')
def _(r): a,k,t=r.randrange(100,900,50),r.randint(2,9),r.randint(3,9);return f'Find $f({t})$ to the nearest whole number: $f(t)={a}e^{{{k/100}t}}$',cm(round(a*math.exp(k*t/100)))
@g('a088','g017','c07-05')
def _(r):
    h,m,k=r.choice([4,5,6,8,12]),r.choice([64,80,96,160,320]),r.randint(2,5);p=r.randint(3,9);return r.choice([(f'A medicine has a half-life of {h} hours. How much of {m} mg is left after {h*k} hours?',f'{dec(Q(m,2**k))} mg'),(f'Money grows at {p}\\% compounded continuously. In how many years does it double? Give 1 decimal place.',f'{math.log(2)/p*100:.1f} years')])

# ---------- polynomials
@g('a041')
def _(r):
    p=[nz(r,-6,7),nz(r,-9,9),nz(r,-9,9)];q=[nz(r,-6,6),nz(r,-9,9),nz(r,-9,9)];s=r.choice([1,-1]);return f'{"Add" if s>0 else "Subtract"}: $({pol(p)}){"+" if s>0 else "-"}({pol(q)})$',D(pol(add(p,q,s)))
@g('f10-01')
def _(r): a,b,c,d,e=r.randint(2,7),r.randint(2,6),nz(r,-8,8),r.randint(2,5),nz(r,-7,7);return f'Expand and simplify ${a}({lin(b,c)})-{d}({lin(1,e)})$.',D(lin(a*b-d,a*c-d*e))
@g('f10-03','a042')
def _(r):
    p,q=[r.randint(1,5),nz(r,-9,9)],[r.randint(1,4),nz(r,-9,9)]
    if r.random()<.35:q=[1,nz(r,-5,5),nz(r,-6,6)]
    return f'Multiply $({pol(p)})({pol(q)})$.',D(pol(mul(p,q)))
@g('a043')
def _(r): a,b=r.randint(1,6),r.randint(2,11);return r.choice([(f'Expand $({lin(a,b)})^2$.',D(pol([a*a,2*a*b,b*b]))),(f'Expand $({lin(a,-b)})^2$.',D(pol([a*a,-2*a*b,b*b]))),(f'Multiply $({lin(a,b)})({lin(a,-b)})$.',D(pol([a*a,0,-b*b])))])
@g('a045')
def _(r):
    k,(a,b),m,n=r.randint(2,9),r.sample([2,3,5,7],2),r.randint(1,3),r.randint(1,3);s=r.choice([1,-1]);return f'Factor ${k*a}x^{{{m+n}}}{term(s*k*b,pw("x",m))}$.',D(f'{k}{pw("x",m)}({lc([(a,pw("x",n)),(s*b,"")])})')
@g('a046','f10-02')
def _(r):
    a,b,c=r.randint(1,4),nz(r,-7,7),r.randint(2,9)
    if math.gcd(a,b)>1:a=1
    p=mul([a,b],[1,0,c]);return f'Factor by grouping: ${pol(p)}$',D(f'({lin(a,b)})(x^2+{c})') if not (0) else ''
def two(a,b): return f'({lin(1,a)})({lin(1,b)})' if a!=b else f'({lin(1,a)})^2'
@g('f10-04','a047')
def _(r):
    a,b=nz(r,-10,10),nz(r,-10,10)
    if a==-b:b+=1 if b!=-1 else 2
    return f'Factor ${pol(mul([1,a],[1,b]))}$.',D(two(*sorted((a,b),reverse=True)))
@g('f10-05','a048')
def _(r):
    while 1:
        a,c,b,d=r.randint(2,5),r.randint(1,3),nz(r,-7,7),nz(r,-7,7)
        if math.gcd(a,b)==math.gcd(c,d)==1 and a*d+b*c and (a,b)!=(c,d):break
    return f'Factor ${pol(mul([a,b],[c,d]))}$.',D(f'({lin(a,b)})({lin(c,d)})')
@g('a049')
def _(r):
    a,b=r.randint(1,7),r.randint(2,11)
    if math.gcd(a,b)>1:a=1
    c=r.randint(2,5);return r.choice([(f'Factor ${pol([a*a,0,-b*b])}$.',D(f'({lin(a,b)})({lin(a,-b)})')),(f'Factor $x^3-{c**3}$.',D(f'(x-{c})({pol([1,c,c*c])})')),(f'Factor $x^3+{c**3}$.',D(f'(x+{c})({pol([1,-c,c*c])})')),(f'Factor ${pol([a*a,2*a*b,b*b])}$.',D(f'({lin(a,b)})^2'))])
@g('f10-07','a050')
def _(r):
    a,b=nz(r,-9,9),nz(r,-9,9)
    if a==b:b=-b
    p=mul([1,-a],[1,-b]);return r.choice([(f'Solve: ${pol(p)}=0$',roots([a,b])),(f'Solve: $x^2={pol([-p[1],-p[2]])}$',roots([a,b])),(f'Solve: ${pol([3,-3*a,0])}=0$',roots([0,a]))])
@g('a051')
def _(r): w,k=r.randint(3,12),r.randint(1,8);return f'A rectangle is {k} cm longer than it is wide. Its area is {w*(w+k)} cm$^2$. Find its width and length.',f'{w} cm and {w+k} cm'
@g('a073')
def _(r): a,b=r.sample(range(1,7),2);return f'Solve: ${pol(mul([1,0,-a*a],[1,0,-b*b]))}=0$',D(rf'x=\pm{min(a,b)}')+' or '+D(rf'x=\pm{max(a,b)}')
@g('a044')
def _(r):
    a=nz(r,-5,5);q=[r.randint(1,4),nz(r,-6,6),nz(r,-7,7)];k=r.randint(0,6);p=add(mul([1,-a],q),[k]);return rf'Divide: $({pol(p)})\div({lin(1,-a)})$',D(pol(q)+(rf'+\frac{{{k}}}{{{lin(1,-a)}}}' if k else ''))
@g('g005')
def _(r):
    a=nz(r,-4,4);q=[1,nz(r,-5,5),nz(r,-7,7)];k=nz(r,-9,9);p=add(mul([1,-a],q),[k]);assert sum(c*a**(3-i) for i,c in enumerate(p))==k;return f'Use synthetic division: $({pol(p)})\\div({lin(1,-a)})$',f'quotient {D(pol(q))}, remainder {D(str(k))}'
@g('s04-02')
def _(r):
    a=nz(r,-3,3);p=[r.randint(1,3),nz(r,-5,5),nz(r,-7,7),nz(r,-9,9)];return f'Find the remainder when ${pol(p)}$ is divided by ${lin(1,-a)}$.',D(str(sum(c*a**(3-i) for i,c in enumerate(p))))
@g('g003','p02-01')
def _(r):
    n,c=r.randint(3,8),nz(r,-6,6);b=nz(r,-9,9);e=lambda u:r'\infty' if u>0 else r'-\infty';return rf'Describe the ends of the graph: $f(x)={lc([(c,pw("x",n)),(b,"x"),(4,"")])}$',f'left: {D("f(x)"+chr(92)+"to "+e(c*(-1)**n))}; right: {D("f(x)"+chr(92)+"to "+e(c))}'
@g('g004')
def _(r): a,b=r.sample([k for k in range(-6,7) if k],2);m,n=r.choice([(1,2),(2,1),(2,3),(3,2)]);return f'Find the zeros. Say if the graph crosses or touches: $f(x)=({lin(1,-a)}){"^"+str(m) if m>1 else ""}({lin(1,-b)}){"^"+str(n) if n>1 else ""}$',f'{D(f"x={a}")} ({"touches" if m%2==0 else "crosses"}), {D(f"x={b}")} ({"touches" if n%2==0 else "crosses"})'
@g('g006')
def _(r):
    a,b,c=sorted(r.sample([k for k in range(-5,6) if k],3));p=mul(mul([1,-a],[1,-b]),[1,-c]);return f'Find all zeros: $f(x)={pol(p)}$',D(f'{a},\\ {b},\\ {c}')
@g('g009')
def _(r):
    a,b=sorted(r.sample(range(-8,9),2));p=pol(mul([1,-a],[1,-b]));return (f'Solve: ${p}<0$',D(f'{a}<x<{b}')) if r.random()<.5 else (rf'Solve: ${p}\ge 0$',D(rf'x\le {a}')+' or '+D(rf'x\ge {b}'))
@g('a101')
def _(r):
    n,b=r.randint(4,7),nz(r,-3,3);k=r.randint(1,n-1);return (f'Find the coefficient of $x^{{{n-k}}}$ in $({lin(1,b)})^{{{n}}}$.'.replace('x^{1}','x'),D(cm(math.comb(n,k)*b**k)))
# ---------- rational expressions, radicals, complex numbers
@g('a052','f10-06')
def _(r):
    a,b,c=r.sample([k for k in range(-8,9) if k],3);return rf'Simplify $\dfrac{{{pol(mul([1,a],[1,b]))}}}{{{pol(mul([1,a],[1,c]))}}}$.',D(rf'\frac{{{lin(1,b)}}}{{{lin(1,c)}}}')
@g('a053')
def _(r): a,b,c=r.sample([k for k in range(-7,8) if k],3);k=r.randint(2,6);return rf'Multiply: $\dfrac{{{pol(mul([1,a],[1,b]))}}}{{{k}x}}\cdot\dfrac{{{k*2}x}}{{{lin(1,a)}}}$',D(f'2({lin(1,b)})')
@g('a055','s04-01')
def _(r):
    a,b=r.sample([k for k in range(-6,7) if k],2);p,q=r.randint(1,6),nz(r,-5,6);n=add([p,p*b],[q,q*a]);return rf'Write as one fraction: $\dfrac{{{p}}}{{{lin(1,a)}}}{"+" if q>0 else "-"}\dfrac{{{abs(q)}}}{{{lin(1,b)}}}$',D(rf'\frac{{{pol(n)}}}{{({lin(1,a)})({lin(1,b)})}}')
@g('a056')
def _(r): a,b=r.sample(range(2,9),2);return rf'Simplify $\dfrac{{1+\frac{{{a}}}{{x}}}}{{1-\frac{{{b}}}{{x}}}}$.',D(rf'\frac{{x+{a}}}{{x-{b}}}')
@g('a058')
def _(r):
    s,a=nz(r,-8,8),nz(r,-6,6);k=r.randint(2,6)
    if s+a==0:a+=1 if a!=-1 else 2
    return rf'Solve: $\dfrac{{{k*(s+a)}}}{{{lin(1,a)}}}={k}$',D(f'x={s}')
@g('p02-03')
def _(r): a,b,c=r.sample([k for k in range(-7,8) if k],3);return rf'Find the hole and the vertical asymptote: $f(x)=\dfrac{{({lin(1,-a)})({lin(1,-c)})}}{{({lin(1,-a)})({lin(1,-b)})}}$',f'hole at {D(f"x={a}")}; asymptote {D(f"x={b}")}'
@g('g007','p02-02')
def _(r): a,b,c,d=r.randint(2,9),nz(r,-9,9),r.randint(1,4),nz(r,-7,7);return rf'Find the vertical and horizontal asymptotes: $f(x)=\dfrac{{{lin(a,b)}}}{{{lin(c,d)}}}$',f'{D("x="+fr(Q(-d,c)))}, {D("y="+fr(Q(a,c)))}' if a*d!=b*c else None
@g('g010')
def _(r): a,b=sorted(r.sample(range(-8,9),2));return rf'Solve: $\dfrac{{{lin(1,-a)}}}{{{lin(1,-b)}}}<0$',D(f'{a}<x<{b}')
@g('a060')
def _(r): k,m=r.randint(2,9),r.choice([2,3,5,6,7,10]);return rf'Simplify $\sqrt{{{k*k*m}}}$.',D(rt(k,m))
@g('a061')
def _(r): k,m=r.randint(2,5),r.choice([2,3,4,5,7]);return rf'Simplify $\sqrt[3]{{{k**3*m}}}$.',D(rf'{k}\sqrt[3]{{{m}}}')
@g('a062','s02-04')
def _(r): m=r.choice([2,3,5,6,7]);a,b=r.randint(2,6),r.randint(2,6);s=r.choice([1,-1]);v=a+s*b;return rf'Simplify $\sqrt{{{a*a*m}}}{"+" if s>0 else "-"}\sqrt{{{b*b*m}}}$.',D(('-' if v<0 else '')+rt(abs(v),m) if v else '0')
@g('a063')
def _(r): a,b=r.sample([2,3,5,6,10,14,15,21],2);c,d=r.randint(2,5),r.randint(2,5);k,m=surd(a*b);return rf'Multiply and simplify: ${c}\sqrt{{{a}}}\cdot{d}\sqrt{{{b}}}$',D(rt(c*d*k,m))
@g('a064')
def _(r):
    m=r.choice([2,3,5,6,7,11]);a=r.randint(2,15);q=Q(a,m);p=r.randint(3,7);s=r.choice([2,3,5]);
    if r.random()<.6:return rf'Rationalize the denominator: $\dfrac{{{a}}}{{\sqrt{{{m}}}}}$',D(rt(q.numerator,m) if q.denominator==1 else rf'\frac{{{rt(q.numerator,m)}}}{{{q.denominator}}}')
    k=p*p-s;c=k*r.randint(1,2);return rf'Rationalize the denominator: $\dfrac{{{c}}}{{{p}-\sqrt{{{s}}}}}$',D(f'{p*(c//k)}+{rt(c//k,s)}')
@g('a065')
def _(r): b,d=r.choice([(2,3),(3,3),(4,2),(5,2),(3,2),(2,4),(2,5),(5,3)]);n=r.choice([k for k in (2,3,4) if math.gcd(k,d)==1]);s=r.choice([1,-1]);return D(f'{b**d}^{{{"-" if s<0 else ""}{n}/{d}}}'),D(fr(Q(b**n)**s))
@g('a069')
def _(r): k,a=r.randint(2,9),nz(r,-15,15);return rf'Solve: $\sqrt{{{lin(1,a)}}}={k}$',D(f'x={k*k-a}')
@g('a070')
def _(r): a,k=nz(r,-8,8),r.randint(2,9);return f'Solve: $({lin(1,a)})^2={k*k}$',roots([k-a,-k-a])
@g('a068','g001')
def _(r):
    a,b,c,d=[nz(r,-6,6) for _ in range(4)];C=lambda u,v:lc([(u,''),(v,'i')]);k=r.randrange(3)
    if k==0:return f'Simplify $({C(a,b)})-({C(c,d)})$.',D(C(a-c,b-d))
    if k==1:return f'Multiply $({C(a,b)})({C(c,d)})$.',D(C(a*c-b*d,a*d+b*c))
    m=r.randint(2,9);return rf'Simplify $\sqrt{{-{m*m}}}$.',D(f'{m}i')
@g('a071','s04-04')
def _(r): p,q=nz(r,-9,9),nz(r,-15,15);return f'Write in the form $(x+p)^2+q$: ${pol([1,2*p,p*p+q])}$',D(f'({lin(1,p)})^2{term(q,"")}')
@g('a072','s04-05')
def _(r):
    while 1:
        a,b,c=r.randint(1,4),nz(r,-9,9),nz(r,-7,7);d=b*b-4*a*c
        if d>0 and int(d**.5)**2!=d:break
    u=sorted(((-b-d**.5)/2/a,(-b+d**.5)/2/a));return f'Solve to 2 decimal places: ${pol([a,b,c])}=0$',D(f'x={u[0]:.2f}')+' or '+D(f'x={u[1]:.2f}')
@g('a078','g002','s05-05')
def _(r): h,k,a=nz(r,-6,6),nz(r,-9,9),r.choice([1,1,2,-1,-2]);return f'Find the vertex: $y={pol([a,-2*a*h,a*h*h+k])}$',D(f'({h},{k})')
@g('a076','s04-06','l07-03')
def _(r):
    a,b=r.sample([k for k in range(-7,8) if k],2);s,p=a+b,a*b;return f'Solve the system: $y=x^2$ and $y={lin(s,-p)}$',D(f'({min(a,b)},{min(a,b)**2})')+' and '+D(f'({max(a,b)},{max(a,b)**2})') if s else None

# ---------- lines, functions, systems, matrices
@g('f08-01','a009')
def _(r): a,b=nz(r,-9,9),nz(r,-9,9);return f'In which quadrant is the point $({a},{b})$?',{(1,1):'Quadrant I',(0,1):'Quadrant II',(0,0):'Quadrant III',(1,0):'Quadrant IV'}[(a>0,b>0)]
@g('a010','g061')
def _(r):
    a,b,c,d=[nz(r,-9,9) for _ in range(4)]
    if a==c:return None,None
    return f'Find the slope of the line through $({a},{b})$ and $({c},{d})$.',D(fr(Q(d-b,c-a)))
@g('f08-02','a011','l09-01')
def _(r): a,b=r.sample([k for k in range(-9,10) if k],2);a=abs(a);l=math.lcm(a,abs(b));p,q=l//a,l//b;return f'Find the $x$-intercept and the $y$-intercept: ${lc([(p,"x"),(q,"y")])}={l}$',f'{D(f"({a},0)")}, {D(f"(0,{b})")}'
@g('a012','g062','s05-03')
def _(r): m,a,b=nz(r,-6,6),nz(r,-7,7),nz(r,-9,9);return f'Write the equation of the line with slope {D(str(m))} through $({a},{b})$. Use $y=mx+b$.',D(f'y={lin(m,b-m*a)}')
@g('a013')
def _(r): m,a,b,c=nz(r,-5,5),nz(r,-6,6),nz(r,-8,8),nz(r,-9,9);q=Q(-1,m);return (f'Write the equation of the line through $({a},{b})$ that is parallel to $y={lin(m,c)}$.',D(f'y={lin(m,b-m*a)}')) if r.random()<.5 else (f'What is the slope of a line perpendicular to $y={lin(m,c)}$?',D(fr(q)))
@g('g046','s05-02')
def _(r): a,b=nz(r,-6,6),nz(r,-6,6);p,q,c=r.choice(TR[:3]);return (f'Find the distance from $({a},{b})$ to $({a+p},{b+q})$.',str(c)) if r.random()<.5 else (f'Find the midpoint of $({a},{b})$ and $({a+2*p},{b-2*q})$.',D(f'({a+p},{b-q})'))
@g('a015')
def _(r): a,b,c,k=nz(r,-4,4),nz(r,-7,7),nz(r,-9,9),nz(r,-5,5);return f'$f(x)={pol([a,b,c])}$. Find $f({k})$.',D(str(a*k*k+b*k+c))
@g('a016')
def _(r): a,k=nz(r,-9,9),r.randint(1,4);return r.choice([(rf'Find the domain: $f(x)=\sqrt{{{lin(1,-a)}}}$',D(rf'x\ge {a}')),(rf'Find the domain: $f(x)=\dfrac{{{k}}}{{{lin(1,-a)}}}$',f'all real numbers except {a}')])
@g('a017','c02-01')
def _(r): a,b=nz(r,-5,5),r.randint(-3,1);c=b+r.randint(2,5);return f'Find the average rate of change of $f(x)={pol([1,a,0])}$ from $x={b}$ to $x={c}$.',D(str(b+c+a))
@g('a018','l08-03')
def _(r): a,b,c=nz(r,-5,5),nz(r,-8,8),nz(r,-6,6);return f'$f(x)={lin(a,b)}$ and $g(x)=x^2{term(c,"")}$. Find $f(g(x))$.',D(pol([a,0,a*c+b]))
@g('a019')
def _(r):
    h,k=nz(r,-7,7),nz(r,-8,8);f=r.choice(['x^2','|x|','\\sqrt{x}']);i={'x^2':f'({lin(1,-h)})^2','|x|':f'|{lin(1,-h)}|','\\sqrt{x}':rf'\sqrt{{{lin(1,-h)}}}'}[f];return f'How does the graph of $y={f}$ move to become $y={i}{term(k,"")}$?',f'{"right" if h>0 else "left"} {abs(h)}, {"up" if k>0 else "down"} {abs(k)}'
@g('a020')
def _(r): h,k,a=nz(r,-7,7),nz(r,-8,8),r.choice([1,2,3,-1,-2]);return f'Find the vertex. Does the graph open up or down? $y={lc([(a,f"|{lin(1,-h)}|"),(k,"")])}$',f'{D(f"({h},{k})")}, {"up" if a>0 else "down"}'
@g('a021','g008')
def _(r): a,b=r.randint(2,9),nz(r,-9,9);return f'Find the inverse of $f(x)={lin(a,b)}$.',D(rf'f^{{-1}}(x)=\frac{{{lin(1,-b)}}}{{{a}}}')
@g('a022')
def _(r): m,b,p=nz(r,-5,5),nz(r,-9,9),r.randint(1,4);return f'$f$ is linear, $f(0)={b}$ and $f({p})={m*p+b}$. Write a rule for $f$.',D(f'f(x)={lin(m,b)}')
@g('p01-04','l09-06')
def _(r): a,b,c=r.randint(1,4),nz(r,-6,6),r.randint(1,5);k=r.randint(-4,5);return rf'$f(x)=x^2$ if $x<{c}$, and $f(x)={lin(a,b)}$ if $x\ge {c}$. Find $f({k})$.',D(str(k*k if k<c else a*k+b))
@g('a028','a029','f10-08')
def _(r): s,t,m,a,b=nz(r,-7,7),nz(r,-7,7),nz(r,-4,4),r.randint(2,5),nz(r,-4,4);return (f'Solve the system: $y={lin(m,t-m*s)}$ and ${lc([(a,"x"),(b,"y")])}={a*s+b*t}$',D(f'({s},{t})')) if a+b*m else (None,None)
@g('a030','f10-09')
def _(r):
    s,t=nz(r,-7,7),nz(r,-7,7);a,b,c,d=[nz(r,-6,6) for _ in range(4)];a=abs(a);c=abs(c)
    return (f'Solve the system: ${lc([(a,"x"),(b,"y")])}={a*s+b*t}$ and ${lc([(c,"x"),(d,"y")])}={c*s+d*t}$',D(f'({s},{t})')) if a*d-b*c else (None,None)
@g('f10-11')
def _(r): a,b,p,q=r.randint(4,20),r.randint(4,20),r.randint(6,12),r.randint(2,5);return f'{a+b} tickets are sold for \\${a*p+b*q}. Adult tickets cost \\${p} and child tickets cost \\${q}. How many of each were sold?',f'{a} adult, {b} child'
@g('a031')
def _(r):
    while 1:
        a,b=r.choice([(10,40),(20,50),(5,25),(10,30),(20,60)]);u,v=r.randint(1,9),r.randint(1,9);t=u+v
        if (a*u+b*v)%t==0 and u!=v:break
    return f'How many liters of a {a}\\% salt mix and a {b}\\% salt mix make {t} liters of a {(a*u+b*v)//t}\\% mix?',f'{u} L of {a}\\%, {v} L of {b}\\%'
def M_(m): return r'\begin{bmatrix}'+r'\\'.join('&'.join(fr(c) for c in w) for w in m)+r'\end{bmatrix}'
def rm(r,k=6): return [[r.randint(-k,k) for _ in 'ab'] for _ in 'ab']
@g('a089','s08-01')
def _(r): A,B=rm(r,9),rm(r,9);s=r.choice([1,-1]);return D(M_(A)+('+' if s>0 else '-')+M_(B)),D(M_([[a+s*b for a,b in zip(u,v)] for u,v in zip(A,B)]))
@g('a090')
def _(r): A=rm(r);k=nz(r,-5,6);k=k if abs(k)>1 else 4;return D(str(k)+M_(A)),D(M_([[k*a for a in u] for u in A]))
@g('a091','s08-02')
def _(r): A,B=rm(r,4),rm(r,4);return D(M_(A)+M_(B)),D(M_([[sum(A[i][k]*B[k][j] for k in (0,1)) for j in (0,1)] for i in (0,1)]))
@g('a092','s08-03')
def _(r): A=rm(r,9);return 'Find the determinant: '+D(M_(A)),D(str(A[0][0]*A[1][1]-A[0][1]*A[1][0]))
@g('a093')
def _(r):
    A=rm(r,6);d=A[0][0]*A[1][1]-A[0][1]*A[1][0]
    if not 1<=abs(d)<=6:return None,None
    I=[[Q(A[1][1],d),Q(-A[0][1],d)],[Q(-A[1][0],d),Q(A[0][0],d)]];assert sum(A[0][k]*I[k][0] for k in (0,1))==1 and sum(A[0][k]*I[k][1] for k in (0,1))==0;return 'Find the inverse: '+D(M_(A)),D(M_(I))
@g('a094','a095','s08-04')
def _(r): return G['a030'](r)
@g('a096')
def _(r):
    s=[nz(r,-4,5) for _ in range(3)];A=[[1,nz(r,-3,3),nz(r,-3,3)],[nz(r,-3,3),nz(r,-3,3),nz(r,-3,3)],[nz(r,-3,3),nz(r,-3,3),nz(r,-3,3)]]
    if sp.Matrix(A).det()==0:return None,None
    return 'Solve the system: '+', '.join(D(f'{lc(list(zip(w,"xyz")))}={sum(a*b for a,b in zip(w,s))}') for w in A),D('('+','.join(map(str,s))+')')
@g('a036','a037','s05-09')
def _(r):
    a,b=r.randint(4,9),r.randint(3,8);p,q=r.randint(2,6),r.randint(2,6);c=[(0,0),(a,0),(0,b)];v=[p*u+q*w for u,w in c];return (rf'Find the greatest value of $P={p}x+{q}y$ when $x\ge0$, $y\ge0$ and ${lc([(b//math.gcd(a,b),"x"),(a//math.gcd(a,b),"y")])}\le {a*b//math.gcd(a,b)}$.',f'{max(v)} at {D(str(c[v.index(max(v))]).replace(" ",""))}') if p*a!=q*b else (None,None)
# ---------- sequences and series
@g('a098','s06-02')
def _(r): a,d,n=nz(r,-9,15),nz(r,-6,8),r.randint(12,40);return (f'Find the {n}th term: '.replace('2th','2nd').replace('12nd','12th').replace('3th','3rd').replace('13rd','13th').replace('1th','1st') if n not in(12,13) else f'Find the {n}th term: ')+D(',\\ '.join(str(a+i*d) for i in range(4))+r',\ \dots'),D(cm(a+(n-1)*d))
@g('a099','s06-03')
def _(r): a,q,n=r.choice([1,2,3,5,-2]),r.choice([2,3,-2,4]),r.randint(6,8);return f'Find the {n}th term: '+D(',\\ '.join(str(a*q**i) for i in range(4))+r',\ \dots'),D(cm(a*q**(n-1)))
@g('a100')
def _(r): a,b,n=r.randint(2,6),nz(r,-5,9),r.randint(8,20);return rf'Find the sum: $\displaystyle\sum_{{k=1}}^{{{n}}}({lin(a,b,"k")})$',D(cm(a*n*(n+1)//2+b*n))
@g('s06-04','c10-02')
def _(r): a,q=r.randint(2,12),r.choice([Q(1,2),Q(1,3),Q(2,3),Q(3,4),Q(-1,2),Q(1,5),Q(-1,3)]);return 'Find the sum to infinity: '+D(''.join((' + ' if i and a*q**i>0 else ' ' if i else '')+fr(a*q**i) for i in range(3))+r'+\cdots' if q>0 else ''.join((' + ' if i and a*q**i>0 else ' ' if i else '')+fr(a*q**i) for i in range(3))+r'-\cdots'),D(fr(a/(1-q)))
@g('l05-03')
def _(r): n=r.randint(6,12);k=r.randint(1,3);return rf'Simplify $\dfrac{{{n}!}}{{{n-k}!}}$.',D(cm(math.perm(n,k)))
@g('a108','s12-04')
def _(r): n=r.randint(6,12);k=r.randint(2,4);return r.choice([(f'In how many ways can {k} people be chosen from {n}?',cm(math.comb(n,k))),(f'In how many ways can {n} runners finish 1st, 2nd and 3rd?',cm(math.perm(n,3))),(f'In how many orders can {k+3} books stand on a shelf?',cm(math.factorial(k+3)))])
# ---------- probability and statistics
@g('f14-06','a109')
def _(r): a,b,c=[r.randint(2,9) for _ in range(3)];t=a+b+c;return f'A bag has {a} red, {b} blue and {c} green beads. One bead is taken without looking. Find the probability that it is '+r.choice(['not blue.','red or green.']),D(fr(Q(a+c,t)))
@g('f14-07','s12-05','a110')
def _(r): a,b=r.randint(3,8),r.randint(3,8);t=a+b;return f'A bag has {a} red and {b} blue beads. Two are taken, one after the other, and not put back. Find the probability that both are red.',D(fr(Q(a*(a-1),t*(t-1))))
@g('t04-05')
def _(r): p,q=r.randint(3,9),r.randint(3,9);return f'$A$ and $B$ are independent. $P(A)=0.{p}$ and $P(B)=0.{q}$. Find $P(A\\text{{ and }}B)$ and $P(A\\text{{ or }}B)$.',f'{dec(Q(p*q,100))} and {dec(Q(10*(p+q)-p*q,100))}'
@g('t05-02','m09-05','t05-01')
def _(r): a,b=r.randint(1,5),r.randint(1,3);p=[Q(a,10),Q(b,10)];p.append(1-sum(p));v=sorted(r.sample(range(0,12),3));return f'$X$ is {v[0]}, {v[1]} or {v[2]} with probabilities {", ".join(dec(k) for k in p)}. Find the expected value.',dec(sum(u*w for u,w in zip(v,p)))
@g('t05-03')
def _(r): n,k,p=r.randint(4,8),r.randint(1,3),r.choice([.2,.3,.4,.6,.25]);return f'A trial succeeds with probability {p}. It is done {n} times. Find the probability of exactly {k} success'+('es' if k>1 else '')+'. Give 3 decimal places.',f'{math.comb(n,k)*p**k*(1-p)**(n-k):.3f}'
@g('a106','s12-02')
def _(r):
    m,k=r.randint(8,20),r.choice([(-2,-2,2,2),(-3,-3,3,3),(-4,-4,4,4),(-3,-1,1,3,0),(-6,-2,2,6,0),(-2,-1,0,1,2),(-4,-2,0,2,4)]);v=sum(d*d for d in k);s=[m+d for d in k];r.shuffle(s);return 'Find the variance (divide by $n$): '+D(',\\ '.join(map(str,s))),dec(Q(v,len(k)))
@g('a107','t02-05')
def _(r): m,s,z=r.randrange(50,200,5),r.choice([4,5,8,10,12]),r.choice([-2.5,-2,-1.5,-1,.5,1,1.5,2,2.5]);return f'A test has mean {m} and standard deviation {s}. Find the $z$-score of {dec(m+s*z)}.',D(dec(z,1))
Phi=lambda v:.5*(1+math.erf(v/2**.5))
@g('t05-05')
def _(r): m,s,z=r.randrange(50,200,5),r.choice([4,5,8,10]),r.choice([-1.5,-.5,.5,1.25,1.5,1.75,2.25]);v=m+s*z;return f'Heights are normal with mean {m} cm and standard deviation {s} cm. What part are below {dec(v)} cm? Give 3 decimal places.',f'{Phi(z):.3f}'
@g('t06-02')
def _(r): n,k=r.choice([100,200,400,500]),r.randint(30,70);p=k/100;e=1.96*(p*(1-p)/n)**.5;return f'In a random sample of {n} people, {k}\\% said yes. Find a 95\\% confidence interval for the whole group.',f'about {p-e:.3f} to {p+e:.3f}'
@g('t09-02')
def _(r): a,b,k=r.randint(5,30),r.randint(2,9),r.randint(3,12);e=nz(r,-6,6);return f'A line of best fit is $\\hat y={a}+{b}x$. A real point is $({k},{a+b*k+e})$. Find the predicted value and the residual.',f'{a+b*k}, residual {D(str(e))}'
@g('a105')
def _(r):
    v=sorted(r.sample(range(3,40),7));s=v[:];r.shuffle(s);return 'Find the median and both quartiles: '+D(',\\ '.join(map(str,s))),f'median {v[3]}, quartiles {v[1]} and {v[5]}'

# ---------- geometry and measurement
@g('f11-02','g048')
def _(r): a=r.randint(18,79);return r.choice([(f'Two angles on a straight line are $x$ and ${a}^\\circ$. Find $x$.',D(f'{180-a}^\\circ')),(f'An angle measures ${a}^\\circ$. Find its complement and its supplement.',f'{D(f"{90-a}^"+chr(92)+"circ")} and {D(f"{180-a}^"+chr(92)+"circ")}')])
@g('f11-04','g064')
def _(r): a,b=r.randint(25,80),r.randint(25,80);return f'Two angles of a triangle are ${a}^\\circ$ and ${b}^\\circ$. Find the third.',D(f'{180-a-b}^\\circ')
@g('f11-06','g092')
def _(r): n=r.choice([5,6,8,9,10,12,15,18,20]);return r.choice([(f'Find the sum of the inside angles of a polygon with {n} sides.',D(f'{cm(180*(n-2))}^\\circ')),(f'Find each inside angle of a regular polygon with {n} sides.',D(f'{180*(n-2)//n}^\\circ'))])
@g('g059','f11-03')
def _(r): s=r.randint(8,20);a,b=r.randint(2,5),nz(r,-15,20);v=a*s+b;c=a+r.randint(1,3);d=v-c*s;return f'Two parallel lines are cut by a third line. A pair of corresponding angles measure $({lin(a,b)})^\\circ$ and $({lin(c,d)})^\\circ$. Find $x$.',D(f'x={s}') if 10<v<170 else None
@g('f11-12','g080')
def _(r): a,b,k=r.randint(3,9),r.randint(4,12),r.randint(2,5);return f'Two triangles are similar. Sides {a} and {b} in the small one match {a*k} and $x$ in the large one. Find $x$.',D(f'x={b*k}') if a!=b else None
@g('f11-13','g114','g125')
def _(r): k,A=r.randint(2,5),r.randint(5,20);return r.choice([(f'A shape has area {A} cm$^2$. Every length is multiplied by {k}. Find the new area.',f'{A*k*k} cm$^2$'),(f'A box has volume {A} cm$^3$. Every length is multiplied by {k}. Find the new volume.',f'{cm(A*k**3)} cm$^3$')])
@g('g078')
def _(r): a,k,m=r.randint(1,5),r.randint(2,4),r.randint(1,4);return f'Find the geometric mean of {a*m*m} and {a*k*k}.',D(str(a*k*m)) if m!=k else None
@g('f12-03')
def _(r): a,b=r.randint(4,30),r.randint(4,30);return r.choice([(f'Find the perimeter of a rectangle {a} m by {b} m.',f'{2*(a+b)} m'),(f'A rectangle has perimeter {2*(a+b)} cm and length {a} cm. Find its width.',f'{b} cm')])
@g('f12-04')
def _(r): a,b=r.randint(6,20),r.randint(5,18);c,d=r.randint(2,4),r.randint(2,3);return f'A garden is {a} m by {b} m. A pond {c} m by {d} m is inside it. Find the area left.',f'{a*b-c*d} m$^2$'
@g('f12-05','g112','g113')
def _(r): a,b,h=r.randint(4,16),r.randint(4,16),2*r.randint(2,8);return r.choice([(f'Find the area of a triangle with base {a} cm and height {h} cm.',f'{a*h//2} cm$^2$'),(f'A trapezoid has parallel sides {a} cm and {b} cm and height {h} cm. Find its area.',f'{(a+b)*h//2} cm$^2$')])
@g('f12-06')
def _(r): R=r.randint(3,20);return f'A circle has radius {R} cm. Find its circumference and area. Leave $\\pi$ in the answer.',f'{D(f"{2*R}"+chr(92)+"pi")} cm, {D(f"{R*R}"+chr(92)+"pi")} cm$^2$'
@g('f12-07','g115','g116','s10-01')
def _(r): R,a=r.choice([6,9,12,18,24]),r.choice([30,40,60,80,90,120,150]);return f'A sector has radius {R} cm and angle ${a}^\\circ$. Find its arc length and area. Leave $\\pi$ in the answer.',f'{D(fr(Q(2*R*a,360)).replace("1","",1)+chr(92)+"pi" if Q(2*R*a,360)==1 else fr(Q(2*R*a,360))+chr(92)+"pi")} cm, {D(fr(Q(R*R*a,360))+chr(92)+"pi")} cm$^2$'
@g('f12-09','f12-10','g120')
def _(r): a,b,c=r.randint(3,12),r.randint(3,12),r.randint(3,12);return f'A box is {a} cm by {b} cm by {c} cm. Find its volume and surface area.',f'{cm(a*b*c)} cm$^3$, {2*(a*b+b*c+a*c)} cm$^2$'
@g('f12-11','g122')
def _(r): R,h=r.randint(2,10),r.randint(4,15);return f'Find the volume of a cylinder with radius {R} cm and height {h} cm. Leave $\\pi$ in the answer.',f'{D(cm(R*R*h)+chr(92)+"pi")} cm$^3$'
@g('f12-12','g123')
def _(r): R,h=r.randint(2,9),3*r.randint(2,6);return f'Find the volume of a cone with radius {R} cm and height {h} cm. Leave $\\pi$ in the answer.',f'{D(cm(R*R*h//3)+chr(92)+"pi")} cm$^3$'
@g('f12-13','g124')
def _(r): R=3*r.randint(1,5);return f'Find the volume and surface area of a sphere with radius {R} cm. Leave $\\pi$ in the answer.',f'{D(cm(4*R**3//3)+chr(92)+"pi")} cm$^3$, {D(cm(4*R*R)+chr(92)+"pi")} cm$^2$'
@g('g108','s09-02')
def _(r): a=r.randint(25,85);return r.choice([(f'An arc measures ${2*a}^\\circ$. Find the inscribed angle that stands on it.',D(f'{a}^\\circ')),(f'A quadrilateral is inside a circle. One angle is ${a+40}^\\circ$. Find the opposite angle.',D(f'{140-a}^\\circ'))])
@g('g110')
def _(r): a,b,c=r.choice([(4,6,3),(3,8,4),(5,6,10),(6,8,12),(2,9,6),(4,9,6)]);return f'Two chords cross inside a circle. One is cut into {a} and {b}. The other is cut into {c} and $x$. Find $x$.',D(f'x={a*b//c}')

# ---------- trigonometry
def sf(v,k=1): return f'{v:.{k}f}'
@g('f13-02','g090','g089')
def _(r): a,h=r.randint(20,68),r.randint(8,40);return f'A right triangle has a ${a}^\\circ$ angle and hypotenuse {h}. Find the side opposite the angle, to 1 decimal place.',sf(h*math.sin(math.radians(a)))
@g('f13-03','g091')
def _(r): a,b=r.randint(4,20),r.randint(4,20);return f'A right triangle has legs {a} and {b}. Find the angle opposite the side {a}, to the nearest degree.',D(f'{round(math.degrees(math.atan2(a,b)))}^\\circ')
@g('f13-04')
def _(r): d,a=r.randint(20,90),r.randint(25,60);return f'From a point {d} m from the foot of a tower, the angle of elevation of the top is ${a}^\\circ$. How tall is the tower? Give 1 decimal place.',sf(d*math.tan(math.radians(a)))+' m'
@g('g019')
def _(r): d=r.choice([30,45,60,75,120,135,150,210,225,240,270,300,315,330]);q=Q(d,180);s=(('' if q.numerator==1 else str(q.numerator))+r'\pi');s=rf'\frac{{{s}}}{{{q.denominator}}}' if q.denominator>1 else s;return (f'Write ${d}^\\circ$ in radians.',D(s)) if r.random()<.5 else (f'Write ${s}$ radians in degrees.',D(f'{d}^\\circ'))
@g('g020','g021','g022','s11-02','g088')
def _(r):
    d=r.choice([0,30,45,60,90,120,135,150,180,210,225,240,300,315,330]);f=r.choice(['sin','cos','tan']);v=getattr(sp,f)(sp.rad(d))
    if v==sp.zoo:return None,None
    return f'Find the exact value of $\\{f} {d}^\\circ$.',D(tex(v))
@g('g023','p04-01')
def _(r): a,b,d=r.randint(2,7),r.choice([2,3,4,6]),nz(r,-5,5);p=Q(2,b);return rf'Find the amplitude, period and midline: $y={a}\sin {b}x{term(d,"")}$',f'{a}, {D((chr(92)+"pi" if p==1 else chr(92)+"frac{"+("" if p.numerator==1 else str(p.numerator))+chr(92)+"pi}{"+str(p.denominator)+"}"))}, {D(f"y={d}")}'
@g('g031','s11-05')
def _(r): A,B,a=r.randint(35,70),r.randint(35,70),r.randint(6,25);return f'In triangle $ABC$, $A={A}^\\circ$, $B={B}^\\circ$ and $a={a}$. Find $b$ to 1 decimal place.',sf(a*math.sin(math.radians(B))/math.sin(math.radians(A)))
@g('g032')
def _(r): a,b,C=r.randint(5,18),r.randint(5,18),r.choice([37,48,55,72,100,115]);return f'In triangle $ABC$, $a={a}$, $b={b}$ and $C={C}^\\circ$. Find $c$ to 1 decimal place.',sf(math.sqrt(a*a+b*b-2*a*b*math.cos(math.radians(C))))
@g('g026','g028')
def _(r): a,b,c=r.choice(TR);return rf'$\sin\theta=\frac{{{a}}}{{{c}}}$ and $\theta$ is between $0^\circ$ and $90^\circ$. Find $\cos\theta$ and $\sin 2\theta$.',f'{D(fr(Q(b,c)))}, {D(fr(Q(2*a*b,c*c)))}'
@g('g027')
def _(r): a,b=r.choice([(45,30),(60,45),(45,60),(30,45)]);s=r.choice([1,-1]);f=r.choice(['sin','cos']);d=a+s*b;v=sp.simplify(sp.expand_trig(getattr(sp,f)(sp.rad(d))));v=sp.nsimplify(getattr(sp,f)(sp.rad(d)));return (f'Use a sum or difference identity to find the exact value of $\\{f} {d}^\\circ$.',D(tex(sp.radsimp(sp.sqrtdenest(v))))) if d>0 else (None,None)
@g('g030','p04-03')
def _(r):
    f=r.choice(['sin','cos']);v=r.choice([Q(1,2),Q(-1,2),1,-1,0]);S=[d for d in range(0,360,30) if abs(getattr(math,f)(math.radians(d))-v)<1e-9];a=2 if v in(Q(1,2),Q(-1,2)) else 3;return rf'Solve for $0^\circ\le x<360^\circ$: ${a}\{f} x{term(-a*v,"") if v else ""}=0$',D(',\\ '.join(f'{d}^\\circ' for d in S))
@g('g025')
def _(r):
    f,v=r.choice([('sin','1/2'),('cos','1/2'),('sin','-1/2'),('cos','-1/2'),('tan','1'),('tan','-1'),('sin','sqrt(3)/2'),('cos','sqrt(2)/2'),('sin','-sqrt(2)/2'),('cos','-sqrt(3)/2'),('tan','sqrt(3)'),('sin','1'),('cos','0')]);e=sp.sympify(v);w=getattr(sp,'a'+f)(e);return rf'Find the exact value in radians: $\{f}^{{-1}}\left({tex(e)}\right)$',D(tex(w))
# ---------- conics, polar, vectors
@g('a067','g039','g111')
def _(r): h,k,R=nz(r,-7,7),nz(r,-7,7),r.randint(2,9);return (f'Find the center and radius: $x^2+y^2{term(-2*h,"x")}{term(-2*k,"y")}{term(h*h+k*k-R*R,"") if h*h+k*k-R*R else ""}=0$',f'{D(f"({h},{k})")}, {R}') if r.random()<.5 else (f'Write the equation of the circle with center $({h},{k})$ and radius {R}.',D(f'({lin(1,-h)})^2+({lin(1,-k,"y")})^2={R*R}'))
@g('g040')
def _(r): b,c,a=r.choice(TR[:4]);return rf'Find the vertices and foci: $\dfrac{{x^2}}{{{a*a}}}+\dfrac{{y^2}}{{{b*b}}}=1$',f'{D(f"({chr(92)}pm{a},0)")}, {D(f"({chr(92)}pm{c},0)")}'
@g('g041')
def _(r): a,b,c=r.choice(TR[:4]);return rf'Find the vertices, foci and asymptotes: $\dfrac{{x^2}}{{{a*a}}}-\dfrac{{y^2}}{{{b*b}}}=1$',f'{D(f"({chr(92)}pm{a},0)")}, {D(f"({chr(92)}pm{c},0)")}, {D(f"y={chr(92)}pm{fr(Q(b,a))}x")}'
@g('g042')
def _(r): p=nz(r,-6,6);return f'Find the focus and directrix: $x^2={4*p}y$',f'{D(f"(0,{p})")}, {D(f"y={-p}")}'
@g('g043')
def _(r): a,b=nz(r,-6,6),nz(r,-6,6);a=abs(a);b=r.choice([a,b,0]);return f'Name the conic: ${lc([(a,"x^2"),(b,"y^2"),(-3,"x"),(5,"y"),(-40,"")])}=0$','circle' if a==b else 'parabola' if b==0 else 'ellipse' if b>0 else 'hyperbola'
@g('g033')
def _(r): R,d=r.randint(2,9)*2,r.choice([30,60,120,150,210,240,300,330,90,180]);u,v=R*sp.cos(sp.rad(d)),R*sp.sin(sp.rad(d));return f'Change to rectangular coordinates: $({R},{d}^\\circ)$',D(rf'\left({tex(u)},{tex(v)}\right)')
@g('g035')
def _(r):
    a=r.randint(1,6);u,v,d=r.choice([(1,1,45),(-1,1,135),(1,-1,315),(-1,-1,225)]);return f'Write in polar form: ${lc([(u*a,""),(v*a,"i")])}$',D(rf'{rt(a,2)}(\cos {d}^\circ+i\sin {d}^\circ)')
@g('g036')
def _(r): a,b,c=nz(r,-6,6),r.randint(1,4),nz(r,-7,7);e=sp.expand(b*(x-a)**2+c);return f'Remove the parameter: $x=t{term(a,"")}$, $y={pol([b,0,c],"t")}$',D(f'y={lc([(b,f"({lin(1,-a)})^2"),(c,"")])}')
@g('g038','s09-06','s09-07')
def _(r):
    a,b,c=r.choice(TR);s,t=r.choice([1,-1]),r.choice([1,-1]);p,q,m=nz(r,-6,6),nz(r,-6,6),r.randint(2,4)
    return r.choice([(rf'Find the length of the vector $\langle {s*a},{t*b}\rangle$.',str(c)),(rf'$\mathbf{{u}}=\langle {s*a},{p}\rangle$ and $\mathbf{{v}}=\langle {q},{t*b}\rangle$. Find ${m}\mathbf{{u}}-\mathbf{{v}}$.',D(rf'\langle {m*s*a-q},{m*p-t*b}\rangle'))])
@g('c01-02')
def _(r): p=[nz(r,-4,4),nz(r,-6,6),nz(r,-9,9)];k=nz(r,-4,4);return rf'$\displaystyle\lim_{{x\to {k}}}({pol(p)})$',D(str(p[0]*k*k+p[1]*k+p[2]))
@g('c01-01','c01-03')
def _(r): a,b=nz(r,-7,7),nz(r,-7,7);v=sp.limit((x-a)*(x-b)/(x-a),x,a);return (rf'$\displaystyle\lim_{{x\to {a}}}\frac{{{pol(mul([1,-a],[1,-b]))}}}{{{lin(1,-a)}}}$',D(str(v))) if a!=b else (None,None)
@g('c01-07')
def _(r): a,b,c,d,e=nz(r,-9,9),nz(r,-9,9),r.randint(1,9),nz(r,-9,9),r.randint(1,9);k=r.random();return (rf'$\displaystyle\lim_{{x\to\infty}}\frac{{{pol([a,b,3])}}}{{{pol([c,d,e])}}}$',D(fr(Q(a,c)))) if k<.7 else (rf'$\displaystyle\lim_{{x\to\infty}}\frac{{{pol([a,b])}}}{{{pol([c,d,e])}}}$','0')
def dy(e,s="Differentiate"): return f'{s}: $y={tex(e)}$',D("y'="+tex(sp.simplify(sp.diff(e,x)) if 0 else sp.diff(e,x)))
@g('c02-02')
def _(r): a,b=nz(r,-5,5),nz(r,-8,8);f=a*x**2+b*x;assert sp.limit((f.subs(x,x+h_)-f)/h_,h_,0).equals(2*a*x+b);return f"Use the definition of the derivative to find $f'(x)$: $f(x)={pol([a,b,0])}$",D(f"f'(x)={lin(2*a,b)}")
@g('c02-05','s13-02')
def _(r):
    p=[nz(r,-4,5),nz(r,-7,7),nz(r,-9,9),nz(r,-9,9)];k=r.randint(4,7);d=[3*p[0],2*p[1],p[2]];return (f'Differentiate: $y={pol(p)}$',D(f"y'={pol(d)}")) if r.random()<.6 else (rf'Differentiate: $y={lc([(p[0],pw("x",k))])}+\dfrac{{{abs(p[1])}}}{{x^2}}$',D(rf"y'={lc([(p[0]*k,pw('x',k-1))])}-\frac{{{2*abs(p[1])}}}{{x^3}}"))
@g('c02-06')
def _(r): a,b=nz(r,-7,7),nz(r,-7,7);f,g_,d,e=r.choice([(r'\sin x','e^x',r'\cos x','e^x'),(r'\cos x',r'\ln x',r'-\sin x',r'\frac{1}{x}'),('e^x',r'\cos x','e^x',r'-\sin x'),(r'\ln x',r'\sin x',r'\frac{1}{x}',r'\cos x')]);s=lambda c,v:(-c,v[1:]) if v[0]=='-' else (c,v);u=lc([s(a,d),s(b,e)]);return f'Differentiate: $y={lc([(a,f),(b,g_)])}$',D("y'="+u)
@g('c02-07')
def _(r): n,k=r.randint(2,5),r.randrange(3);f,d=[(r'\sin x',r'\cos x'),('e^x','e^x'),(r'\ln x',r'\frac{1}{x}')][k];return f'Differentiate: $y=x^{{{n}}}{f}$',D(f"y'={n}{pw('x',n-1)}{f}"+('+x^{%d}'%n+d if k<2 else '+'+pw('x',n-1)))
@g('c02-08')
def _(r): a,b,c,d=r.randint(1,7),nz(r,-9,9),r.randint(1,5),nz(r,-9,9);k=a*d-b*c;return (rf'Differentiate: $y=\dfrac{{{lin(a,b)}}}{{{lin(c,d)}}}$',D(rf"y'={'-' if k<0 else ''}\frac{{{abs(k)}}}{{({lin(c,d)})^2}}")) if k else (None,None)
@g('c03-01')
def _(r):
    a,b,n=r.randint(2,7),nz(r,-9,9),r.randint(3,7);return r.choice([(f'Differentiate: $y=({lin(a,b)})^{{{n}}}$',D(f"y'={a*n}({lin(a,b)})^{{{n-1}}}")),(rf'Differentiate: $y=\sin({lin(a,b)})$',D(rf"y'={a}\cos({lin(a,b)})")),(f'Differentiate: $y=e^{{{lin(a,b)}}}$',D(f"y'={a}e^{{{lin(a,b)}}}")),(rf'Differentiate: $y=\ln(x^2+{a})$',D(rf"y'=\frac{{2x}}{{x^2+{a}}}"))])
@g('c03-03')
def _(r): a,b=r.randint(1,5),r.randint(1,5);c=r.randint(10,60);q=Q(a,b);return rf'Find $\dfrac{{dy}}{{dx}}$: ${lc([(a,"x^2"),(b,"y^2")])}={c}$',D(rf'-\frac{{{"" if q.numerator==1 else q.numerator}x}}{{{"" if q.denominator==1 else q.denominator}y}}')
@g('c03-06')
def _(r): b,k=r.randint(2,9),r.randint(2,6);return (f'Differentiate: $y={b}^{{x}}$',D(rf"y'={b}^x\ln {b}")) if r.random()<.5 else (rf'Differentiate: $y=\log_{{{b}}}x$',D(rf"y'=\frac{{1}}{{x\ln {b}}}"))
@g('c03-07')
def _(r): p=[nz(r,-4,4),nz(r,-6,6),nz(r,-9,9),nz(r,-9,9)];return f"Find $y''$: $y={pol(p)}$",D(f"y''={pol([6*p[0],2*p[1]])}")
@g('c02-09','s13-03')
def _(r): a,b,k=r.randint(1,4),nz(r,-7,7),nz(r,-3,3);m=2*a*k+b;y0=a*k*k+b*k;return f'Find the tangent line to $y={pol([a,b,0])}$ at $x={k}$.',D(f'y={lin(m,y0-m*k)}')
@g('c04-02','s13-04')
def _(r): a,b,k=r.randint(2,9),r.randint(2,12),r.randint(1,4);return f'A particle has position $s(t)=t^3-{a}t^2+{b}t$ meters after $t$ seconds. Find its velocity and acceleration at $t={k}$.',f'{D(str(3*k*k-2*a*k+b))} m/s, {D(str(6*k-2*a))} m/s$^2$'
@g('c04-05')
def _(r): k=r.randint(4,12);d=nz(r,-3,3);v=k+Q(d,2*k);return rf'Use a tangent line at $x={k*k}$ to estimate $\sqrt{{{k*k+d}}}$.',f'{D(fr(v))} (about {dec(v,3)})'
@g('c04-06')
def _(r): a,b=r.randint(2,9),r.randint(2,9);return r.choice([(rf'$\displaystyle\lim_{{x\to 0}}\frac{{\sin {a}x}}{{{b}x}}$',D(fr(Q(a,b)))),(rf'$\displaystyle\lim_{{x\to 0}}\frac{{e^{{{a}x}}-1}}{{{b}x}}$',D(fr(Q(a,b)))),(rf'$\displaystyle\lim_{{x\to 0}}\frac{{1-\cos {a}x}}{{x^2}}$',D(fr(Q(a*a,2))))])
@g('c05-01')
def _(r): a=r.randint(0,3);b=a+2*r.randint(1,4);c=nz(r,-6,6);return f'Find the number promised by the Mean Value Theorem for $f(x)={pol([1,c,0])}$ from $x={a}$ to $x={b}$.',str((a+b)//2)
def cub(r):
    while 1:
        a,b=sorted(r.sample(range(-4,6),2))
        if (a+b)%2==0:break
    return a,b,[1,-3*(a+b)//2,3*a*b,nz(r,-9,9)]
ev=lambda p,v:sum(c*v**(len(p)-1-i) for i,c in enumerate(p))
@g('c05-02','c05-03','s13-05')
def _(r): a,b,p=cub(r);assert sorted(sp.solve(sp.diff(sum(c*x**(3-i) for i,c in enumerate(p)),x)))==[a,b];return f'Find the local maximum and minimum: $y={pol(p)}$',f'maximum {D(f"({a},{ev(p,a)})")}, minimum {D(f"({b},{ev(p,b)})")}'
@g('c05-05')
def _(r): a,b,p=cub(r);m=(a+b)//2;return f'Find the inflection point: $y={pol(p)}$',D(f'({m},{ev(p,m)})')
@g('c05-08','s13-06')
def _(r): k=r.randint(5,30);return f'A rectangle has perimeter {4*k} m. Find the greatest area it can have.',f'{k*k} m$^2$ (a square with side {k} m)'
@g('c06-07','s13-07')
def _(r):
    a,b,c=nz(r,-4,4),nz(r,-7,7),nz(r,-9,9);return rf'$\displaystyle\int ({pol([3*a,2*b,c])})\,dx$',D(pol([a,b,c,0])+'+C')
@g('c06-08','s13-08')
def _(r): a,b,l=r.randint(1,4),nz(r,-7,7),r.randint(-2,1);h=l+r.randint(1,4);F=lambda v:a*v**3+b*v;return rf'$\displaystyle\int_{{{l}}}^{{{h}}}({pol([3*a,0,b])})\,dx$',D(str(F(h)-F(l)))
@g('c06-05')
def _(r): a,n=r.randint(1,9),r.randint(2,5);return rf'Find $F\,\prime(x)$: $\displaystyle F(x)=\int_{{{a}}}^{{x}}\sqrt{{t^{{{n}}}+{a}}}\,dt$',D(rf'\sqrt{{x^{{{n}}}+{a}}}')
@g('c06-09')
def _(r): a,n=r.randint(2,9),r.randint(3,7);k=r.randint(2,6);return r.choice([(rf'$\displaystyle\int 2x(x^2+{a})^{{{n}}}\,dx$',D(rf'\frac{{(x^2+{a})^{{{n+1}}}}}{{{n+1}}}+C')),(rf'$\displaystyle\int \cos {k}x\,dx$',D(rf'\frac{{1}}{{{k}}}\sin {k}x+C')),(rf'$\displaystyle\int e^{{{k}x}}\,dx$',D(rf'\frac{{1}}{{{k}}}e^{{{k}x}}+C')),(rf'$\displaystyle\int \frac{{2x}}{{x^2+{a}}}\,dx$',D(rf'\ln(x^2+{a})+C'))])
@g('c06-11')
def _(r): k=r.randint(2,7);f=r.choice([(rf'\int {k}xe^x\,dx',rf'{k}xe^x-{k}e^x+C'),(rf'\int {k}x\sin x\,dx',rf'-{k}x\cos x+{k}\sin x+C'),(rf'\int {k}x\cos x\,dx',rf'{k}x\sin x+{k}\cos x+C')]);return D(r'\displaystyle'+f[0]),D(f[1])
@g('c06-12')
def _(r):
    a,b=r.sample([k for k in range(-6,7) if k],2);A,B=nz(r,-4,5),nz(r,-4,5);n=add([A,-A*b],[B,-B*a]);return rf'$\displaystyle\int\frac{{{pol(n)}}}{{({lin(1,-a)})({lin(1,-b)})}}\,dx$',D(lc([(A,rf'\ln|{lin(1,-a)}|'),(B,rf'\ln|{lin(1,-b)}|')])+'+C')
@g('c06-13')
def _(r): n=r.randint(2,6);a=r.randint(1,4);return rf'$\displaystyle\int_{{{a}}}^{{\infty}}\frac{{1}}{{x^{{{n}}}}}\,dx$',D(fr(Q(1,(n-1)*a**(n-1))))
@g('c06-01','c06-04')
def _(r): a,b,c=nz(r,-9,12),nz(r,-9,12),r.randint(2,5);return rf'$\displaystyle\int_0^3 f(x)\,dx={a}$ and $\displaystyle\int_3^7 f(x)\,dx={b}$. Find $\displaystyle\int_0^7 {c}f(x)\,dx$.',D(str(c*(a+b)))
@g('c08-01')
def _(r): b=3*r.randint(1,4);c=r.randint(1,9);return f'Find the average value of $f(x)=x^2+{c}$ from $x=0$ to $x={b}$.',D(str(b*b//3+c))
@g('c08-04')
def _(r): k=r.randint(1,6);return f'Find the area between $y={k}x$ and $y=x^2$.' if k>1 else 'Find the area between $y=x$ and $y=x^2$.',D(fr(Q(k**3,6)))
@g('c08-07')
def _(r): k,b=r.randint(1,4),r.randint(1,4);v=Q(k*k*b**3,3);return f'The region under $y={"" if k==1 else k}x$ from $x=0$ to $x={b}$ turns around the $x$-axis. Find the volume.',D((fr(v) if v!=1 else '')+r'\pi')
@g('c07-03','c07-04')
def _(r): k,a=r.randint(2,6),r.randint(2,9);return r.choice([(rf'Solve: $\dfrac{{dy}}{{dx}}={k}y$, $y(0)={a}$',D(f'y={a}e^{{{k}x}}')),(rf'Solve: $\dfrac{{dy}}{{dx}}=\dfrac{{x}}{{y}}$, $y(0)={a}$',D(rf'y=\sqrt{{x^2+{a*a}}}'))])
@g('c07-06')
def _(r): a=r.randint(1,4);h=Q(1,2);y0=Q(a);y1=y0+h*(0+y0);y2=y1+h*(h+y1);return rf"Use Euler's method with step 0.5 to find $y(1)$: $\dfrac{{dy}}{{dx}}=x+y$, $y(0)={a}$",dec(y2,3)
@g('c07-07')
def _(r): k,M=r.randint(2,9),r.randrange(200,2000,100);return rf'$\dfrac{{dP}}{{dt}}=0.{k}P\left(1-\dfrac{{P}}{{{M}}}\right)$. What is the limit of $P$, and when does $P$ grow fastest?',f'{cm(M)}; when {D("P="+cm(M//2))}'
@g('c10-01','c10-03')
def _(r): p=r.choice([Q(1,2),Q(3,2),2,3,Q(2,3),Q(4,3),1]);s={Q(1,2):r'\sqrt{n}',1:'n'}.get(p,f'n^{{{p}}}');return rf'Does it converge or diverge? $\displaystyle\sum_{{n=1}}^{{\infty}}\frac{{{r.randint(1,9)}}}{{{s}}}$','converges' if p>1 else 'diverges'
@g('c10-06','c10-04')
def _(r): a,n=r.randint(2,9),r.randint(1,5);return r.choice([(rf'Does it converge or diverge? $\displaystyle\sum_{{n=1}}^{{\infty}}\frac{{{a}^n}}{{n!}}$','converges (ratio test, limit 0)'),(rf'Does it converge or diverge? $\displaystyle\sum_{{n=1}}^{{\infty}}\frac{{{pw("n",n)}}}{{{a}^n}}$',f'converges (ratio test, limit {D(fr(Q(1,a)))})'),(rf'Does it converge or diverge? $\displaystyle\sum_{{n=1}}^{{\infty}}\frac{{n!}}{{{a}^n}}$','diverges (ratio test)')])
@g('c10-08','c10-11')
def _(r): k=r.randint(2,5);f=r.choice([sp.exp(k*x),sp.sin(k*x),sp.cos(k*x),sp.log(1+k*x),1/(1-k*x)]);p=sp.series(f,x,0,4).removeO();return f'Find the Taylor polynomial of degree 3 at $x=0$: $f(x)={tex(f)}$',D('+'.join(tex(p.coeff(x,i)*x**i) for i in range(4) if p.coeff(x,i)!=0).replace('+-','-').replace('+ -','-'))
@g('c10-10')
def _(r): c,R=nz(r,-6,6),r.randint(2,7);return rf'Find the open interval of convergence: $\displaystyle\sum_{{n=1}}^{{\infty}}\frac{{({lin(1,-c)})^n}}{{{R}^n}}$',D(f'({c-R},{c+R})')

G['f05-02']=lambda r:(lambda a,b:(D(f'{a/100}+{b/10}'),D(dec(Q(a+10*b,100)))) if r.random()<.5 else (D(f'{200+b//10}-{a/100}'),D(dec(Q((200+b//10)*100-a,100)))))(r.randint(1201,9099),r.randint(111,889))
# ---------- geometry, statistics, sets and logic
def frq(q): return D(fr(q))
def deg(k): return r'$%s^\circ$'%cm(k)
@g('g045')
def _(r):
    a,b=r.randint(4,19),r.randint(4,19);return r'$B$ is between $A$ and $C$. $AB=%d$ and $AC=%d$. Find $BC$.'%(a,a+b),D(b)
@g('mid')
def _(r):
    a,b,c,d=[r.randint(-9,9) for _ in range(4)];return r'Find the midpoint of $(%d,%d)$ and $(%d,%d)$.'%(a,b,c,d),r'$\left(%s,%s\right)$'%(fr(Q(a+c,2)),fr(Q(b+d,2)))
@g('g047')
def _(r):
    a,b=r.randint(20,70),r.randint(20,70);return r'Ray $BD$ is inside angle $ABC$. $\angle ABD=%d^\circ$ and $\angle DBC=%d^\circ$. Find $\angle ABC$. Is it acute, right or obtuse?'%(a,b),deg(a+b)+', '+('acute' if a+b<90 else 'right' if a+b==90 else 'obtuse')
@g('g048')
def _(r):
    a=r.randint(11,79);w,t=r.choice((('complement',90),('supplement',180)));return r'Find the %s of $%d^\circ$.'%(w,a),deg(t-a)
@g('g051')
def _(r):
    a,d=r.randint(2,9),r.randint(2,9);k=r.choice((0,1))
    L=[a+d*i for i in range(4)] if k else [i*i+a for i in range(1,5)];return r'Find the pattern. Write the next number: $%s,\ \dots$'%(r',\ '.join(map(str,L))),D(a+4*d if k else 25+a)
@g('g052','m08-03')
def _(r):
    p,q=r.choice((('a number ends in 0','it is even'),('a shape is a square','it has four sides'),('it is raining','the ground is wet'),('a number is divisible by 6','it is divisible by 3'),('an angle is $30^\\circ$','it is acute'),('a triangle is equilateral','it is isosceles'),('two angles are vertical angles','they are equal'),('a number is divisible by 10','it is divisible by 5')))
    N={'it is even':'it is not even','it has four sides':'it does not have four sides','the ground is wet':'the ground is not wet','it is divisible by 3':'it is not divisible by 3','it is acute':'it is not acute','it is isosceles':'it is not isosceles','they are equal':'they are not equal','it is divisible by 5':'it is not divisible by 5'}
    M={'a number ends in 0':'it does not end in 0','a shape is a square':'it is not a square','it is raining':'it is not raining','a number is divisible by 6':'it is not divisible by 6','an angle is $30^\\circ$':'it is not $30^\\circ$','a triangle is equilateral':'it is not equilateral','two angles are vertical angles':'they are not vertical angles','a number is divisible by 10':'it is not divisible by 10'}
    U={'a number':'a number','a shape':'a shape','it is':'','an angle':'an angle','a triangle':'a triangle','two angles':'two angles','the ground':'the ground'}
    sub=next((u for u in ('a number','a shape','an angle','a triangle','two angles') if p.startswith(u)),None)
    n=N[q];n=n.replace('it ',sub+' ',1).replace('they ',sub+' ',1) if sub else n
    return 'Write the contrapositive: If %s, then %s.'%(p,q),'If %s, then %s.'%(n,M[p])
@g('g053')
def _(r):
    p,q,w=r.choice((('a number is divisible by 4','it is even',r'%d is divisible by 4'%(4*r.randint(5,30))),('two angles are a linear pair','they add to $180^\\circ$','Angles 1 and 2 are a linear pair'),('a triangle is equilateral','all its angles are $60^\\circ$','Triangle $ABC$ is equilateral'),('a number is divisible by 9','it is divisible by 3',r'%d is divisible by 9'%(9*r.randint(5,30)))))
    c={'it is even':w.split(' is')[0]+' is even.','they add to $180^\\circ$':'Angles 1 and 2 add to $180^\\circ$.','all its angles are $60^\\circ$':'All angles of triangle $ABC$ are $60^\\circ$.','it is divisible by 3':w.split(' is')[0]+' is divisible by 3.'}[q]
    return 'If %s, then %s. %s. What follows?'%(p,q,w),c
@g('g057','g055')
def _(r):
    k,m_=r.randint(2,6),r.randint(2,6)
    while k==m_: m_=r.randint(2,6)
    v=r.randint(8,18);b=r.randint(2,20);c=k*v+b-m_*v
    if not 20<k*v+b<160 or c==0: return G['g057'](r)
    return r'Vertical angles measure $(%s)^\circ$ and $(%s)^\circ$. Find $x$ and the angle.'%(lin(k,b),lin(m_,c)),r'$x=%d$, $%d^\circ$'%(v,k*v+b)
@g('g056')
def _(r):
    a=r.randint(3,20);k=r.randint(2,6);b=r.randint(1,9);return r'$M$ is the midpoint of $AB$. $AM=%s$ and $AB=%d$. Find $x$.'%(lin(k,b),2*(k*a+b)),r'$x=%d$'%a
@g('g058')
def _(r):
    a=r.randint(35,85);w=r.choice(('corresponding','alternate interior','consecutive interior','alternate exterior'));return r'Two parallel lines are cut by a third line. One angle is $%d^\circ$. Find the %s angle.'%(a,w),deg(180-a if w[0]=='c' and w[2]=='n' else a)
@g('g060')
def _(r):
    a=r.randint(50,120);k=r.randint(2,6)
    while a%k: a+=1
    return r'Alternate interior angles are $%d^\circ$ and $(%dx)^\circ$. For what $x$ are the lines parallel?'%(a,k),r'$x=%d$'%(a//k)
@g('g063')
def _(r):
    k=r.randint(2,6);v=r.randint(5,14);return r'Two lines are perpendicular. One of the angles is $(%s)^\circ$. Find $x$.'%lin(k,90-k*v),r'$x=%d$'%v
@g('g065')
def _(r):
    a,b=r.randint(35,70),r.randint(35,70);v,k=r.randint(3,12),r.randint(2,5);c=r.randint(1,9);return r'$\triangle ABC\cong\triangle DEF$. $\angle A=%d^\circ$, $\angle B=%d^\circ$, $AB=%d$ and $DE=%s$. Find $\angle F$ and $x$.'%(a,b,k*v+c,lin(k,c)),r'$%d^\circ$, $x=%d$'%(180-a-b,v)
@g('g066','g067','g068','g069')
def _(r):
    q,a=r.choice((('all three pairs of sides','SSS'),('two pairs of sides and the angles between them','SAS'),('two pairs of angles and the sides between them','ASA'),('two pairs of angles and a pair of sides not between them','AAS'),('the hypotenuse and one leg of two right triangles','HL'),('all three pairs of angles only','not enough: the triangles are similar, but may have different sizes'),('two pairs of sides and a pair of angles not between them','not enough: two different triangles can fit')))
    return 'These parts are equal: %s. Which rule proves the triangles congruent?'%q,a
@g('g070')
def _(r):
    a=r.randint(20,140);a-=a%2
    return r.choice(((r'An isosceles triangle has a vertex angle of $%d^\circ$. Find each base angle.'%a,deg((180-a)//2)),(r'An isosceles triangle has base angles of $%d^\circ$. Find the vertex angle.'%(a//2+5),deg(180-2*(a//2+5)))))
@g('g072')
def _(r):
    a=r.randint(5,40);return r.choice(((r'A midsegment of a triangle has length %d. Find the side parallel to it.'%a,D(2*a)),(r'A triangle has a side of length %d. Find the midsegment parallel to it.'%(2*a),D(a))))
@g('g073')
def _(r):
    v,k=r.randint(3,12),r.randint(3,6);j=k-r.randint(1,2);b=r.randint(1,9);return r'$P$ is on the perpendicular bisector of $AB$. $PA=%s$ and $PB=%s$. Find $x$.'%(lin(k,b),lin(j,b+(k-j)*v)),r'$x=%d$'%v
@g('g074')
def _(r):
    v,k=r.randint(4,12),r.randint(2,6);b=r.randint(1,9);t=k*v+b;return r'Ray $BD$ bisects $\angle ABC$. $\angle ABD=(%s)^\circ$ and $\angle ABC=%d^\circ$. Find $x$.'%(lin(k,b),2*t),r'$x=%d$'%v
@g('g075')
def _(r):
    a=3*r.randint(3,20);return r'$G$ is the centroid of triangle $ABC$. The median $AM$ has length %d. Find $AG$ and $GM$.'%a,'%d and %d'%(2*a//3,a//3)
@g('g076')
def _(r):
    a,b=r.randint(4,20),r.randint(4,20)
    if a==b:b+=1
    if r.random()<.5: return r'Two sides of a triangle are %d and %d. What can the third side $x$ be?'%(a,b),r'$%d<x<%d$'%(abs(a-b),a+b)
    c=r.randint(3,38);return r'Can a triangle have sides %d, %d and %d?'%(a,b,c),'yes' if abs(a-b)<c<a+b else 'no: the two shorter sides must add to more than the longest'
@g('g077')
def _(r):
    a,b=sorted(r.sample(range(30,130),2));f=r.random()<.5
    if f:a,b=b,a
    return r'In $\triangle ABC$ and $\triangle DEF$, $AB=DE$ and $BC=EF$. $\angle B=%d^\circ$ and $\angle E=%d^\circ$. Which is longer, $AC$ or $DF$?'%(a,b),D('AC' if a>b else 'DF')
@g('f11-05','g093')
def _(r):
    a=r.randint(35,85);k=r.choice((0,1))
    if k: return r'One angle of a parallelogram is $%d^\circ$. Find the other three.'%a,r'$%d^\circ,\ %d^\circ,\ %d^\circ$'%(180-a,a,180-a)
    v,m_,b=r.randint(3,12),r.randint(2,5),r.randint(1,9);return r'Opposite sides of a parallelogram are $%s$ and %d. Find $x$.'%(lin(m_,b),m_*v+b),r'$x=%d$'%v
@g('f11-10')
def _(r):
    s_=r.choice((2,5,10,20,50));c=r.randint(3,19);return r.choice(((r'A map has scale 1 cm to %d km. Two towns are %d cm apart on the map. Find the real distance.'%(s_,c),'%d km'%(s_*c)),(r'A plan has scale 1 cm to %d m. A field is %d m long. How long is it on the plan?'%(s_,s_*c),'%d cm'%c)))
@g('g082')
def _(r):
    a,b,c=r.choice(((3,4,5),(4,5,6),(4,6,7),(5,7,8),(6,8,9),(5,6,9)));k,j=r.sample((2,3,4),2);ok=r.random()<.5;L=[a*k*1,b*k,c*k+(0 if ok else r.choice((-1,1)))]
    return r'Triangle 1 has sides %d, %d and %d. Triangle 2 has sides %d, %d and %d. Are they similar?'%(a,b,c,*L),('yes, SSS, scale factor $%d$'%k) if ok else 'no: the sides are not in one ratio'
@g('g083')
def _(r):
    a,b=r.randint(2,9),r.randint(2,9);k=r.randint(2,5);return r'In $\triangle ABC$, $DE$ is parallel to $BC$, with $D$ on $AB$ and $E$ on $AC$. $AD=%d$, $DB=%d$ and $AE=%d$. Find $EC$.'%(a,b,a*k),D(b*k)
@g('g084')
def _(r):
    p,q=nz(r,-6,6),nz(r,-6,6);k=r.choice((2,3,4,Q(1,2)));return r'Dilate $(%d,%d)$ about the origin by the scale factor $%s$.'%(p*2,q*2,fr(k)),r'$(%s,%s)$'%(fr(2*p*k),fr(2*q*k))
@g('g071')
def _(r):
    a,b=nz(r,-9,9),nz(r,-9,9);h,k=nz(r,-6,6),nz(r,-6,6)
    q,p=r.choice((('Reflect $(%d,%d)$ in the $x$-axis.'%(a,b),(a,-b)),('Reflect $(%d,%d)$ in the $y$-axis.'%(a,b),(-a,b)),('Turn $(%d,%d)$ through $180^\\circ$ about the origin.'%(a,b),(-a,-b)),('Turn $(%d,%d)$ through $90^\\circ$ counterclockwise about the origin.'%(a,b),(-b,a)),('Move $(%d,%d)$ by the vector $\\langle%d,%d\\rangle$.'%(a,b,h,k),(a+h,b+k)),('Reflect $(%d,%d)$ in the line $y=x$.'%(a,b),(b,a))))
    return q,'$(%d,%d)$'%p
@g('g100')
def _(r):
    a,b=r.sample([k for k in range(-9,10) if k],2);q,p=r.choice((('the $x$-axis',(a,-b)),('the $y$-axis',(-a,b)),('the line $y=x$',(b,a)),('the line $y=-x$',(-b,-a))));return 'Reflect $(%d,%d)$ in %s.'%(a,b,q),'$(%d,%d)$'%p
@g('g101')
def _(r):
    a,b=r.sample([k for k in range(-9,10) if k],2);q,p=r.choice(((r'$90^\circ$ counterclockwise',(-b,a)),(r'$180^\circ$',(-a,-b)),(r'$270^\circ$ counterclockwise',(b,-a)),(r'$90^\circ$ clockwise',(b,-a))));return 'Turn $(%d,%d)$ through %s about the origin.'%(a,b,q),'$(%d,%d)$'%p
@g('g081')
def _(r):
    a,b=r.randint(30,80),r.randint(30,80);ok=r.random()<.6;c=180-a-b
    d=c if ok else c+r.choice([k for k in (-4,3,5,7) if c+k!=a and c+k!=b]);return r'One triangle has angles $%d^\circ$ and $%d^\circ$. Another has angles $%d^\circ$ and $%d^\circ$. Are they similar?'%(a,b,b,d),'yes, AA: the third angle is $%d^\\circ$'%c if ok else 'no: the third angles are $%d^\\circ$ and $%d^\\circ$'%(c,180-b-d)
@g('g102')
def _(r):
    a,b=nz(r,-9,9),nz(r,-9,9);h,k=nz(r,-6,6),nz(r,-6,6);return r'Reflect $(%d,%d)$ in the $x$-axis. Then move the image by $\langle%d,%d\rangle$. Where does it land?'%(a,b,h,k),'$(%d,%d)$'%(a+h,-b+k)
@g('g103')
def _(r):
    n=r.randint(3,12);return r'How many lines of symmetry does a regular polygon with %d sides have? What is its smallest turning angle?'%n,r'%d; $%s^\circ$'%(n,fr(Q(360,n)))
@g('g095')
def _(r):
    a,b,c=r.choice(((3,4,5),(5,12,13),(8,15,17),(7,24,25),(6,8,10),(9,12,15)))
    return r.choice(((r'The diagonals of a rhombus are %d and %d. Find its side.'%(2*a,2*b),D(c)),(r'A rectangle is %d by %d. Find its diagonal.'%(a,b),D(c)),(r'The diagonals of a rhombus are %d and %d. Find its area.'%(2*a,2*b),D(2*a*b))))
@g('g096')
def _(r):
    a=r.randint(3,20);b=a+2*r.randint(1,9);return r'The parallel sides of a trapezoid are %d and %d. Find the midsegment.'%(a,b),D((a+b)//2)
@g('g097','g094')
def _(r):
    q,a=r.choice((('four equal sides, but no right angles','rhombus'),('four right angles, but sides of two lengths','rectangle'),('four equal sides and four right angles','square'),('exactly one pair of parallel sides','trapezoid'),('two pairs of equal sides next to each other, and no parallel sides','kite'),('two pairs of parallel sides, no right angles, and sides of two lengths','parallelogram')))
    return 'A quadrilateral has %s. Give its best name.'%q,a
@g('g104')
def _(r):
    a,b=r.randint(2,9),r.randint(2,9);k=r.randint(2,5);return r'A rectangle %d by %d is enlarged by the scale factor %d. Find the new perimeter and area.'%(a,b,k),'%d and %d'%(2*k*(a+b),k*k*a*b)
# complex numbers, vectors, polar
@g('l05-02')
def _(r):
    a,b=nz(r,-9,9),nz(r,-9,9);return (r'Write the conjugate of $%d %s i$. Then multiply the two numbers.'%(a,('+' if b>0 else '-')+(str(abs(b)) if abs(b)>1 else '')),r'$%d %s i$; $%d$'%(a,('-' if b>0 else '+')+(str(abs(b)) if abs(b)>1 else ''),a*a+b*b))
@g('g037')
def _(r):
    a,b,c,d,t0=nz(r,-5,5),r.randint(-5,5),nz(r,-3,3),r.randint(-6,6),r.randint(-3,4);return r'$x=%s$ and $y=%s$. Find the point at $t=%d$.'%(pol([a,b],'t'),pol([c,0,d],'t'),t0),r'$(%d,%d)$'%(a*t0+b,c*t0*t0+d)
@g('g098')
def _(r):
    a,b,h,k=nz(r,-9,9),nz(r,-9,9),nz(r,-6,6),nz(r,-6,6)
    return r.choice(((r'Move $(%d,%d)$ by the vector $\langle%d,%d\rangle$.'%(a,b,h,k),'$(%d,%d)$'%(a+h,b+k)),(r'A translation takes $(%d,%d)$ to $(%d,%d)$. Write its vector.'%(a,b,a+h,b+k),r'$\langle%d,%d\rangle$'%(h,k))))
@g('s12-03')
def _(r): return G['a105'](r)
@g('c09-01')
def _(r):
    a,b,c=nz(r,-5,5),r.randint(2,6),r.randint(1,4);return r'$x=%s$, $y=%s$. Find $\dfrac{dy}{dx}$ at $t=%d$.'%(pol([1,0,a],'t'),pol([1,0,0,b],'t'),c),D(fr(Q(3*c*c,2*c)))
@g('c09-03')
def _(r):
    a,b,c,d,t0=nz(r,-5,5),nz(r,-5,5),nz(r,-4,4),nz(r,-4,4),r.randint(1,4);return r'A particle has position $\langle %s,\ %s\rangle$. Find its velocity at $t=%d$.'%(pol([a,b,0],'t'),pol([c,0,d,0],'t'),t0),r'$\langle %d,%d\rangle$'%(2*a*t0+b,3*c*t0**2+d)
@g('c09-05')
def _(r):
    a=r.randint(1,9);k=r.choice(('c','s','r'))
    if k=='c': return r'Find the area inside $r=%d$.'%a,r'$%s\pi$'%('' if a==1 else a*a)
    return r'Find the area inside $r=%d\%s\theta$.'%(2*a,'cos' if k=='c' or a%2 else 'sin'),r'$%s\pi$'%('' if a==1 else a*a)
# statistics
def data(r,n,a,b): return [r.randint(a,b) for _ in range(n)]
@g('f14-01','f14-02','a102')
def _(r):
    while 1:
        L=data(r,9,1,5);c={v:L.count(v) for v in L};m_=max(c.values())
        if sum(v==m_ for v in c.values())==1: break
    v=r.choice(sorted(c));return r'The marks are $%s$. How many students scored %d? Which mark is most common?'%(',\\ '.join(map(str,L)),v),'%d; %d'%(c[v],[k for k in c if c[k]==m_][0])
@g('f14-03')
def _(r):
    n=r.choice((5,5,6));L=data(r,n-1,2,20);t=r.randint(7,15)*n-sum(L)
    if not 1<=t<=25: return G['f14-03'](r)
    L.append(t);S=sorted(L);md=Q(S[(n-1)//2]+S[n//2],2);return r'Find the mean, median and range: $%s$'%(',\\ '.join(map(str,L))),r'mean $%s$, median $%s$, range $%d$'%(fr(Q(sum(L),n)),fr(md),S[-1]-S[0])
@g('f14-04')
def _(r):
    f=[r.randint(1,6) for _ in range(4)];s_=sum(f);t=sum((i+1)*v for i,v in enumerate(f));return r'The values 1, 2, 3 and 4 come up %d, %d, %d and %d times. Find the mean to 1 decimal place.'%tuple(f),str((Dec(t)/Dec(s_)).quantize(Dec('0.1'),ROUND_HALF_UP))
@g('f07-06')
def _(r):
    p=r.choice((5,10,15,20,25,30,40,45));return r'A circle graph shows how families travel. %d\%% of them walk. Find the angle of that slice.'%p,deg(360*p//100) if 360*p%100==0 else r'$%s^\circ$'%(360*p/100)
@g('t02-04')
def _(r):
    a,b=r.sample(range(60,85),2);p,q=r.sample(range(4,15),2);return r'Class A has mean %d and standard deviation %d. Class B has mean %d and standard deviation %d. Which class scored higher on average? Which is more spread out?'%(a,p,b,q),('A' if a>b else 'B')+'; '+('A' if p>q else 'B')
@g('smp')
def _(r):
    q,a=r.choice((('A teacher puts all names in a box and draws 20.','random sample'),('A reporter asks the first 30 people who walk by.','convenience sample'),('A website asks visitors to vote if they wish.','self-selected sample'),('A manager checks every 50th phone from the line.','systematic sample'),('A principal picks 10 students at random from every grade.','stratified sample')))
    return q+' What kind of sample is this?',a
@g('t03-03')
def _(r): return G['smp'](r)
@g('t03-02','t03-05')
def _(r):
    q,a=r.choice((('Doctors give half the patients a new pill, chosen at random, and half a sugar pill.','an experiment: a treatment is given'),('A survey records how much people sleep and how often they are ill.','an observational study: nothing is changed'),('Farmers are given one of two seeds by lot, and the crops are weighed.','an experiment: a treatment is given'),('Researchers read ten years of hospital records.','an observational study: nothing is changed'),('A school lists the study hours and grades of its students.','an observational study: nothing is changed')))
    return q+' Is it an experiment or an observational study?',a
@g('t03-04')
def _(r):
    q,a=r.choice((('A survey about lunch asks only students in the lunch line.','students who bring or skip lunch are left out'),('A phone survey is made at noon on weekdays.','people at work are left out'),('Only 40 of 500 people mail the form back.','most people did not answer, and they may think differently'),('The question is: Do you agree that our wonderful park needs more money?','the wording pushes people to say yes'),('A gym asks its members how often people exercise.','people who never go to a gym are left out')))
    return q+' What causes bias?',a
@g('t05-07')
def _(r):
    m_,s_,k=r.randint(40,120),r.randint(2,9),r.choice((4,9,16,25,36));import math;q=math.isqrt(k);return r'A population has mean %d and standard deviation %d. Samples of %d are taken. Find the mean and the standard deviation of the sample mean.'%(m_,s_*q,k),'%d and %d'%(m_,s_)
@g('t06-04')
def _(r):
    p=r.choice((20,30,40,50,60,70));w,s_=r.choice((('more than','>'),('less than','<'),('different from',r'\ne')));return r'A company says %d\%% of buyers return. You think the true part is %s %d\%%. Write the two hypotheses.'%(p,w,p),r'$H_0:p=%s$, $H_a:p%s%s$'%(p/100,s_+('' if s_[0]!='\\' else ' '),p/100)
@g('t06-05')
def _(r):
    v=r.choice((0.003,0.012,0.021,0.034,0.041,0.047,0.062,0.08,0.13,0.27,0.44));a=r.choice((0.05,0.01));return r'A test gives a $p$-value of %s. Use $\alpha=%s$. What do you decide?'%(v,a),(r'reject $H_0$: $%s<%s$' if v<a else r'do not reject $H_0$: $%s>%s$')%(v,a)
@g('t08-02')
def _(r):
    m_,s_,q=r.randint(40,120),r.randint(2,9),r.choice((4,5,6));t={16:'2.131',25:'2.064',36:'2.030'}[q*q];e=Dec(t)*s_;return r'A sample of %d has mean %d and standard deviation %d. Use $t^*=%s$ to find a 95\%% confidence interval for the mean. Give 1 decimal place.'%(q*q,m_,s_*q,t),'%s to %s'%tuple(str((m_+z*e).quantize(Dec('0.1'),ROUND_HALF_UP)) for z in (-1,1))
@g('t09-01')
def _(r):
    v=r.choice((0.95,0.88,-0.91,-0.97,0.15,-0.08,0.1,-0.12));return r'A scatterplot has correlation $r=%s$. Describe the pattern.'%v,('almost no linear pattern' if abs(v)<.3 else 'strong, '+('positive' if v>0 else 'negative'))
# sets and logic
def st(L): return r'\{'+',\\ '.join(map(str,sorted(L)))+r'\}' if L else r'\varnothing'
@g('m07-01')
def _(r):
    L=r.sample(range(1,30),r.randint(2,6));return r'$A=%s$. How many members does $A$ have? How many subsets?'%st(L),'%d; %d'%(len(L),2**len(L))
@g('m07-02','s03-01')
def _(r):
    U=range(1,11);A,B=set(r.sample(U,5)),set(r.sample(U,5));q,v=r.choice(((r'A\cup B',A|B),(r'A\cap B',A&B),(r"A'",set(U)-A)));return r'$U=\{1,\ 2,\ \dots,\ 10\}$, $A=%s$, $B=%s$. Find $%s$.'%(st(A),st(B),q),D(st(v))
@g('f14-05','m07-03')
def _(r):
    a,b,c,d=[r.randint(2,15) for _ in range(4)];return r'In a class of %d, %d take art, %d take music and %d take both. How many take neither?'%(a+b+c+d,a+c,b+c,c),D(d)
@g('m07-04','s03-02')
def _(r):
    o=[r.randint(3,12) for _ in range(3)];t=[r.randint(1,6) for _ in range(3)];k=r.randint(1,5)
    A,B,C=o[0]+t[0]+t[1]+k,o[1]+t[0]+t[2]+k,o[2]+t[1]+t[2]+k
    return r'%d like tea, %d like milk, %d like juice. %d like tea and milk, %d like tea and juice, %d like milk and juice. %d like all three. How many like at least one?'%(A,B,C,t[0]+k,t[1]+k,t[2]+k,k),D(sum(o)+sum(t)+k)
@g('m08-01','m08-02')
def _(r):
    p,q=r.choice((True,False)),r.choice((True,False));w=lambda v:'true' if v else 'false'
    e,v=r.choice(((r'p\wedge q',p and q),(r'p\vee q',p or q),(r'\sim p\vee q',(not p) or q),(r'p\wedge\sim q',p and not q),(r'\sim(p\wedge q)',not(p and q)),(r'\sim(p\vee q)',not(p or q)),(r'p\to q',(not p) or q)))
    return r'$p$ is %s and $q$ is %s. Is $%s$ true or false?'%(w(p),w(q),e),w(v)
@g('m08-04')
def _(r):
    q,a=r.choice(((r'\sim(p\wedge q)',r'\sim p\vee\sim q'),(r'\sim(p\vee q)',r'\sim p\wedge\sim q'),(r'p\to q',r'\sim q\to\sim p'),(r'\sim(\sim p)','p'),(r'\sim(p\wedge\sim q)',r'\sim p\vee q'),(r'\sim(\sim p\vee q)',r'p\wedge\sim q')))
    import itertools
    def ev(s,p,q): 
        for x,y in ((r'\wedge',' and '),(r'\vee',' or '),(r'\sim',' not ')): s=s.replace(x,y)
        if r'\to' in s: l,m=s.split(r'\to');return (not eval(l,{'p':p,'q':q})) or eval(m,{'p':p,'q':q})
        return eval(s.strip(),{'p':p,'q':q})
    assert all(ev(q,*v)==ev(a,*v) for v in itertools.product((True,False),repeat=2)),q
    return (r'Write the contrapositive of $%s$.' if 'to' in q else r'Write $%s$ in a simpler form, with no $\sim$ before brackets.')%q,D(a)
@g('m08-05')
def _(r):
    q,a=r.choice((('Every prime number is odd.','2 is prime and even'),('Every multiple of 5 ends in 5.','10 ends in 0'),('If $x^2=16$, then $x=4$.','$x=-4$'),('Every square number is even.','9 is odd'),('The sum of two odd numbers is odd.','$3+5=8$, which is even'),('Every even number is divisible by 4.','6 is not divisible by 4'),('If $ab=0$, then $a=0$.','$a=3$ and $b=0$'),(r'$\sqrt{x^2}=x$ for every number $x$.','$x=-3$: $\\sqrt{9}=3$, not $-3$')))
    return 'Give a counterexample: '+q,a
@g('s03-04')
def _(r):
    a,b=r.randint(1,9),r.randint(1,9);q,v=r.choice((('a+b+ab',a+b+a*b),('2a-b',2*a-b),('ab-a',a*b-a),('a^2+b',a*a+b),('3a+2b',3*a+2*b)));return r'$a\ast b=%s$. Find $%d\ast%d$.'%(q,a,b),D(v)
@g('s03-03')
def _(r): return r.choice((G['m08-05'],G['g053'],G['g052']))(r)
G['a111']=G['t09-02']
def make(code,n,seen=(),salt=''):
    """n different problems for a lesson, none already in `seen` (a set of normalized problems)"""
    if code not in G:return []
    r=random.Random(code+salt);o=[];s=set(seen);k=0
    while len(o)<n and k<400:
        k+=1;p=G[code](r)
        if not p or not p[0] or not p[1]:continue
        u=norm(p[0])
        if u in s:continue
        s.add(u);o.append((p[0],p[1]))
    return o
def norm(q): return re.sub(r'\\[;,!: ]|\\displaystyle|[\s${}.,:]|Solve(thesystem)?|Factor|Simplify|Find|Multiply|Expand|Evaluate|Differentiate','',re.sub(r'\\([dt]frac)',r'\\frac',q)).lower()
if __name__=='__main__':
    import sys
    for c in sorted(G):
        for i in range(60): 
            v=G[c](random.Random(i))
        for q,a in make(c,3): print(c,'|',q,'|',a)
    print(len(G),'makers',file=sys.stderr)
