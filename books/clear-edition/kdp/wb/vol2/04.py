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

STR=r'\rule[-17pt]{0pt}{42pt}'   # room for a box inside a fraction
def fy(eq): return sols(eq,'y')[0]                                   # y from the equation of a line
def slope(p,q): return Q(q[1]-p[1])/Q(q[0]-p[0])
def lin(p,q): m=slope(p,q); return sp.nsimplify(m)*(x-p[0])+p[1]          # the line through two points
def ps(m,p): return sp.nsimplify(m)*(x-p[0])+p[1]                   # the line with slope m through p
def same(u,v): return simplify(u-v)==0
def on(eq,*pts): l,r=map(rd,eq.split('=')); return all(simplify((l-r).subs({x:sp.nsimplify(a),y:sp.nsimplify(b)}))==0 for a,b in pts)
def cuts(eq): l,r=map(rd,eq.split('=')); d=l-r; return sorted(solve(d.subs(y,0),x)),sorted(solve(d.subs(x,0),y))   # x-intercepts, y-intercepts
def ev(f,v): return simplify(rd(f).subs(x,rd(v) if isinstance(v,str) else sp.nsimplify(v)))
def arc(f,u,v): return (ev(f,v)-ev(f,u))/(sp.nsimplify(v)-sp.nsimplify(u))   # average rate of change
def gr(n,body,s=.3):
    """a printed graph: axes from -n to n, with body drawn on it"""
    t=''.join(r'\node[below,font=\tiny,inner sep=1.5pt] at (%d,0){$%d$};\node[left,font=\tiny,inner sep=1.5pt] at (0,%d){$%d$};'%(i,i,i,i) for i in range(-n,n+1) if i%2==0 and i)
    return r'\begin{tikzpicture}[x=%scm,y=%scm]\draw[black!30,thin] (-%d,-%d) grid[step=1] (%d,%d);\draw[semithick,<->,>=Stealth] (-%d.6,0)--(%d.6,0) node[right]{\scriptsize$x$};\draw[semithick,<->,>=Stealth] (0,-%d.6)--(0,%d.6) node[above]{\scriptsize$y$};%s%s\end{tikzpicture}'%((s,s)+(n,)*8+(t,body))
def cv(e,u,v): return r'\draw[very thick] plot[domain=%s:%s,samples=60] (\x,{%s});'%(u,v,e)
def dot(*p): return ''.join(r'\fill (%s,%s) circle[radius=2pt];'%q for q in p)
def odot(*p): return ''.join(r'\draw[thick,fill=white] (%s,%s) circle[radius=2.2pt];'%q for q in p)
GRID=r'\\[4pt]\hspace*{1.9em}\grid[.33]{6}'

BL=r'\\[4pt]\hspace*{1.9em}\grid[.28]{6}'                      # blank grid to draw on
def cs(*e): return r'$\begin{cases}'+r'\\'.join(e)+r'\end{cases}$'
def sysol(*e):
    s=solve([rd(l)-rd(r) for l,r in(u.split('=') for u in e)],[x,y],dict=True)
    if not s: return 'none'
    return (s[0][x],s[0][y]) if len(s[0])==2 and not any(v.free_symbols for v in s[0].values()) else 'many'
def sy(k,e1,e2,want,pre='Solve: ',post=''):
    """want = my own answer; the printed system must give the same"""
    g=sysol(e1,e2); a={'none':'no solution','many':'infinitely many solutions'}.get(g) if isinstance(g,str) else f'$({tx(g[0])},{tx(g[1])})$'
    k(pre+cs(e1,e2)+post,a,g==(want if isinstance(want,str) else tuple(map(sp.nsimplify,want))))
def ok(q,p):
    """is the point p a solution of every printed inequality in q?"""
    q=[q] if isinstance(q,str) else q; out=[]
    for s in q:
        t=re.split(r'(\\leq|\\geq|<|>)',s)
        out+=[bool(OP[t[i]](rd(t[i-1]).subs({x:sp.nsimplify(p[0]),y:sp.nsimplify(p[1])}),rd(t[i+1]).subs({x:sp.nsimplify(p[0]),y:sp.nsimplify(p[1])}))) for i in range(1,len(t),2)]
    return all(out)
def corners(*q):
    """corner points of the region, by crossing every pair of boundaries and testing"""
    e=[]
    for s in q:
        t=re.split(r'(\\leq|\\geq|<|>)',s); e+=[rd(t[i-1])-rd(t[i+1]) for i in range(1,len(t),2)]
    o=set()
    for a,b in itertools.combinations(e,2):
        s=solve([a,b],[x,y],dict=True)
        if s and len(s[0])==2 and all(v.is_number for v in s[0].values()):
            p=(s[0][x],s[0][y])
            if ok(list(q),p): o.add(p)
    return o
def best(f,pts): v={p:rd(f).subs({x:p[0],y:p[1]}) for p in pts}; lo,hi=min(v.values()),max(v.values()); return (lo,[p for p in v if v[p]==lo]),(hi,[p for p in v if v[p]==hi])
def HP(n,m,b,up):   # path of a half-plane; m=None means the line x=b, up=True means right
    if m is None: return '(%s,-%d) rectangle (%d,%d)'%(b,n,n if up else -n,n)
    k=9*n if up else -9*n; return '(-%d,%s)--(%d,%s)--(%d,%d)--(-%d,%d)--cycle'%(n,float(-m*n+b),n,float(m*n+b),n,k,n,k)
