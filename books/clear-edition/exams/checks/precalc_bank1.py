# Question bank 1: functions, polynomials, rational functions, models. Every answer is computed.
from precalc_engine import *
import re
@q('2/02-015','',(2,-3,1,-2),(3,1,-4,-1),(1,5,-2,-3),(4,-1,-3,-2))
def _(a,b,c,k):
    f=[a,b,c];r=ev(f,k);return f'If $f(x)={pl(f)}$, find $f({k})$.',r,[-a*k*k+b*k+c,a*k*k-b*k+c,-r,r+2*abs(c)],f'${m(a*k*k)}{sg(b*k)}{sg(c)}={r}$'
@q('2/02-015','',(3,-4,17),(5,2,-13),(2,-9,5),(4,7,-9))
def _(a,b,y_):
    r=R(y_-b,a);return f'$f(x)={pl([a,b])}$. For which $x$ is $f(x)={y_}$?',r,[a*y_+b,R(y_+b,a),y_-b,-r],f'Solve ${pl([a,b])}={y_}$.'
@q('2/02-015','n',(2,3),(1,5),(3,-2))
def _(a,b):
    return f'If $f(x)={pl([a,b,0])}$, then $f(x+h)-f(x)=$',f'{pl([2*a],"")}xh+{pl([a,0,0],"h")}{sg(b).replace("1","") if abs(b)==1 else sg(b)}h',[f'{pl([a,0,0],"h")}{sg(b)}h',f'{2*a}xh{sg(b)}h',f'{2*a}xh+{pl([a,0,0],"h")}','h'],'Expand $(x+h)^2$, then subtract.'
@q('2/02-016','n',(3,5),(-2,4),(6,-1),(-4,-3))
def _(a,b):
    return f'What is the domain of $f(x)={df(rf"\sqrt{{{sh(a)}}}",sh(b))}$?',(rf'!$x\ge {a}$ and $x\ne {b}$' if b>a else rf'x\ge {a}'),[rf'x> {a}',rf'x\ne {b}',rf'!all real numbers except ${a}$ and ${b}$',rf'x\ge {a}' if b>a else rf'x\ge {b}'],'No negative under the root. No 0 at the bottom.'+('' if b>a else f' ${b}$ is already outside.')
@q('2/02-016','n',(2,3,1),(-1,4,5),(3,-2,-4))
def _(a,h_,k_):
    g=k_;return f'What is the range of $f(x)={pl([a],"")}({sh(h_)})^2{sg(k_)}$?'.replace('=-1(','=-(').replace('=1(','=('),rf'y\{"ge" if a>0 else "le"} {g}',[rf'y\{"le" if a>0 else "ge"} {g}',rf'y\{"ge" if a>0 else "le"} {h_}','!all real numbers',rf'y\ge {-h_}'],f'The vertex is $({h_},{k_})$. The graph opens {"up" if a>0 else "down"}.'
@q('2/02-017','',(1,-4,1,5),(2,1,-1,3),(-1,6,0,4),(1,2,2,7))
def _(a,b,p,r_):
    f=[a,b,0];v=R(ev(f,r_)-ev(f,p),r_-p);return f'What is the average rate of change of $f(x)={pl(f)}$ on $[{p},{r_}]$?',v,[ev(f,r_)-ev(f,p),R(ev(f,r_)+ev(f,p),2),-v,v+a*2,a*(r_-p)+b],f'$\\frac{{{ev(f,r_)}-({ev(f,p)})}}{{{r_}-({p})}}$'
@q('2/02-017','',(1,-6,2),(-1,8,3),(2,-12,7))
def _(a,b,c):
    v=R(-b,2*a);u=a>0
    return f'On which interval is $f(x)={pl([a,b,c])}$ {"increasing" if u else "decreasing"}?',f'x>{v}',[f'x<{v}',f'x>{c}',f'x>{-v}','!all real numbers'],f'The vertex is at $x={v}$. The graph opens {"up" if u else "down"}.'
@q('P01-01','',(0,2,5,9,14),(20,14,9,5,2),(1,8,14,19,23),(30,29,26,21,14))
def _(*v):
    d=diffs(v);inc=d[0]>0;cu=d[1]>d[0];n=lambda i,c:f'!{"increasing" if i else "decreasing"}, concave {"up" if c else "down"}'
    return rf'A smooth function has these values. Its graph is most likely\newline\ptab{{c|c|c|c|c}}{{x&0&1&2&3&4\\\hline f(x)&'+'&'.join(map(str,v))+'}',n(inc,cu),[n(inc,not cu),n(not inc,cu),n(not inc,not cu)],f'Changes: ${", ".join(map(str,d))}$. The changes {"increase" if cu else "decrease"}.'
