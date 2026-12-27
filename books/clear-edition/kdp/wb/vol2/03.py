from api import *
# ---- read the printed LaTeX and solve it, so the check uses the problem itself ----
import re
x,y=symbols('x y',real=True)
def rd(s):
    for u,v in ((r'\dfrac',r'\frac'),(r'\tfrac',r'\frac'),(r'\left',''),(r'\right',''),(r'\cdot','*'),('{,}',''),(r'\ell','l'),(r'\pi','p'),(r'\,',''),(r'\;',''),('{-','{ -')): s=s.replace(u,v)
    s=s.replace(' ',''); s=re.sub(r'\|([^|]*)\|',r'@(\1)',s)
    while re.search(r'\\frac\{[^{}]*\}\{[^{}]*\}',s): s=re.sub(r'\\frac\{([^{}]*)\}\{([^{}]*)\}',r'((\1)/(\2))',s)
    s=re.sub(r'\\sqrt\{([^{}]*)\}',r'#(\1)',s).replace('{','(').replace('}',')').replace('^','**')
    s=re.sub(r'(?<=[0-9a-zA-Z)])(?=[a-zA-Z(@#])','*',s).replace('@','Abs').replace('#','sqrt')
    return sp.sympify(s,locals={c:symbols(c,real=True) for c in 'abcdefghijklmnopqrstuvwxyzABCDEFGHIKLMNOPQRSTUVWXYZ'},rational=True)
def sols(eq,v='x'):
    l,r=map(rd,eq.split('=')); d=sp.simplify(l-r)
    if d==0: return 'all'
    return sorted(solve(l-r,symbols(v,real=True)))
def tx(v): return re.sub(r'- \\dfrac',r'-\\dfrac',sp.latex(sp.nsimplify(v)).replace(r'\frac',r'\dfrac'))
def sv(k,eq,*r,v='x',pre='',post='',ans=None):
    """k = P or X; r = my own solutions, worked by hand; they must match what the printed equation gives"""
    g=sols(eq,v); want='all' if r==('all',) else sorted(map(sp.nsimplify,r))
    a=ans or ('all real numbers' if g=='all' else ' or '.join(f'${v}={tx(u)}$' for u in g) or 'no solution')
    if k is X: pre='Solve '; post='.'
    k(f'{pre}${eq}${post}',a,g==want)
def fm(k,eq,v,ans,note=''):
    g=sols(eq,v); k(f'Solve ${eq}$ for ${v}$.{note}',f'${v}={ans}$',len(g)==1 and simplify(g[0]-rd(ans))==0)


I=sp.Interval; oo=sp.oo; R_=S.Reals; no=S.EmptySet
OP={r'\leq':sp.Le,r'\geq':sp.Ge,'<':sp.Lt,'>':sp.Gt}
def one(s):
    """solution set of one printed inequality, with two or three parts"""
    t=[u.strip() for u in re.split(r'(\\leq|\\geq|<|>)',s)]; out=R_
    for i in range(1,len(t),2):
        r=OP[t[i]](rd(t[i-1]),rd(t[i+1])); r=simplify(r) if not r.has(sp.Abs) else r
        out=out & (R_ if r==True else no if r==False else sp.solve_univariate_inequality(r,x,relational=False))
    return out
def iset(q):
    q=q.replace('$','')
    if ' or ' in q: return sp.Union(*map(one,q.split(' or ')))
    return sp.Intersection(*map(one,q.split(' and ')))
def say(A):
    """the answer in words of the lesson: inequality and interval"""
    if A==no: return 'no solution'
    if A==R_: return r'all real numbers; $(-\infty,\infty)$'
    v=[]; w=[]
    for u in (A.args if isinstance(A,sp.Union) else [A]):
        l,r,lo,ro=u.args; L=l!=-oo; H=r!=oo
        v.append((tx(l)+('<' if lo else r'\leq ') if L and H else '')+'x'+(('<' if ro else r'\leq ')+tx(r) if H else ('>' if lo else r'\geq ')+tx(l)))
        w.append(('(' if lo else '[')+(tx(l) if L else r'-\infty')+','+(tx(r) if H else r'\infty')+(')' if ro else ']'))
    return ' or '.join(f'${a}$' for a in v)+'; $'+r'\cup '.join(w)+'$'