def rg(n,*h,s=.34):
    """graph of a region: h = (m, b, up, solid), with the overlap shaded"""
    c=r'\begin{scope}\clip (-%d,-%d) rectangle (%d,%d);'%((n,)*4)
    c+=r'\begin{scope}'+''.join(r'\clip %s;'%HP(n,m,b,u) for m,b,u,_ in h[1:])+r'\fill[black,opacity=.22] %s;\end{scope}'%HP(n,*h[0][:3])
    for m,b,u,so in h: c+=r'\draw[very thick%s] %s;'%('' if so else ',dashed','(%s,-%d)--(%s,%d)'%(b,n,b,n) if m is None else '(-%d,%s)--(%d,%s)'%(n,float(-m*n+b),n,float(m*n+b)))
    return gr(n,c+r'\end{scope}'+''.join(dot((0,b)) for m,b,u,_ in h if m),s)
QG=r'\\[4pt]\hspace*{1.9em}\begin{tikzpicture}[x=.5cm,y=.5cm]\draw[black!30,thin] (0,0) grid[step=1] (8,8);\draw[semithick,->,>=Stealth] (0,0)--(8.6,0) node[right]{\scriptsize$x$};\draw[semithick,->,>=Stealth] (0,0)--(0,8.6) node[above]{\scriptsize$y$};\foreach \i in {2,4,6,8}{\node[below,font=\tiny] at (\i,0){\i};\node[left,font=\tiny] at (0,\i){\i};}\end{tikzpicture}'

T('04-028',split=2)
R(r'Graph both lines. The point where the lines cross is the solution. Check it in \textbf{both} equations. \; Same slope, different $y$-intercepts: no solution. \; Same line: infinitely many solutions.')
F(r'Is $(-2,1)$ the solution? \; '+cs('y=x+3','y=-2x-3'), [
 (r'1=\blk+3', r'Put $x=-2$, $y=1$ into the first equation. True.'),
 (r'1=-2(\blk)-3', r'Put them into the second equation.'),
 (r'1=\blk-3', r'Multiply. True. Both are true, so the answer is yes.')], ['$-2$','$-2$','4'])
P(r'Is $(2,5)$ a solution? '+cs('y=3x-1','x+y=7'), r'yes', on('y=3x-1',(2,5)) and on('x+y=7',(2,5)))
P(r'Is $(4,1)$ a solution? '+cs('x-y=3','x+2y=5'), r'no; $4+2=6$, not 5', on('x-y=3',(4,1)) and not on('x+2y=5',(4,1)))
G=r'Solve by graphing: '
sy(P,'y=x-1','y=-x+5',(3,2),G,BL)
sy(P,'y=2x+2','y=-x-1',(-1,0),G,BL)
sy(P,r'y=-\tfrac{1}{2}x+3','y=x-3',(4,1),G,BL)
sy(P,'x+y=2','x-y=6',(4,-2),G,BL)
HM='How many solutions? '
sy(P,'y=3x+2','y=3x-1','none',HM)
sy(P,'y=x-4','3x-3y=12','many',HM)
P(HM+cs('y=5x+1','y=-5x+1'), r'one solution', sysol('y=5x+1','y=-5x+1')==(0,1))
P(r'For what value of $m$ does this system have no solution? '+cs('y=mx-2','y=5x+3'), r'$m=5$', sysol('y=5x-2','y=5x+3')=='none')
M(r'Ibrahim says that '+cs('y=4x+2','8x-2y=-4')+r' has no solution, because both slopes are 4. What went wrong? Write the correct answer.', r'The $y$-intercepts are also the same: $y=4x+2$ both times. It is the same line, so there are infinitely many solutions.', sysol('y=4x+2','8x-2y=-4')=='many')
W(r'Candle A is 8 cm tall and burns 2 cm per hour. Candle B is 5 cm tall and burns 1 cm per hour. Write an equation for each height $y$ after $x$ hours. When are the heights equal?', r'$y=8-2x$ and $y=5-x$; after 3 hours, at 2 cm', sysol('y=8-2x','y=5-x')==(3,2))
W(r'Pool A costs \$20 to join and \$10 per visit. Pool B costs \$15 per visit. Write an equation for each cost $y$ for $x$ visits. Where do the lines cross? What does it mean?', r'$y=10x+20$ and $y=15x$; $(4,60)$: 4 visits cost \$60 at both', sysol('y=10x+20','y=15x')==(4,60))
X(r'Is $(1,3)$ a solution? '+cs('y=3x','x+y=5'), r'no', not on('x+y=5',(1,3)))
sy(X,'y=2x+7','y=2x','none',HM)
X(r'Where do the lines $y=x$ and $y=-x+8$ cross?', r'$(4,4)$', sysol('y=x','y=-x+8')==(4,4))

T('04-029',split=3)
R(r'\textbf{1.} Get one variable alone. \textbf{2.} Substitute it into the \textbf{other} equation. \textbf{3.} Solve. \textbf{4.} Put that value back to find the other variable. \textbf{5.} Check.')
F(r'Solve: '+cs('y=2x-5','3x-y=9'), [
 (r'3x-(2x-\blk)=9', r'Replace $y$. Keep the parentheses.'),
 (r'3x-2x+\blk=9', r'The minus sign changes both signs.'),
 (r'x=\blk', r'Combine like terms. Subtract 5.'),
 (r'y=2(\blk)-5=\blk', r'Put $x$ into $y=2x-5$.')], ['5','5','4','4','3'])