@q('P01-01','',('positive','decreasing'),('negative','increasing'),('positive','increasing'),('negative','decreasing'))
def _(s,c):
    n=lambda i,k:f'!$f$ is {"increasing" if i else "decreasing"} and its graph is concave {"up" if k else "down"}'
    i=s=='positive';k=c=='increasing';return f'On an interval the rate of change of $f$ is {s} and {c}. Then',n(i,k),[n(i,not k),n(not i,k),n(not i,not k)],'The sign tells up or down. The change of the rate tells the bending.'
@q('P01-01','c',(3,1.2),(2,-1.5),(4,0.5))
def _(n_,p):
    e=.001;g=lambda v:v**n_-4*v;r=round((g(p+e)-g(p))/e,2);t=round(n_*p**(n_-1)-4,2)
    assert abs(r-t)<.02;r=t
    return f'Which is the best estimate of the rate of change of $f(x)=x^{n_}-4x$ at $x={p}$?',r,[round(g(p),2),round(r+4,2),round(-r-1,2),round(r/2,2)],f'Use a very small interval, such as $[{p},{round(p+.001,3)}]$.'
@q('P01-01','',(1,),(2,),(3,))
def _(k_):
    a,b=[(0,2),(2,4),(4,6)][k_-1];r=['increasing and concave down','decreasing and concave down','decreasing and concave up'][k_-1]
    # curve with maximum at 2, inflection at 4, minimum at 6: f=(x^3-12x^2+36x)/8
    f=x**3-12*x**2+36*x;M=R(2*a+1,2)+R(1,2);assert (diff(f,x).subs(x,a+1)>0)==('increasing' in r) and (diff(f,x,2).subs(x,a+1)>0)==('up' in r)
    return f'The graph of $f$ is shown. On ${a}<x<{b}$ the function is'+G(P('(x^3-12*x^2+36*x)/8','domain=0:7.4'),'xmin=-.4,xmax=8,ymin=-.6,ymax=5,xtick={2,4,6},ytick={2,4},height=4.6cm'),'!'+r,['!'+o for o in('increasing and concave up','increasing and concave down','decreasing and concave down','decreasing and concave up')],'Read up or down first. Then see how the curve bends.'
@q('P01-02','',(3,1,2),(-2,5,0),(5,-3,4),(4,0,-1))
def _(a,b,c):
    f=[a,b,c];d=[ev(f,i+1)-ev(f,i) for i in range(4)];s=diffs(d);assert set(s)=={2*a}
    return f'$f(x)={pl(f)}$. Over intervals of length 1, the average rates of change of $f$',f'!change by ${2*a}$ each time',[f'!change by ${a}$ each time',f'!are always ${2*a}$','!are multiplied by 2 each time',f'!change by ${2*a+1}$ each time'],f'The second difference is $2a={2*a}$.'
@q('P01-02','',(3,),(4,),(5,),(2,))
def _(n_):
    v=[i**n_-i+2 for i in range(6)];d=v;k_=0
    while len(set(d))>1:d=diffs(d);k_+=1
    assert k_==n_;W={1:'first',2:'second',3:'third',4:'fourth',5:'fifth',6:'sixth'}
    return f'For which differences are the values $f(0),f(1),f(2),\\dots$ of $f(x)=x^{n_}-x+2$ constant for the first time?',f'!the {W[n_]} differences',[f'!the {W[n_+1]} differences',f'!the {W[n_-1]} differences','!never',f'!the {W[(n_+2) if n_<5 else 3]} differences'],f'The degree is {n_}.'
@q('P01-02','',(-1,3,2),(2,5,-3),(1,4,5))
def _(p,r_,c):
    g=[1,0,c];s=ev(g,p);M=R(ev(g,r_)-s,r_-p);b=s-M*p;return f'What is the secant line of $f(x)={pl(g)}$ through the points with $x={p}$ and $x={r_}$?','y='+pl([M,b]),['y='+pl([M,-b]),'y='+pl([M+1,b]),'y='+pl([-M,s]),'y='+pl([M,s])],f'Slope ${M}$, through $({p},{s})$.'