def nl(body): return r'\begin{tikzpicture}[x=.42cm,font=\tiny]\draw[semithick,<->,>=Stealth] (-8.7,0)--(8.7,0);\foreach \i in {-8,...,8}{\draw[semithick] (\i,.1)--(\i,-.1) node[below]{$\i$};}%s\end{tikzpicture}'%body
NL=r'\\[9pt]\hspace*{1.9em}'+nl('')
def iq(k,q,want,pre='',post=''):
    """want = my own solution set, worked by hand; the printed inequality must give the same"""
    if k is X: pre='Solve '; post='.'
    else: post=NL
    A=iset(q); k(pre+(q if '$' in q else f'${q}$')+post,say(A),A==want)

T('03-025',split=3)
R(r'Solve an inequality like an equation. \textbf{When you multiply or divide both sides by a negative number, reverse the sign.} \; $<$ and $>$: open circle, parenthesis. \; $\leq$ and $\geq$: closed circle, bracket.')
F(r'Solve: \; $-2x+9\leq3$. Write the answer in interval notation.', [
 (r'-2x\leq\blk', r'Subtract 9 from both sides.'),
 (r'x\geq\blk', r'Divide by $-2$. Reverse the sign.'),
 (r'{}[\blk,\infty)', r'Closed circle: use a bracket.'),
 (r'-2(5)+9=\blk', r'Check $x=5$: $-1\leq3$ is true.')], ['$-6$','3','3','$-1$'])
iq(P,r'x+6>2',I.open(-4,oo),pre=r'Solve and graph 1 to 9. Use interval notation.\\[3pt]\hspace*{1.9em}')
iq(P,r'4x\leq20',I(-oo,5))
iq(P,r'-3x>15',I.open(-oo,-5))
iq(P,r'\dfrac{x}{-2}\geq3',I(-oo,-6))
iq(P,r'2x-7\geq-1',I(3,oo))
iq(P,r'8-x<3',I.open(5,oo))
iq(P,r'4(x-1)\leq7x+2',I(-2,oo))
iq(P,r'\dfrac{3x+4}{2}<8',I.open(-oo,4))
iq(P,r'6x+1<6(x+2)',R_)
P(r'Write the inequality for this graph.\\[9pt]\hspace*{1.9em}'+nl(r'\draw[line width=2pt,-Stealth] (2,0)--(-8.9,0);\fill (2,0) circle[radius=3pt];'), r'$x\leq2$', 'hand: closed circle at 2, shaded left')
M(r'Tariq solved $5x>-20$ and wrote $x<-4$, because $-20$ is negative. What went wrong? Write the correct answer.', r'Tariq divided by 5, which is positive. Do not reverse the sign. $x>-4$', iset(r'5x>-20')==I.open(-4,oo))
W(r'An elevator can hold 1,200 pounds at most. The worker weighs 180 pounds. Each box weighs 60 pounds. Write an inequality. How many boxes can go with the worker?', r'$60n+180\leq1{,}200$; at most 17 boxes', iset(r'60x+180\leq1200')==I(-oo,17))
W(r'Leila has scores of 82, 91, and 79. The average of 4 tests must be at least 85. Write an inequality. What score does Leila need on test 4?', r'$\dfrac{82+91+79+x}{4}\geq85$; at least 88', iset(r'\frac{82+91+79+x}{4}\geq85')==I(88,oo))
iq(X,r'-4x\geq28',I(-oo,-7))
iq(X,r'3x+5<20',I.open(-oo,5))
iq(X,r'7-2x>1',I.open(-oo,3))

T('03-026',split=3)
R(r'Three parts: do the same thing to \textbf{all three parts}. Dividing by a negative reverses \textbf{both} signs. \; \textbf{And}: keep the overlap. \; \textbf{Or}: keep everything in either one.')
F(r'Solve: \; $-1<2x+3\leq9$', [
 (r'\blk<2x\leq\blk', r'Subtract 3 from all three parts.'),
 (r'\blk<x\leq\blk', r'Divide all three parts by 2.'),
 (r'(-2,3]', r'Leave out $-2$. Include 3.')], ['$-4$','6','$-2$','3'])