sy(P,'y=x+5','2x+y=14',(3,8))
sy(P,'y=4x','y=x+9',(3,12))
sy(P,'x=3y-2','2x+y=10',(4,2))
sy(P,'y=2x-7','3x+2y=14',(4,1))
sy(P,'x+y=9','3x-y=7',(4,5))
sy(P,'x-4y=3','2x+3y=17',(7,1))
sy(P,'3x+y=2','5x+2y=1',(3,-7))
sy(P,'y=2x','6x-y=2',(Q(1,2),1))
sy(P,'y=5x+2','10x-2y=3','none')
sy(P,'x=4-2y','3x+6y=12','many')
M(r'Chen solved '+cs('y=x+3','2x+y=12')+r' and got $2x+x+3=12$, so $x=3$. Chen says that the solution is 3. What went wrong? Write the correct answer.', r'Chen stopped too soon. The solution is a point. $y=3+3=6$, so the solution is $(3,6)$.', sysol('y=x+3','2x+y=12')==(3,6))
W(r'A 30-foot rope is cut into two pieces. One piece is 6 feet longer than the other. Write a system. How long is each piece?', r'$x+y=30$ and $x=y+6$; 18 feet and 12 feet', sysol('x+y=30','x=y+6')==(18,12))
W(r'Two angles add to $90\degree$. One angle is 4 times the other. Write a system. Find both angles.', r'$x+y=90$ and $x=4y$; $72\degree$ and $18\degree$', sysol('x+y=90','x=4y')==(72,18))
sy(X,'y=x-1','x+y=11',(6,5))
sy(X,'y=3x','2x+y=20',(4,12))
sy(X,'x=y+2','3x+y=14',(4,2))

T('04-030',split=3)
R(r'\textbf{1.} Line up the terms. \textbf{2.} Multiply \textbf{every} term, if needed, so one variable has opposite coefficients. \textbf{3.} Add the equations. \textbf{4.} Solve. \textbf{5.} Put that value back.')
F(r'Solve: '+cs('3x+2y=13','x-4y=-5'), [
 (r'6x+4y=\blk', r'Multiply every term of equation 1 by 2.'),
 (r'\blk x=21', r'Add equation 2. $+4y$ and $-4y$ cancel.'),
 (r'x=\blk', r'Divide.'),
 (r'3(3)+2y=13 \;\longrightarrow\; y=\blk', r'Put $x=3$ into equation 1.')], ['26','7','3','2'])
sy(P,'x+y=12','x-y=6',(9,3))
sy(P,'4x-y=10','2x+y=8',(3,2))
sy(P,'-3x+2y=1','3x+4y=11',(1,2))
sy(P,'6x+y=15','2x+y=7',(2,3))
sy(P,'3x+5y=4','3x-2y=11',(3,-1))
sy(P,'x+2y=8','3x-y=3',(2,3))
sy(P,'2x+3y=12','5x-6y=3',(3,2))
sy(P,'3x+4y=2','2x+3y=1',(2,-1))
sy(P,'5x+2y=4','3x-5y=21',(2,-3))
sy(P,'4x-6y=3','-2x+3y=5','none')
M(r'Rosa solved '+cs('5x+y=11','2x+y=5')+r' by adding. Rosa wrote $7x=16$. What went wrong? Write the correct answer.', r'$y+y=2y$, so $y$ does not cancel. Multiply equation 2 by $-1$, then add: $3x=6$. The solution is $(2,1)$.', sysol('5x+y=11','2x+y=5')==(2,1))
W(r'A concert sold 200 tickets for \$1,330. Adult tickets cost \$8. Student tickets cost \$5. How many of each were sold?', r'110 adult tickets and 90 student tickets', sysol('x+y=200','8x+5y=1330')==(110,90))
W(r'An old Chinese math book, the \emph{Sunzi Suanjing}, has this problem. A cage holds chickens and rabbits. There are 35 heads and 94 feet. How many of each?', r'23 chickens and 12 rabbits', sysol('x+y=35','2x+4y=94')==(23,12))
sy(X,'x+y=13','x-y=5',(9,4))
sy(X,'2x+y=9','x+y=5',(4,1))
sy(X,'x+3y=10','2x-3y=2',(4,2))

T('04-031',split=3)
R(r'$\textbf{rate}\times\textbf{amount}=\textbf{pure part}$. Write two equations: one adds the \textbf{amounts}, one adds the \textbf{pure parts}. Water adds 0. A pure ingredient is 100\%.')
F(r'How many liters of 10\% acid and 40\% acid make 30 liters of 20\% acid?', [
 (r'x+y=30, \quad 0.10x+0.40y=\blk', r'Liters. Then acid: $0.20\times30$.'),
 (r'x+4y=\blk', r'Multiply the acid equation by 10.'),
 (r'\blk y=30, \quad y=\blk', r'Subtract $x+y=30$. Then divide.'),
 (r'x=30-10=\blk', r'20 L of 10\% and 10 L of 40\%.')], ['6','60','3','10','20'])