@q('P01-03','',(0,),(1,),(2,),(3,))
def _(i):
    F=[3,0,4,1,2];H=[2,4,1,0,3];F=F[i:]+F[:i];r=F[H[2]];return rf'Use the table. Find $f(g(2))$.\newline\ptab{{c|c|c|c|c}}{{x&0&1&2&3&4\\\hline f(x)&'+'&'.join(map(str,F))+r'\\\hline g(x)&'+'&'.join(map(str,H))+'}',r,[H[F[2]],F[2]*H[2],F[2],H[2],F[2]+H[2],7],f'$g(2)={H[2]}$, then $f({H[2]})={r}$.'
@q('P01-03','n',('x^4-2x^2',1),('x^3+5x',-1),('|x|+3',1),('x^3-x^2',0),('\\dfrac{4}{x}',-1))
def _(s,e):
    g={'x^4-2x^2':x**4-2*x**2,'x^3+5x':x**3+5*x,'|x|+3':Abs(x)+3,'x^3-x^2':x**3-x**2,'\\dfrac{4}{x}':4/x}[s];E=simplify(g.subs(x,-x)-g)==0;O=simplify(g.subs(x,-x)+g)==0;assert (E,O)==(e==1,e==-1)
    A={1:'!even',-1:'!odd',0:'!neither even nor odd'};return f'The function $f(x)={s}$ is',A[e],[A[z] for z in(1,-1,0) if z!=e]+['!both even and odd'],'Put in $-x$ and compare.'
@q('P01-03','',(1,),(2,),(-1,),(0,))
def _(k_):
    # polyline (-3,-2)(-1,2)(1,-2)(3,2)(4,1): count f(x)=k
    V=[(-3,-2),(-1,2),(1,-2),(3,2),(4,1)];n_=len({p+R(k_-u,w-u)*(r_-p) for (p,u),(r_,w) in zip(V,V[1:]) if min(u,w)<=k_<=max(u,w)})
    return f'The graph of $f$ is shown. How many solutions has $f(x)={k_}$?'+G(r'\addplot[navy,thick] coordinates {(-3,-2)(-1,2)(1,-2)(3,2)(4,1)};','xmin=-3.6,xmax=4.6,ymin=-2.8,ymax=2.8,xtick={-3,...,4},ytick={-2,...,2},height=4.6cm'),n_,[j for j in(3,2,4,1,0) if j!=n_],f'Draw the line $y={k_}$ and count the points.'
@q('P01-04','',(3,-1,2,1),(-2,5,1,2),(4,0,3,-1),(1,6,2,3))
def _(a,b,c,p):
    lo=lambda v:a*v+b;hi=lambda v:v*v+c;s=lo(p-3)+hi(p+1)
    return rf'$f(x)=\begin{{cases}}{pl([a,b])}&x<{p}\\{pl([1,0,c])}&x\ge{p}\end{{cases}}$\newline Find $f({p-3})+f({p+1})$.',s,[lo(p-3)+lo(p+1),hi(p-3)+hi(p+1),lo(p+1)+hi(p-3),lo(p-3)*hi(p+1),s+c],f'${lo(p-3)}{sg(hi(p+1))}$. Choose the rule by the input.'
@q('P01-04','n',(3,2),(11,5),(4,3))
def _(a,p):
    k_=R(p*p+a-1,p);return rf'For which $k$ is $f$ continuous? $f(x)=\begin{{cases}}kx+1&x<{p}\\{pl([1,0,a])}&x\ge{p}\end{{cases}}$',k_,[p*p+a-1,R(p*p+a,p),R(p*p+a+1,p),a,k_+p],f'The two rules must agree at $x={p}$.'
@q('P01-04','',(60,.4,100,130),(45,.25,200,280),(30,.5,50,90),(25,.2,150,220),ty=1)
def _(b,r_,n_,k_):
    c=b+r_*(k_-n_);s=f'{c:.2f}'.rstrip('0').rstrip('.');z=lambda v:'!\\$'+(f'{v:.2f}' if v!=int(v) else str(int(v)))
    return rf'A phone plan costs \${b} a month with {n_} minutes included. Each extra minute costs \${r_:.2f}. What is the cost of {k_} minutes?',z(c),[z(b+r_*k_),z(b),z(r_*k_),z(b+k_-n_)],rf'${b}+{r_}({k_}-{n_})$'
@q('2/02-019','n',(3,-2,2),(-4,1,3),(2,5,-1),(-1,-6,2))
def _(h_,k_,a):
    p,r_=4,6;X=p+h_;Y=a*r_+k_;return f'$({p},{r_})$ is on the graph of $y=f(x)$. Which point is on the graph of $y={pl([a],"")}f({sh(h_)}){sg(k_)}$?'.replace('=-1f','=-f'),f'({X},{Y})',[f'({p-h_},{Y})',f'({X},{r_+k_})',f'({X},{a*(r_+k_)})',f'({a*p+h_},{r_+k_})'],f'$x$: ${p}{sg(h_)}$. $y$: ${a}\\cdot{r_}{sg(k_)}$.'