iq(P,r'2<x+5\leq8',I.Lopen(-3,3),pre=r'Solve and graph 1 to 10. Use interval notation.\\[3pt]\hspace*{1.9em}')
iq(P,r'-9\leq3x<6',I.Ropen(-3,2))
iq(P,r'-5\leq2x-1<7',I.Ropen(-2,4))
iq(P,r'-4<2-3x\leq8',I.Ropen(-2,2))
iq(P,r'-1\leq\dfrac{x+2}{2}\leq3',I(-4,4))
iq(P,r'$x-3>-5$ and $2x<10$',I.open(-2,5))
iq(P,r'$x+2<1$ and $4x\geq8$',no)
iq(P,r'$x+1<-2$ or $2x\geq4$',sp.Union(I.open(-oo,-3),I(2,oo)))
iq(P,r'$-3x\leq-12$ or $x-5<-6$',sp.Union(I.open(-oo,-1),I(4,oo)))
iq(P,r'$x>-3$ or $x+1<6$',R_)
M(r'Ana solved $-6<-2x<8$ and wrote $3<x<-4$. What went wrong? Write the correct answer.', r'Dividing by $-2$ reverses both signs: $3>x>-4$. So $-4<x<3$.', iset(r'-6<-2x<8')==I.open(-4,3))
W(r'Many vaccines must be stored from $2\degree$C to $8\degree$C. Use $C=\frac{5}{9}(F-32)$. Write a three-part inequality. Find the limits in Fahrenheit.', r'$2\leq\frac{5}{9}(F-32)\leq8$; from $35.6\degree$F to $46.4\degree$F', iset(r'2\leq\frac{5}{9}(x-32)\leq8')==I(Q(356,10),Q(464,10)))
W(r'The average of three pH tests of a pool must be from 7.2 to 7.8. The first two tests are 7.1 and 7.3. What can the third test be?', r'from 7.2 to 9.0', iset(r'7.2\leq\frac{7.1+7.3+x}{3}\leq7.8')==I(Q(72,10),9))
iq(X,r'-3<x-2\leq1',I.Lopen(-1,3))
iq(X,r'$x+4>6$ or $5x<-5$',sp.Union(I.open(-oo,-1),I.open(2,oo)))
iq(X,r'$2x>6$ and $x\leq9$',I.Lopen(3,9))

T('03-027',split=3)
R(r'Get the bars alone first. For $a>0$: \; $|X|<a$ becomes $-a<X<a$. \; $|X|>a$ becomes $X<-a$ or $X>a$. \; An absolute value is never negative.')
F(r'Solve: \; $2|x-1|-3\leq5$', [
 (r'2|x-1|\leq\blk', r'Add 3 to both sides.'),
 (r'|x-1|\leq\blk', r'Divide by 2. Now the bars are alone.'),
 (r'\blk\leq x-1\leq4', r'Less than is ``and\textquotesingle\textquotesingle: write three parts.'),
 (r'\blk\leq x\leq\blk', r'Add 1 to all three parts.')], ['8','4','$-4$','$-3$','5'])
iq(P,r'|x|<5',I.open(-5,5),pre=r'Solve and graph 1 to 9. Use interval notation.\\[3pt]\hspace*{1.9em}')
iq(P,r'|x|\geq2',sp.Union(I(-oo,-2),I(2,oo)))
iq(P,r'|x-2|\leq4',I(-2,6))
iq(P,r'|x+3|>1',sp.Union(I.open(-oo,-4),I.open(-2,oo)))
iq(P,r'|2x-1|<5',I.open(-2,3))
iq(P,r'|2x+4|\geq6',sp.Union(I(-oo,-5),I(1,oo)))
iq(P,r'|x|+2<6',I.open(-4,4))
iq(P,r'2|x+1|-3>5',sp.Union(I.open(-oo,-5),I.open(3,oo)))
iq(P,r'-2|x+1|+9\geq3',I(-4,2))
P(r'Solve: \; (a) $|x-6|<-4$ \quad (b) $|x+5|\geq-1$', r'(a) no solution; (b) all real numbers', iset(r'|x-6|<-4')==no and iset(r'|x+5|\geq-1')==R_)
M(r'Jun solved $|x+4|>2$ like this: \; $-2<x+4<2$, so $-6<x<-2$. What went wrong? Write the correct answer.', r'Greater than is ``or\textquotesingle\textquotesingle: two parts. $x+4<-2$ or $x+4>2$, so $x<-6$ or $x>-2$.', iset('|x+4|>2')==sp.Union(I.open(-oo,-6),I.open(-2,oo)))
W(r'A steel rod should be 25 mm wide. It may be off by 0.2 mm at most. Write an absolute value inequality for the width $w$. Find the limits.', r'$|w-25|\leq0.2$; from 24.8 mm to 25.2 mm', iset(r'|x-25|\leq0.2')==I(Q(248,10),Q(252,10)))
W(r'A greenhouse should be $70\degree$F. An alarm rings when the temperature is off by more than 3 degrees. Write an absolute value inequality. When does the alarm ring?', r'$|t-70|>3$; below $67\degree$F or above $73\degree$F', iset('|x-70|>3')==sp.Union(I.open(-oo,67),I.open(73,oo)))
iq(X,r'|x-5|<2',I.open(3,7))
iq(X,r'|x|-1\geq6',sp.Union(I(-oo,-7),I(7,oo)))
iq(X,r'|x+8|<-3',no)