P(r'How much acid is in 60 liters of a 35\% acid solution?', r'21 L', Q(35,100)*60==21)
P(r'Mix 20 liters of 10\% acid with 30 liters of 60\% acid. What is the concentration?', r'40\%', (Q(1,10)*20+Q(6,10)*30)/50==Q(4,10))
P(r'How many liters of 20\% acid and 60\% acid make 40 liters of 50\% acid?', r'10 L of 20\%, 30 L of 60\%', sysol('x+y=40','0.2x+0.6y=20')==(10,30))
P(r'How many liters of 15\% salt water and 40\% salt water make 50 liters of 30\% salt water?', r'20 L of 15\%, 30 L of 40\%', sysol('x+y=50','0.15x+0.4y=15')==(20,30))
P(r'How many liters of a 10\% solution must be mixed with 8 liters of a 50\% solution to make a 20\% solution?', r'24 L', sols('0.1x+4=0.2(x+8)')==[24])
P(r'How much water must be added to 30 mL of a 40\% solution to make a 15\% solution?', r'50 mL', sols('12=0.15(30+x)')==[50])
P(r'How much pure acid must be added to 18 liters of a 10\% solution to make a 40\% solution?', r'9 L', sols('1.8+x=0.4(18+x)')==[9])
P(r'A tank holds 12 liters of a 60\% acid solution. How much must be drained and replaced with water to make a 45\% solution?', r'3 L', sols('0.6(12-x)=0.45*12')==[3])
P(r'Rice worth \$3 per pound is mixed with rice worth \$5 per pound to make 10 pounds worth \$3.60 per pound. How many pounds of each?', r'7 lb at \$3, 3 lb at \$5', sysol('x+y=10','3x+5y=36')==(7,3))
P(r'\$7,000 is invested, part at 3\% and the rest at 8\% simple interest. The interest after one year is \$360. How much is at each rate?', r'\$4,000 at 3\%, \$3,000 at 8\%', sysol('x+y=7000','0.03x+0.08y=360')==(4000,3000))
M(r'Kai mixes 5 liters of 20\% acid with 15 liters of 60\% acid. Kai says that the mix is 40\%, half way between. What went wrong? Write the correct answer.', r'The amounts are not equal. Add the pure acid: $1+9=10$ L in 20 L. The mix is 50\%.', (Q(2,10)*5+Q(6,10)*15)/20==Q(1,2))
W(r'A dairy mixes milk with 1\% fat and milk with 4\% fat. It needs 12 gallons of milk with 2\% fat. How many gallons of each?', r'8 gallons of 1\%, 4 gallons of 4\%', sysol('x+y=12','x+4y=24')==(8,4))
W(r'A jeweler has metal that is 50\% silver and metal that is 90\% silver. How many grams of each make 20 grams that is 80\% silver?', r'5 g of 50\%, 15 g of 90\%', sysol('x+y=20','0.5x+0.9y=16')==(5,15))
X(r'How much salt is in 80 grams of a 5\% salt mixture?', r'4 g', Q(5,100)*80==4)
X(r'Mix 10 L of 20\% acid with 30 L of 40\% acid. Find the concentration.', r'35\%', (2+12)/Q(40)==Q(35,100))
X(r'How much water turns 10 L of 30\% acid into 20\% acid?', r'5 L', sols('3=0.2(10+x)')==[5])

T('04-032',split=3)
R(r'\textbf{1.} Graph the boundary line: \textbf{solid} for $\leq$ or $\geq$, \textbf{dashed} for $<$ or $>$. \textbf{2.} Test a point that is not on the line. \textbf{3.} True: shade the side with the test point. False: shade the other side.')
F(r'Graph $2x+y<4$. \; Find the boundary and test a point.', [
 (r'2x+0=4 \;\longrightarrow\; (\blk,0)', r'Put in $y=0$.'),
 (r'2(0)+y=4 \;\longrightarrow\; (0,\blk)', r'Put in $x=0$. The sign is $<$, so the line is dashed.'),
 (r'2(0)+0=\blk, \quad 0<4', r'Test $(0,0)$. True. Shade the side with $(0,0)$.')], ['2','4','0'])
def bd(q,a,pts,yes):
    """boundary goes through pts, and the point yes is on the shaded side"""
    e=re.sub(r'\\leq|\\geq|<|>','=',q); P(f'Graph ${q}$.'+BL,a,on(e,*pts) and ok(q,yes) and not on(e,yes))
P(r'Is $(1,2)$ a solution of $y>3x-2$?', r'yes; $2>1$', ok('y>3x-2',(1,2)))
P(r'Is $(4,-1)$ a solution of $2x+3y<5$?', r'no; 5 is not less than 5', not ok('2x+3y<5',(4,-1)) and 2*4-3==5)
bd(r'y>2x+2',r'dashed line through $(0,2)$ and $(-1,0)$, shade above',[(0,2),(-1,0)],(0,5))
bd(r'y\leq-x+1',r'solid line through $(0,1)$ and $(1,0)$, shade below',[(0,1),(1,0)],(0,0))
bd(r'y\geq\tfrac{1}{2}x-2',r'solid line through $(0,-2)$ and $(4,0)$, shade above',[(0,-2),(4,0)],(0,0))
bd(r'x+2y<4',r'dashed line through $(4,0)$ and $(0,2)$, shade below',[(4,0),(0,2)],(0,0))
bd(r'3x-y\leq3',r'solid line through $(1,0)$ and $(0,-3)$, shade above',[(1,0),(0,-3)],(0,0))
bd(r'-y>x-3',r'dashed line $y=-x+3$, shade below',[(0,3),(3,0)],(0,0))
bd(r'y<-2',r'dashed line $y=-2$, shade below',[(0,-2),(3,-2)],(0,-4))
bd(r'x\geq2',r'solid line $x=2$, shade right',[(2,0),(2,3)],(4,0))
M(r'To graph $-2y<6x+4$, Selim writes $y<-3x-2$. What went wrong? Write the correct inequality.', r'Dividing by $-2$ turns the sign: $y>-3x-2$.', all(ok('-2y<6x+4',(a,b))==ok('y>-3x-2',(a,b)) for a in range(-4,5) for b in range(-4,5)))
W(r'A cart can carry 1,000 kg at most. Large boxes weigh 40 kg and small boxes weigh 25 kg. Write an inequality for $x$ large and $y$ small boxes. Can the cart carry 15 large and 18 small boxes?', r'$40x+25y\leq1{,}000$; no, $600+450=1{,}050$', not ok(r'40x+25y\leq1000',(15,18)) and 40*15+25*18==1050)
X(r'Is $(0,0)$ a solution of $3x-4y>-5$?', r'yes', ok('3x-4y>-5',(0,0)))
X(r'Is the boundary of $y\leq7x-1$ solid or dashed?', r'solid', 'hand: the sign includes equal')
X(r'Solve $x-y<6$ for $y$.', r'$y>x-6$', all(ok('x-y<6',(a,b))==ok('y>x-6',(a,b)) for a in range(-4,9) for b in range(-4,5)))