@q('2/02-019','n',(2,),(3,),(4,))
def _(b):
    return f'The graph of $y=f({b}x)$ is the graph of $y=f(x)$',f'!made narrower: each $x$ is divided by {b}',[f'!made wider: each $x$ is multiplied by {b}',f'!made taller: each $y$ is multiplied by {b}',f'!moved {b} units to the left'],f'The output at $x$ is $f$ at ${b}x$.'
@q('2/02-019','n',(3,2),(5,4),(2,5))
def _(h_,k_):
    return f'The graph of $y=x^2$ is moved {h_} units left and {k_} units down. Then it is reflected over the $x$-axis. Its equation is',f'y=-(x+{h_})^2+{k_}',[f'y=-(x+{h_})^2-{k_}',f'y=-(x-{h_})^2+{k_}',f'y=(-x+{h_})^2-{k_}'],'The reflection changes the sign of the whole rule.'
# --- polynomials
@q('3/01-003','n',(-2,5),(3,4),(-1,6),(5,3))
def _(a,n_):
    r=oo*sign(a);l=r*(-1)**n_;z=lambda p,q_:rf'!${"-" if p<0 else ""}\infty$ on the left, ${"-" if q_<0 else ""}\infty$ on the right'
    return f'What are the ends of the graph of $f(x)={pl([a]+[0]*n_)}+7x^2-x$?',z(l,r),[z(p,s) for p in(1,-1) for s in(1,-1) if (p,s)!=(sign(l),sign(r))],f'The leading term is ${pl([a]+[0]*n_)}$.'
@q('3/01-003','n',(4,3,2),(2,5,1),(3,2,4))
def _(a,b,c):
    n_=a+b+c;return f'What is the degree of $f(x)=(x-1)^{a}(x+2)^{b}(x-5)^{c}$? What is the greatest number of turning points that a polynomial of this degree can have?'.replace('^1$','$'),f'!degree {n_}, {n_-1} turning points',[f'!degree {n_}, {n_} turning points','!degree 3, 2 turning points',f'!degree {a*b*c}, {a*b*c-1} turning points',f'!degree {n_-1}, {n_-2} turning points'],'Add the powers. Then subtract 1.'
@q('3/01-004','n',(-3,1,2),(2,-1,3),(-2,4,1))
def _(p,r_,s):
    # f=(x-p)^2 (x-r)(x-s)
    return f'At which zero does the graph of $f(x)=({sh(p)})^2({sh(r_)})({sh(s)})$ touch the $x$-axis and turn back?',f'x={p}',[f'x={-p}',f'x={r_}',f'x={s}'],'An even power means a touch.'
@q('3/01-004','',(1,),(2,),(3,),(4,))
def _(i):
    A=[((-2,1),(1,2)),((-1,2),(2,1)),((-2,2),(1,1)),((-1,1),(2,2))][i-1];c=R(1,2)
    e=lambda s,B:s+''.join(f'({sh(p)})'+('^2' if n_>1 else '') for p,n_ in B)
    f='*'.join(f'(x-({p}))^{n_}' for p,n_ in A);C=((A[0][0],A[1][1]),(A[1][0],A[0][1]))
    lim=[-4.2,3.3];return 'Which rule fits the graph?'+G(P('.5*'+f,'domain=-3.4:3.4,samples=121'),'xmin=-3.6,xmax=3.6,ymin=-3.6,ymax=4.6,xtick={-2,-1,1,2},ytick={-2,2,4},restrict y to domain=-6:6,height=4.8cm'),e('y=\\frac12',A),[e('y=\\frac12',C),e('y=-\\frac12',A),e('y=\\frac12',[(-p,n_) for p,n_ in A]),e('y=-\\frac12',C)],'It touches at the double zero and crosses at the other. The right end goes up.'
@q('3/01-004','n',(-2,1,3,12),(-1,2,4,-16),(1,3,-2,18),(2,-1,-3,-12))
def _(p,r_,s,y0):
    a=R(y0,-p*r_*s);return f'A cubic has zeros ${p}$, ${r_}$ and ${s}$ and passes through $(0,{y0})$. What is its leading coefficient?',a,[-a,y0,R(1)/a,2*a,a+1],f'$a({-p})({-r_})({-s})={y0}$'
@q('3/01-005','',((1,-2,-5,4),3),((2,1,-7,1),-2),((1,0,-4,6),2),((3,-1,0,-5),-1),ty=1)
def _(c,k_):
    r=ev(c,k_);return f'What is the remainder when ${pl(c)}$ is divided by ${sh(k_)}$?',r,[ev(c,-k_),-r,c[-1],r+k_,0],f'Put in $x={k_}$.'
@q('3/01-005','n',(2,3,-1),(-1,4,2),(3,-2,5))
def _(k_,b,c):
    d=expand((x-k_)*(x**2+b*x+c));C=Poly(d,x).all_coeffs();return f'${df(pl(C),sh(k_))}=$',pl([1,b,c]),[pl([1,-b,c]),pl([1,b,-c]),pl([1,b-k_,c]),pl([1,b+1,c])],f'Check: $({sh(k_)})({pl([1,b,c])})$.'
@q('3/01-001','n',(3,-2,1,4),(2,5,-1,3),(4,1,2,-3))
def _(a,b,c,d):
    z=lambda p,q_:f'{p}{sg(q_)}i'.replace('+1i','+i').replace('-1i','-i');return f'$({z(a,b)})({z(c,d)})=$',z(a*c-b*d,a*d+b*c),[z(a*c+b*d,a*d+b*c),z(a*c,b*d),z(a*c-b*d,a*d-b*c),z(a+c,b+d)],'$i^2=-1$'
@q('3/01-006','n',(2,3),(-1,4),(5,-2),(3,1))
def _(r_,b):
    c=[1,-(r_+0),b*b,-r_*b*b];return f'A polynomial with real coefficients has the zeros ${r_}$ and ${b if abs(b)>1 else ""}i$. The least degree it can have, and its third zero, are'.replace('$-','$-'),f'!3 and ${-b if abs(b)>1 else ("-" if b>0 else "")}i$',[f'!2, and there is no third zero',f'!3 and ${-r_}$',f'!4 and ${-r_}$'],'Complex zeros come in pairs $a+bi$, $a-bi$.'
@q('3/01-006','n',(1,-4,1,6),(1,2,-5,-6),(1,-3,-10,24),(1,-1,-14,24))
def _(*c):
    r=sorted(solve(ev(c,x)));assert len(r)==3 and all(v.is_integer for v in r);z=lambda v:', '.join(map(str,sorted(v)))
    return f'What are the zeros of $f(x)={pl(c)}$?',z(r),[z([-v for v in r]),z([r[0],-r[1],r[2]]),z([-r[0],r[1],r[2]]),z([r[0],r[1],-r[2]])],f'Try the factors of ${c[-1]}$. One zero is ${r[1]}$. Divide, then factor.'
@q('3/01-009','n',(-2,1,4),(-3,0,2),(-1,3,5))
def _(p,r_,s):
    f=lambda v:(v-p)*(v-r_)*(v-s);assert f(p-1)<0<f((p+r_)/2) and f((r_+s)/2)<0<f(s+1)
    return f'Solve $({sh(p)})({sh(r_)})({sh(s)})>0$.'.replace('(x)','x'),f'!${p}<x<{r_}$ or $x>{s}$',[f'!$x<{p}$ or ${r_}<x<{s}$',f'x>{s}',f'!${-r_}<x<{-p}$ or $x>{-s}$'],'Mark the zeros. Test each part.'
@q('3/01-009','n',(3,-10),(-1,-12),(2,-15),(-4,-21))
def _(b,c):
    p,r_=sorted(solve(x**2+b*x+c));return rf'The solution of ${pl([1,b,c])}\le0$ is',rf'{p}\le x\le {r_}',[rf'!$x\le {p}$ or $x\ge {r_}$',rf'{-r_}\le x\le {-p}',rf'x\le {r_}'],'The graph opens up. It is below the axis between the zeros.'
@q('P02-01','n',(-3,4),(2,5),(-1,3),(4,6))
def _(a,n_):
    r=oo*sign(a);l=r*(-1)**n_;return rf'$f(x)={pl([a]+[0]*n_)}+8x^2-1$. Then $\displaystyle\lim_{{x\to-\infty}}f(x)=$',l,[-l,a,0,-1],f'Left side: $x^{n_}$ is {"positive" if n_%2==0 else "negative"}. The coefficient is {"positive" if a>0 else "negative"}.'