T('04-033',split=2,cols=3)
R(r'Read $b$ and $m$. The boundary is $y=mx+b$. \; Shaded above: $>$ or $\geq$. Shaded below: $<$ or $\leq$. \; A \textbf{solid} line needs ``or equal to.\textquotesingle\textquotesingle{} \; Check with a shaded point.')
F(r'A solid line goes through $(0,2)$ and $(3,-4)$. The point $(0,0)$ is shaded. Write the inequality.', [
 (r'b=\blk', r'The line crosses the $y$-axis at $(0,2)$.'),
 (r'm=\dfrac{-4-2}{3-0}=\blk'+STR, r'Slope from two points.'),
 (r'0\leq\blk', r'$(0,0)$ must be true, so use $\leq$.'),
 (r'y\leq\blk x+2', r'Solid line: ``or equal to\textquotesingle\textquotesingle')], ['2','$-2$','2','$-2$'])
def wg(m,b,up,so,ans,first=''):
    s={(1,1):r'\geq',(1,0):'>',(0,1):r'\leq',(0,0):'<'}[(int(up),int(so))]      # the sign the picture shows
    g=rd(ans.split(s)[1]) if s in ans else None; want=sp.nsimplify(b) if not m else sp.nsimplify(m)*x+sp.nsimplify(b)
    P((first or r'\mbox{}\\[3pt]')+rg(5,(m,b,up,so)),f'${ans}$',g is not None and same(g,want) and ans[0]==('x' if m is None else 'y'))
wg(1,-2,1,0,'y>x-2',r'Write each inequality.\\[3pt]')
wg(-1,1,0,1,r'y\leq-x+1',r'\mbox{}\\[3pt]')
wg(3,-1,1,1,r'y\geq3x-1',r'\mbox{}\\[3pt]')
wg(2,3,0,0,r'y<2x+3')
wg(Q(-1,2),2,0,1,r'y\leq-\tfrac{1}{2}x+2')
wg(-3,2,1,0,r'y>-3x+2')
wg(Q(2,3),-1,1,1,r'y\geq\tfrac{2}{3}x-1')
wg(0,3,0,0,'y<3')
wg(None,1,1,1,r'x\geq1')
P(r'A dashed line goes through $(0,5)$ and $(5,0)$. The point $(0,0)$ is shaded. Write the inequality.', r'$y<-x+5$', same(lin((0,5),(5,0)),5-x) and ok('y<-x+5',(0,0)))
P(r'A solid line goes through $(0,-3)$ and $(2,1)$. The point $(0,0)$ is shaded. Write the inequality.', r'$y\geq2x-3$', same(lin((0,-3),(2,1)),2*x-3) and ok(r'y\geq2x-3',(0,0)))
P(r'A solid line goes through $(2,2)$ and $(4,3)$. The point $(0,0)$ is shaded. Write the inequality.', r'$y\leq\frac{1}{2}x+1$', same(lin((2,2),(4,3)),x/2+1) and ok(r'y\leq\frac{1}{2}x+1',(0,0)))
M(r'A graph has a dashed line through $(0,-1)$ and $(1,0)$. It is shaded above. Olga writes $y\geq x-1$. What went wrong? Write the correct answer.', r'A dashed line is not part of the solution, so use $>$: $y>x-1$.', same(lin((0,-1),(1,0)),x-1) and ok('y>x-1',(0,0)))
W(r'A graph shows how many large crates $x$ and small crates $y$ a boat can carry. A solid line goes through $(0,12)$ and $(8,0)$. The point $(0,0)$ is shaded. Write the inequality. Can the boat carry 4 large and 7 small crates?', r'$y\leq-\frac{3}{2}x+12$; no, $7$ is more than $-\frac{3}{2}(4)+12=6$', same(lin((0,12),(8,0)),12-3*x/2) and not ok(r'y\leq-\frac{3}{2}x+12',(4,7)))
X(r'$y=4x-1$ is dashed and shaded above. Write the inequality.', r'$y>4x-1$', 'hand: dashed and above means >')
X(r'$y=-2x+9$ is solid and shaded below. Write the inequality.', r'$y\leq-2x+9$', 'hand: solid and below means at most')
X(r'The line $x=-4$ is dashed and shaded left. Write the inequality.', r'$x<-4$', 'hand: dashed and left means <')

T('04-034',split=3)
R(r'Graph each inequality on the same axes. The solution is the \textbf{overlap}: the part shaded by all of them. Test one point in that part. It must make \textbf{every} inequality true.')
F(r'A region is $x\geq0$, $y\geq0$, $2x+y\leq6$. Is $(1,3)$ in it? Find where the slanted line crosses each axis.', [
 (r'2(\blk)+3=\blk, \quad 5\leq6', r'Test $(1,3)$. True. Also $1\geq0$ and $3\geq0$. Yes.'),
 (r'2x+0=6 \;\longrightarrow\; (\blk,0)', r'Put in $y=0$.'),
 (r'2(0)+y=6 \;\longrightarrow\; (0,\blk)', r'Put in $x=0$. The region is a triangle.')], ['1','5','3','6'])
def gs(a,cross,yes,*q,pre='Graph: '):
    e=[re.sub(r'\\leq|\\geq|<|>','=',u) for u in q]; P(pre+cs(*q)+BL,a,sysol(*e[:2])==cross and ok(list(q),yes))