@q('P02-01','n',(1,-1),(-1,-1),(1,1),(-1,1))
def _(l,r_):
    n_=2 if l==r_ else 3;c=r_;z=lambda s:'\\infty' if s>0 else '-\\infty';o={(1,1):'5x^4-x',(-1,-1):'-2x^6+x^3',(-1,1):'3x^5-9x^2',(1,-1):'x^2-4x^3'}
    for (u,v),s in o.items():
        g=sympify(re.sub(r'(\d)x',r'\1*x',s).replace('^','**'),{'x':x});assert end(g)==v*oo and end(g,-1)==u*oo
    return rf'Which $f$ has $\displaystyle\lim_{{x\to-\infty}}f(x)={z(l)}$ and $\displaystyle\lim_{{x\to\infty}}f(x)={z(r_)}$?',o[(l,r_)],[v for k,v in o.items() if k!=(l,r_)],f'The ends are {"the same: even" if l==r_ else "different: odd"} degree.'
# --- rational
@q('P02-03','n',(3,-2,1),(-1,4,2),(2,-5,-3),(4,1,-2))
def _(h_,v,z):
    n_=[1,-(h_+z),h_*z];d=[1,-(h_+v),h_*v];y_=R(h_-z,h_-v);assert L(ev(n_,x)/ev(d,x),h_)==y_
    return f'Where is the hole in the graph of $f(x)={df(pl(n_),pl(d))}$?',f'({m(h_)},{m(y_)})',[f'({v},0)',f'({h_},0)',f'({v},{m(y_)})',f'({z},0)'],f'Cancel ${sh(h_)}$. Then put in $x={h_}$.'
@q('P02-03','n',(3,1),(2,-1),(-4,1),(-1,-1))
def _(a,s):
    f=(s*(x-a)+5*s)/(x-a);r=limit(s*5/(x-a),x,a,'+');t='^+';assert abs(r)==oo
    return rf'$\displaystyle\lim_{{x\to{a}^-}}{df(5*s,sh(a))}=$',-r,[r,0,5*s,a],f'A little below ${a}$ the bottom is negative.'
@q('P02-03','n',(2,),(3,),(1,))
def _(a):
    return rf'Near $x={a}$, $\displaystyle\lim_{{x\to{a}^-}}f(x)=\infty$ and $\displaystyle\lim_{{x\to{a}^+}}f(x)=\infty$. Which $f$ fits?',fr(3,f'({sh(a)})^2'),[fr(3,sh(a)),fr(-3,f'({sh(a)})^2'),fr(3,f'x+{a}')],'Both sides go up, so the factor has an even power.'
@q('P02-02','n',((6,-1,2),(2,0,5)),((-4,3),(5,1)),((9,0,1),(-3,2,0)),((2,7),(8,-3)))
def _(n_,d):
    r=R(n_[0],d[0]);assert end(ev(n_,x)/ev(d,x))==r;return f'What is the horizontal asymptote of $y={df(pl(n_),pl(d))}$?','y='+m(r),['y='+m(1/r),'y=0','!none','y='+m(-r)],f'Equal degrees: divide ${n_[0]}$ by ${d[0]}$.'
@q('P02-02','n',((1,3,-5),(1,2)),((2,1,4),(1,-1)),((1,-6,2),(1,-3)),((3,2,0),(1,1)))
def _(n_,d):
    Q,Rm=div(Poly(n_,x),Poly(d,x));c=Q.all_coeffs();return f'What is the slant asymptote of $y={df(pl(n_),pl(d))}$?','y='+pl(c),['y='+pl([c[0],-c[1]]),'y='+pl([c[0],n_[1]]),'y='+pl([c[0],0]),'y='+pl([c[0],c[1]+2])],f'Divide. The remainder is ${Rm.as_expr()}$.'
@q('P02-02','n',(3,2),(2,4),(1,3))
def _(p,s):
    n_=max(p,s);return rf'As $x\to\infty$, the function $f(x)={df(f"5x^{p}+1".replace("^1",""),f"x^{s}-2x")}$',('!goes to $\\infty$' if p>s else '!goes to 0'),['!goes to 5','!goes to $-\\infty$','!goes to 0' if p>s else '!goes to $\\infty$'],'Compare the degrees of the top and the bottom.'
@q('3/01-007','n',(4,-3,2),(-1,2,3),(5,1,-2),(2,-6,1))
def _(z,v,a):
    e=lambda a,z,v:fr(f'{"" if a==1 else a}({sh(z)})' if a!=1 else sh(z),sh(v));return f'Which function has the zero ${z}$, the vertical asymptote $x={v}$ and the horizontal asymptote $y={a}$?',e(a,z,v),[e(a,v,z),e(1 if a!=1 else 3,z,v),e(a,-z,-v)],'Top: the zero. Bottom: the asymptote. Leading coefficients: the ends.'
@q('3/01-007','n',(6,-3,2),(8,2,-4),(12,-6,-3))
def _(k_,p,r_):
    a=R(k_,p*r_);b=R(-k_,p) ;return f'Find the $y$-intercept of $y={df(k_,f"({sh(p)})({sh(r_)})")}$.',f'(0,{m(a)})',[f'(0,{m(-a)})',f'({m(a)},0)',f'(0,{k_})'],'Put in $x=0$.'
@q('3/01-010','n',(2,-3),(-1,4),(5,1),(-4,-2))
def _(z,v):
    lo,hi=min(z,v),max(z,v);A=rf'{lo}{"<" if v==lo else chr(92)+"le "} x{"<" if v==hi else chr(92)+"le "} {hi}';return rf'Solve ${df(sh(z),sh(v))}\le0$.',A,[rf'{lo}\le x\le {hi}',rf'!$x<{lo}$ or $x>{hi}$',rf'x\le {z}',rf'{-hi}\le x\le {-lo}'],f'The top may be 0. The bottom may not: $x\\ne{v}$.'
@q('3/01-010','n',(3,2),(4,1),(6,3))
def _(a,b):
    c=R(a,b);return f'Solve ${df(a,"x")}>{b}$.',f'0<x<{m(c)}',[f'x<{m(c)}',f'x>{m(c)}',f'!$x<0$ or $x>{m(c)}$'],'Get 0 on one side. Do not multiply by $x$: its sign is not known.'
@q('P02-04','n',(3,4,3),(2,5,2),(-1,5,3),(2,4,1))
def _(a,n_,k_):
    r=binomial(n_,k_)*a**(n_-k_);return f'What is the coefficient of $x^{k_}$ in $({sh(-a)})^{n_}$?'.replace('x^1$','x$'),r,[binomial(n_,k_),a**(n_-k_),-r,r+binomial(n_,k_)*a],rf'$\binom{{{n_}}}{{{k_}}}({a})^{{{n_-k_}}}$'
@q('P02-04','n',(2,-3,5),(1,4,-2),(3,1,4),ty=0)
def _(a,h_,k_):
    c=[a,-2*a*h_,a*h_*h_+k_];return f'Which form of $f(x)={pl(c)}$ shows the least value of $f$ at once?',f'{pl([a],"")}({sh(h_)})^2{sg(k_)}'.replace('1(','(') if a==1 else f'{a}({sh(h_)})^2{sg(k_)}',[f'x({pl([a,c[1]])}){sg(c[2])}',pl(c),f'{pl([a,0,0])}+({pl([c[1],c[2]])})'],f'Vertex form. The least value is ${k_}$.'
@q('P02-04','n',(4,1,3),(2,-1,3),(3,8,-2))
def _(a,b,d):
    r=b+a*d;return f'${df(pl([a,b]),sh(d))}={a}+$',fr(r,sh(d)) if r>0 else '-'+fr(-r,sh(d)),[fr(abs(b) if abs(b)!=r else b+1,sh(d)),fr(b-a*d,sh(d)),fr(r,'x')],f'${a}({sh(d)})={pl([a,-a*d])}$. What is left is ${r}$.'
# --- models
@q('P02-05','',(0,),(1,),(2,),(3,))
def _(i):
    A=[('A tank loses the same number of liters each minute.','linear'),('A sum of money grows by the same percent each year.','exponential'),('A ball goes up and comes down. Its height changes at a rate that falls steadily.','quadratic'),('The cost of a bus is shared by $n$ people. We want the cost for one person.','rational')];s,r=A[i];return s+' Which model fits best?','!'+r,['!'+b for a,b in A if b!=r],{'linear':'Constant change.','exponential':'Constant ratio.','quadratic':'The rate changes by a constant amount.','rational':'A number divided by $n$.'}[r]
@q('P02-05','',(0,),(1,),(2,))
def _(i):
    A=[('$h(t)=40t-5t^2$ is the height of a ball in meters after $t$ seconds.',r'0\le t\le 8',['t\\ge 0','!all real numbers',r'0\le t\le 40'],'$h=0$ at $t=0$ and $t=8$.'),('$C(n)=4n$ is the cost in dollars of $n$ notebooks. A shop has 60 notebooks.','!whole numbers from 0 to 60',[r'!all real numbers from 0 to 60',r'n\ge 0','!whole numbers from 0 to 240'],'You cannot buy part of a notebook.'),('$A(w)=w(18-w)$ is the area of a rectangle of width $w$.','0<w<18',['w>0','0<w<9','!all real numbers'],'Both sides must be positive.')][i];return A[0]+' Which domain makes sense?',A[1],A[2],A[3]