P(r'Is $(2,4)$ a solution? '+cs(r'x+y\leq7','y>x'), r'yes', ok([r'x+y\leq7','y>x'],(2,4)))
P(r'Is $(-1,3)$ a solution? '+cs('y<2x+6',r'y\geq-x+3'), r'no; 3 is not $\geq4$', ok('y<2x+6',(-1,3)) and not ok(r'y\geq-x+3',(-1,3)))
gs(r'on or above $y=x-2$ and on or below $y=2$; the lines cross at $(4,2)$',(4,2),(0,0),r'y\geq x-2',r'y\leq2')
gs(r'below dashed $y=x+3$ and above dashed $y=-x+1$; the lines cross at $(-1,2)$',(-1,2),(2,2),'y<x+3','y>-x+1')
gs(r'on or below $y=-x+2$ and on or right of $x=-1$; the lines cross at $(-1,3)$',(-1,3),(0,0),r'y\leq-x+2',r'x\geq-1')
gs(r'below dashed $2x+y=4$ and on or above solid $y=x+1$; the lines cross at $(1,2)$',(1,2),(0,2),'2x+y<4',r'y\geq x+1')
def gc(a,want,*q): P(r'Graph. Name the corners. \\[2pt]\hspace*{1.9em}'+cs(*q)+BL,a,corners(*q)==want)
gc(r'$(0,0)$, $(4,0)$, $(0,4)$',{(0,0),(4,0),(0,4)},r'x\geq0',r'y\geq0',r'x+y\leq4')
gc(r'$(0,1)$, $(0,5)$, $(4,5)$',{(0,1),(0,5),(4,5)},r'x\geq0',r'y\leq5',r'y\geq x+1')
P(r'Write the system.\\[3pt]\hspace*{1.9em}'+rg(5,(1,2,0,1),(0,-1,1,1)), r'$y\leq x+2$ and $y\geq-1$', 'hand: solid line through (0,2), slope 1, shaded below; solid line y=-1, shaded above')
P(r'Write the system.\\[3pt]\hspace*{1.9em}'+rg(5,(-1,1,1,0),(None,3,0,1)), r'$y>-x+1$ and $x\leq3$', 'hand: dashed line through (0,1), slope -1, shaded above; solid line x=3, shaded left')
M(r'The lines $x+y=6$ and $y=3$ cross at $(3,3)$. Bruno says that $(3,3)$ is a solution of this system: '+cs(r'x+y\leq6','y<3')+r'What went wrong? Write the correct answer.', r'No. $3<3$ is false. The line $y=3$ is dashed, so points on it do not count.', not ok([r'x+y\leq6','y<3'],(3,3)))
W(r'Amara works $x$ hours as a tutor for \$15 per hour and $y$ hours in a store for \$12 per hour. Amara can work 20 hours at most and needs at least \$240. Write the system. Do 10 hours of tutoring and 8 hours in the store work?', r'$x+y\leq20$, $15x+12y\geq240$, $x\geq0$, $y\geq0$; yes, 18 hours and \$246', ok([r'x+y\leq20',r'15x+12y\geq240'],(10,8)) and 150+96==246)
X(r'Is $(0,2)$ a solution? '+cs('y>x',r'y\leq1'), r'no', not ok(['y>x',r'y\leq1'],(0,2)))
X(r'Is $(3,1)$ a solution? '+cs('x-y>1',r'x+y\leq4'), r'yes', ok(['x-y>1',r'x+y\leq4'],(3,1)))
X(r'Where do $y=x+1$ and $x=2$ cross?', r'$(2,3)$', sysol('y=x+1','x=2')==(2,3))

T('04-035',split=3)
R(r'Parallel boundaries have the same slope. There are three cases. Shadings face each other: a \textbf{strip}. Same way: \textbf{one half-plane}. Away from each other: \textbf{no solution}.')
F(r'Describe the solution of '+cs(r'2x-y\leq3',r'4x-2y\geq-2'), [
 (r'y\geq2x-\blk', r'Get $y$ alone. Divide by $-1$. Turn the sign.'),
 (r'y\leq2x+\blk', r'Same way: divide by $-2$. Same slope: parallel.'),
 (r'0\geq-3, \quad 0\leq\blk', r'Test $(0,0)$. Both are true: a strip.')], ['3','1','1'])
box=[(Q(a,2),Q(b,2)) for a in range(-16,17) for b in range(-16,17)]
def eqv(p,q): return all(ok(p,u)==ok(q,u) for u in box)
def never(*q): return not any(ok(list(q),u) for u in box)
P(r'Graph: '+cs(r'y\geq-2','y<1')+BL, r'horizontal strip $-2\leq y<1$; solid line at $-2$, dashed line at 1', ok([r'y\geq-2','y<1'],(0,0)) and eqv([r'y\geq-2','y<1'],[r'-2\leq y<1']))
P(r'Graph $-1\leq x\leq3$ and $-2\leq y\leq4$. Name the corners.'+BL, r'$(-1,-2)$, $(3,-2)$, $(3,4)$, $(-1,4)$', corners(r'-1\leq x\leq3',r'-2\leq y\leq4')=={(-1,-2),(3,-2),(3,4),(-1,4)})
P(r'Write as one inequality, or ``no solution.\textquotesingle\textquotesingle\\[2pt]\hspace*{1.9em}'+cs(r'x\leq3',r'x\leq-1'), r'$x\leq-1$', eqv([r'x\leq3',r'x\leq-1'],[r'x\leq-1']))
P(r'Write as one inequality, or ``no solution.\textquotesingle\textquotesingle\\[2pt]\hspace*{1.9em}'+cs('x>1','x<-2'), r'no solution', never('x>1','x<-2'))
P(r'Graph: '+cs(r'y\geq x-3',r'y\leq x+1')+BL, r'strip between solid $y=x-3$ and solid $y=x+1$', ok([r'y\geq x-3',r'y\leq x+1'],(0,0)) and fy('y=x-3').diff(x)==fy('y=x+1').diff(x))
P(r'Graph: '+cs(r'y\geq-2x+1',r'y\geq-2x+4')+BL, r'$y\geq-2x+4$: on or above the higher line', eqv([r'y\geq-2x+1',r'y\geq-2x+4'],[r'y\geq-2x+4']))
P(r'Strip, half-plane, or no solution? '+cs('y>3x+2','y<3x-4'), r'no solution', never('y>3x+2','y<3x-4'))
P(r'Strip, half-plane, or no solution? '+cs(r'x+y\leq4',r'3x+3y\geq3'), r'strip between $x+y=1$ and $x+y=4$', eqv([r'3x+3y\geq3'],[r'x+y\geq1']) and ok([r'x+y\leq4',r'3x+3y\geq3'],(1,1)))
P(r'Find the area of the region $0\leq x\leq6$ and $-1\leq y\leq3$.\\[44pt]\hspace*{1.9em}For which $c$ is there a solution?\\[2pt]\hspace*{1.9em}'+cs(r'y\geq2x-1',r'y\leq2x+c'), r'24 square units; $c\geq-1$', (6-0)*(3+1)==24 and never(r'y\geq2x-1',r'y\leq2x-1.5') and ok([r'y\geq2x-1',r'y\leq2x-1'],(0,-1)))
P(r'Write the system for the strip.\\[3pt]\hspace*{1.9em}'+rg(5,(-1,2,0,0),(-1,-2,1,1)), r'$y<-x+2$ and $y\geq-x-2$', 'hand: upper line dashed through (0,2), lower line solid through (0,-2), both slope -1')
M(r'Tala says that '+cs(r'y\geq x+2',r'y\leq x-1')+r' is a strip, because the lines are parallel. What went wrong? Write the correct answer.', r'The shadings face away from each other: above the upper line and below the lower line. There is no solution.', never(r'y\geq x+2',r'y\leq x-1'))
W(r'A greenhouse must be from $60\degree$F to $80\degree$F, with humidity from 50\% to 70\%. Let $x$ be the temperature and $y$ the humidity. Write the constraints. Name the corners of the region.', r'$60\leq x\leq80$, $50\leq y\leq70$; $(60,50)$, $(80,50)$, $(80,70)$, $(60,70)$', corners(r'60\leq x\leq80',r'50\leq y\leq70')=={(60,50),(80,50),(80,70),(60,70)})
X(r'Strip, half-plane, or no solution? '+cs('y>5','y<2'), r'no solution', never('y>5','y<2'))
X(r'Find the area of the region $-3\leq x\leq2$ and $1\leq y\leq7$.', r'30 square units', (2+3)*(7-1)==30)
X(r'Are $y=4x+1$ and $8x-2y=6$ parallel?', r'yes; both slopes are 4', fy('y=4x+1').diff(x)==fy('8x-2y=6').diff(x)==4)