@q('P02-05','',(12,30,6),(20,50,5),(15,42,9))
def _(a,b,n_):
    r=R(b-a,n_);assert r.is_integer;return f'A plant was {a} cm tall in week 0 and {b} cm tall in week {n_}. The model $h={a}+{r}t$ is used for week 200. What is the main problem?',f'!It assumes the plant grows {r} cm every week forever.',[f'!The slope should be {b-a}.','!A linear model never has units.','!The model is wrong at week 0.'],'The data says nothing about week 200.'
@q('P02-06','',(100,),(80,),(60,),(120,))
def _(p):
    A=p*p//8;assert p*p%8==0;return f'A fence of {p} m makes three sides of a rectangle. A wall is the fourth side. What is the largest area, in square meters?',str(A),[str(p*p//16),str(p*p//4),str(p*p//8+p),str(p//4*(p//4)+5)],f'$A=x({p}-2x)$. The top is at $x={m(R(p,4))}$.'
@q('P02-06','',(2,45,6),(3,24,8),(5,28,7),ty=1)
def _(x1,y1,x2):
    k_=x1*y1;r=R(k_,x2);return f'$y$ is inversely proportional to $x$, and $y={y1}$ when $x={x1}$. Find $y$ when $x={x2}$.',r,[R(y1*x2,x1),k_,R(k_,x2**2),y1-(x2-x1),R(y1,x2)],f'$xy={k_}$'
@q('P02-06','',(1,3,-4,2),(2,5,3,-1),(3,-2,5,-4))
def _(h_,k_,p,dummy):
    a=dummy;y_=a*(p-h_)**2+k_;return f'A quadratic model has the vertex $({h_},{k_})$ and passes through $({p},{y_})$. Its leading coefficient is',a,[-a,R(1,a) if abs(a)>1 else 2*a,R(y_-k_,p-h_),y_,a*(p-h_)],f'${y_}=a({p}-({h_}))^2{sg(k_)}$'
@q('P05-02','c',((1,0,-5,1),2),((1,0,-7,3),2),((1,-4,0,2),0),((1,2,-6,-3),2),ty=0)
def _(c,_i):
    r=sorted(fsol(lambda v:ev(c,v),-9.03,9.01));s=[f'{v:.3f}' for v in r];g=s[-1];return f'To 3 decimal places, the greatest zero of $f(x)={pl(c)}$ is',g,[s[1],f'{r[-1]+.1:.3f}',f'{-r[0]:.3f}',f'{r[-1]*.9:.3f}'],'Graph it. Use the command for a zero.'
@q('P05-02','c',(2,5),(3,8),(1.5,6))
def _(b,c):
    r=fsol(lambda v:b**v-c+v,-1,9)[0];s=f'{r:.3f}';return f'To 3 decimal places, the solution of ${b}^x={c}-x$ is',s,[f'{math.log(c)/math.log(b):.3f}',f'{r+.25:.3f}',f'{c-r:.3f}',f'{r/2:.3f}'],'Graph both sides. Read $x$ where they meet.'
@q('P05-02','c',(1,-4,1),(1,-5,3),(2,-5,1))
def _(a,b,d):
    # local minimum of a x^3 + b x^2 + d
    X=R(-2*b,3*a);f=lambda v:a*v**3+b*v**2+d;Y=f(X);return f'What is the local minimum value of $f(x)={pl([a,b,0,d])}$, to 3 decimal places?',f'{float(Y):.3f}',[f'{float(X):.3f}',f'{float(d):.3f}',f'{float(Y)+1:.3f}',f'{-float(Y):.3f}'],f'It is at $x\\approx{float(X):.3f}$. The value is the $y$.'
@q('P05-02','',(3,),(5,),(7,))
def _(b):
    return rf'A calculator has only the keys \textsf{{log}} and \textsf{{ln}}. Which entry gives $\log_{b}20$?',rf'\frac{{\ln 20}}{{\ln {b}}}',[rf'\frac{{\ln {b}}}{{\ln 20}}',rf'\ln\frac{{20}}{{{b}}}',rf'{b}\ln 20'],'Change of base.'