T('04-036',split=3)
R(r'Each corner is where two boundary lines cross. Solve those two equations. Keep the point only if it makes \textbf{every} constraint true.')
F(r'Find the corners: $x\geq0$, $y\geq0$, $x+y\leq9$, $2x+y\leq14$', [
 (r'(2x+y)-(x+y)=14-9 \;\longrightarrow\; x=\blk', r'Where the two slanted lines cross.'),
 (r'5+y=9 \;\longrightarrow\; y=\blk', r'Corner $(5,4)$.'),
 (r'2x+0=14 \;\longrightarrow\; (\blk,0)', r'$y=0$. \; $(9,0)$ fails: $2(9)+0=18$.'),
 (r'0+y=9 \;\longrightarrow\; (0,\blk)', r'$x=0$. The last corner is $(0,0)$.')], ['5','4','7','9'])
def pt(s): return ', '.join(f'$({tx(a)},{tx(b)})$' for a,b in s)
def co4(want,*q,post='',extra=''): P('Find the corners: '+', '.join(f'${u}$' for u in q)+post,pt(want)+extra,corners(*q)==set(want))
P(r'Where does $x=3$ cross $x+2y=11$?', r'$(3,4)$', sysol('x=3','x+2y=11')==(3,4))
P(r'Where does $y=3x$ cross $x+y=8$?', r'$(2,6)$', sysol('y=3x','x+y=8')==(2,6))
P(r'Where does $x+y=7$ cross $3x+y=17$?', r'$(5,2)$', sysol('x+y=7','3x+y=17')==(5,2))
co4([(0,0),(4,0),(0,8)],r'x\geq0',r'y\geq0',r'2x+y\leq8')
co4([(0,0),(4,0),(4,6),(0,6)],r'0\leq x\leq4',r'0\leq y\leq6')
co4([(1,1),(5,1),(1,5)],r'x\geq1',r'y\geq1',r'x+y\leq6')
co4([(0,0),(5,0),(4,3),(0,7)],r'x\geq0',r'y\geq0',r'x+y\leq7',r'3x+y\leq15',post='. Graph the region.'+QG)
co4([(0,0),(6,0),(4,3),(0,5)],r'x\geq0',r'y\geq0',r'x+2y\leq10',r'3x+2y\leq18',post='. Graph the region.'+QG)
co4([(0,0),(2,0),(2,4),(0,6)],r'x\geq0',r'y\geq0',r'x+y\leq6',r'x\leq2')
co4([(0,4),(2,2),(6,0)],r'x\geq0',r'y\geq0',r'x+y\geq4',r'x+2y\geq6',post='. Is the region bounded?',extra='; unbounded')
M(r'A region is $x\geq0$, $y\geq0$, $x+y\leq8$, $x\leq5$. Viktor lists the corners $(0,0)$, $(8,0)$, $(5,3)$, $(0,8)$. What went wrong? Write the correct corners.', r'$(8,0)$ fails $x\leq5$. The corners are $(0,0)$, $(5,0)$, $(5,3)$, $(0,8)$.', corners(r'x\geq0',r'y\geq0',r'x+y\leq8',r'x\leq5')=={(0,0),(5,0),(5,3),(0,8)})
W(r'A stool takes 1 hour to build. A bench takes 2 hours. A shop has 16 hours and can build 10 items at most. Let $x$ be benches and $y$ be stools. Write the constraints. Find the corners.', r'$2x+y\leq16$, $x+y\leq10$, $x\geq0$, $y\geq0$; $(0,0)$, $(8,0)$, $(6,4)$, $(0,10)$', corners(r'x\geq0',r'y\geq0',r'x+y\leq10',r'2x+y\leq16')=={(0,0),(8,0),(6,4),(0,10)})
X(r'Where does $y=2$ cross $3x+y=14$?', r'$(4,2)$', sysol('y=2','3x+y=14')==(4,2))
X(r'Where does $x+y=9$ cross $x-y=1$?', r'$(5,4)$', sysol('x+y=9','x-y=1')==(5,4))
X(r'Find the corners: $x\geq0$, $y\geq0$, $x+y\leq2$', r'$(0,0)$, $(2,0)$, $(0,2)$', corners(r'x\geq0',r'y\geq0',r'x+y\leq2')=={(0,0),(2,0),(0,2)})

T('04-037',split=3)
R(r'On a bounded region, the maximum and the minimum are at \textbf{corners}. Find the corners. Put \textbf{every} corner into the objective function. Give the value \textbf{and} the point.')
F(r'Find the maximum of $P=4x+5y$ for $x\geq0$, $y\geq0$, $x+y\leq6$, $x\leq4$.', [
 (r'(0,0):\; 0 \qquad (4,0):\; \blk', r'$4(4)+5(0)$'),
 (r'(4,2):\; \blk', r'$4(4)+5(2)$'),
 (r'(0,6):\; \blk', r'$4(0)+5(6)$'),
 (r'\text{maximum }\blk\text{ at }(0,6)', r'The largest value.')], ['16','26','30','30'])
def giv(kind,f,pts,val,at):
    v='C' if kind=='minimum' else 'P'; P(f'Find the {kind} of ${v}={f}$. The corners are {pt(pts)}.',f'{val} at {pt([at])}',best(f,pts)[kind=='maximum']==(val,[at]))
XY=(r'x\geq0',r'y\geq0')
def mx(f,q,val,at): P(f'Find the maximum of $P={f}$ for '+', '.join(f'${u}$' for u in q)+'.',f'{val} at {pt([at])}',best(f,corners(*q))[1]==(val,[at]))
giv('maximum','4x+y',[(0,0),(6,0),(4,5),(0,7)],24,(6,0))
giv('maximum','2x+5y',[(0,0),(7,0),(5,3),(0,4)],25,(5,3))
giv('minimum','3x+2y',[(8,0),(3,4),(0,9)],17,(3,4))
mx('2x+7y',XY+(r'x+y\leq9',),63,(0,9))
mx('5x+3y',XY+(r'x+y\leq7',r'x\leq4'),29,(4,3))
mx('3x+2y',XY+(r'2x+y\leq10',r'x+y\leq7'),17,(3,4))
P(r'Find the minimum and maximum of $C=x+4y$ for $x\geq1$, $y\geq3$, $x+y\leq9$.', r'minimum 13 at $(1,3)$; maximum 33 at $(1,8)$', best('x+4y',corners(r'x\geq1',r'y\geq3',r'x+y\leq9'))==((13,[(1,3)]),(33,[(1,8)])))
P(r'Find the minimum of $C=5x+4y$ for $x\geq0$, $y\geq0$, $x+y\geq6$, $3x+y\geq10$.', r'26 at $(2,4)$', best('5x+4y',corners(*XY,r'x+y\geq6',r'3x+y\geq10'))[0]==(26,[(2,4)]))
P(r'Find the maximum of $P=3x+3y$ for $x\geq0$, $y\geq0$, $x+y\leq5$. Where is it?', r'15 at every point on the edge from $(5,0)$ to $(0,5)$', best('3x+3y',corners(*XY,r'x+y\leq5'))[1][0]==15 and len(best('3x+3y',corners(*XY,r'x+y\leq5'))[1][1])==2)
P(r'A small planter uses 1 board and 2 hours. A large planter uses 3 boards and 2 hours. A shop has 18 boards and 16 hours. The profit is \$10 per small planter and \$18 per large planter. Find the maximum profit.', r'\$120, with 3 small and 5 large planters', best('10x+18y',corners(*XY,r'x+3y\leq18',r'2x+2y\leq16'))[1]==(120,[(3,5)]))
M(r'$P=3x+4y$ has corners $(0,0)$, $(5,0)$, $(4,2)$, $(0,4)$. Diego says that the maximum is at $(5,0)$, because it is farthest right. What went wrong? Write the correct answer.', r'Put every corner into $P$: 0, 15, 20, 16. The maximum is 20 at $(4,2)$.', best('3x+4y',[(0,0),(5,0),(4,2),(0,4)])[1]==(20,[(4,2)]))
W(r'A small truck carries 2 tons and costs \$100 per trip. A large truck carries 5 tons and costs \$200 per trip. A builder must move at least 20 tons and must pay for at least 7 trips. Let $x$ be small-truck trips and $y$ be large-truck trips. Write the constraints. Find the plan with the lowest cost.', r'$2x+5y\geq20$, $x+y\geq7$, $x\geq0$, $y\geq0$; \$900, with 5 small-truck trips and 2 large-truck trips', best('100x+200y',corners(*XY,r'2x+5y\geq20',r'x+y\geq7'))[0]==(900,[(5,2)]))
X(r'Find the maximum of $P=x+2y$. The corners are $(0,0)$, $(5,0)$, $(3,4)$.', r'11 at $(3,4)$', best('x+2y',[(0,0),(5,0),(3,4)])[1]==(11,[(3,4)]))
X(r'Find the minimum of $C=6x+y$. The corners are $(4,0)$, $(1,5)$, $(0,9)$.', r'9 at $(0,9)$', best('6x+y',[(4,0),(1,5),(0,9)])[0]==(9,[(0,9)]))
X(r'Find the maximum of $P=2x+3y$ for $x\geq0$, $y\geq0$, $x+y\leq4$.', r'12 at $(0,4)$', best('2x+3y',corners(*XY,r'x+y\leq4'))[1]==(12,[(0,4)]))
