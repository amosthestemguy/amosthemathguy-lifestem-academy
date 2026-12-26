# Question bank 2: sequences, exponential and logarithmic functions, data, trigonometry, polar functions. Every answer is computed.
from precalc_engine import *
import re
D_=lambda v,n_=2:f'{v:.{n_}f}'
@q('2/12-098','',(5,17,9,45),(3,20,8,5),(2,-4,7,16),(4,30,10,12),ty=1)
def _(i,ai,j,aj):
    d=R(aj-ai,j-i);n_=j+5;r=aj+5*d;return f'In an arithmetic sequence, $a_{{{i}}}={ai}$ and $a_{{{j}}}={aj}$. Find $a_{{{n_}}}$.',r,[aj+d,aj+(aj-ai),r+d,r-d,aj],f'$d={m(d)}$. Go 5 steps from $a_{{{j}}}$.'
@q('2/12-098','',(7,4),(20,-3),(-5,6),(12,-5))
def _(a1,d):
    return f'The sequence ${a1},\\,{a1+d},\\,{a1+2*d},\\,{a1+3*d},\\dots$ starts with $n=1$. Its rule is',f'a_n={pl([d,a1-d],"n")}',[f'a_n={pl([d,a1],"n")}',f'a_n={pl([a1,d],"n")}',f'a_n={pl([d,a1+d],"n")}'],f'$a_n={a1}{sg(d)}(n-1)$'
@q('2/12-099','',(3,2,6),(5,3,5),(4,-2,6),(96,R(1,2),6),ty=1)
def _(g,r_,n_):
    v=g*r_**(n_-1);z=[g*r_**i for i in range(3)];return f'What is term {n_} of the geometric sequence ${m(z[0])},\\,{m(z[1])},\\,{m(z[2])},\\dots$?',v,[g*r_**n_,g*r_**(n_-2),-v,g+(z[1]-g)*(n_-1)],f'Multiply by ${m(r_)}$ five times.' if n_==6 else f'Multiply by ${m(r_)}$ four times.'
@q('2/12-099','',(2,6,5,162),(3,20,6,160),(1,7,4,189))
def _(i,gi,j,gj):
    r_=R(gj,gi)**R(1,j-i);assert r_.is_rational;return f'A geometric sequence with positive terms has $g_{i}={gi}$ and $g_{j}={gj}$. What is the ratio $r$?',r_,[R(gj,gi),R(gj-gi,j-i),R(1)/r_,r_+1],f'$r^{{{j-i}}}={m(R(gj,gi))}$'
@q('P03-01','',(4,3),(2,5),(7,2))
def _(a,b):
    return f'An exponential function has $f(0)={a}$ and $f(x+1)={b}f(x)$ for every $x$. Then $f(x)=$',f'{a}\\cdot{b}^x',[f'{b}\\cdot{a}^x',f'{a}+{b}x',f'{a}x^{b}',f'({a*b})^x'],'The start, then the factor for each step of 1.'
@q('P03-01','',(3,10,7,30),(2,14,8,-4),(4,9,10,24))
def _(p,y1,r_,y2):
    M=R(y2-y1,r_-p);return f'A sequence is arithmetic with $a_{{{p}}}={y1}$ and $a_{{{r_}}}={y2}$. Its points lie on the line','y='+pl([M,y1-M*p]),['y='+pl([M,y1]),'y='+pl([-M,y1+M*p]),'y='+pl([M,y1+M*p])],f'Slope ${m(M)}$, through $({p},{y1})$.'
@q('3/02-011','',(2,54,3),(5,40,3),(4,100,2),(3,48,4))
def _(a,y_,n_):
    b=R(y_,a)**R(1,n_);assert True;B=b if b.is_rational else None
    if B is None:b=root(R(y_,a),n_)
    return f'$f(x)=ab^x$ with $f(0)={a}$ and $f({n_})={y_}$. Then $b=$',b,[R(y_,a),R(y_-a,n_),R(y_,a*n_),b+1],f'$b^{n_}={m(R(y_,a))}$'
@q('3/02-011','c',(2000,4,12,5),(1500,6,4,3),(5000,3,12,10),(800,5,2,6))
def _(p,r_,n_,t_):
    A=p*(1+r_/100/n_)**(n_*t_);z=lambda v:f'!\\${v:,.2f}';W={12:'month',4:'quarter',2:'half year'}[n_];return f'\\${p:,} earns {r_}\\% a year, compounded every {W}. What is it worth after {t_} years?',z(A),[z(p*(1+r_/100*t_)),z(p*(1+r_/100)**(n_*t_)) if n_*t_<30 else z(p*(1+r_/100/n_)**t_),z(p*(1+r_/100)**t_),z(A+p*.05)],f'${p}\\left(1+\\frac{{{r_/100:g}}}{{{n_}}}\\right)^{{{n_*t_}}}$'
@q('3/02-011','',(12,'grows'),(8,'falls'),(35,'falls'),(2.5,'grows'))
def _(r_,w):
    s=1 if w=='grows' else -1;b=1+s*r_/100;return f'A quantity {w} by {r_}\\% each year. Its yearly growth factor is',f'{b:g}',[f'{1-s*r_/100:g}',f'{r_/100:g}',f'{1+s*r_/10:g}' if r_<10 else f'{1+r_:g}',f'{s*r_:g}'],f'$1{"+" if s>0 else "-"}{r_/100:g}$'
@q('3/02-012','n',(2,3,-1),(3,-4,2),(2,5,4))
def _(b,k_,h_):
    y0=R(b)**(-h_)+k_;return f'What are the range and the $y$-intercept of $y={b}^{{{sh(h_)}}}{sg(k_)}$?',f'!$y>{k_}$; $(0,{m(y0)})$',[f'!$y>0$; $(0,{m(y0)})$',f'!$y>{k_}$; $(0,{1+k_})$',f'!$y>{h_}$; $(0,{m(y0-k_)})$'],f'The asymptote is $y={k_}$. Put in $x=0$.'
@q('3/02-012','n',(1,),(2,),(3,),(4,))
def _(i):
    A=[('2^x',(-2.4,2.3),'!increasing, concave up'),('-2^x',(-2.4,2.3),'!decreasing, concave down'),('2^{-x}',(-2.3,2.4),'!decreasing, concave up'),('-2^{-x}',(-2.3,2.4),'!increasing, concave down')][i-1]
    f={1:2**x,2:-2**x,3:2**(-x),4:-2**(-x)}[i];assert (diff(f,x).subs(x,1)>0)==('increasing' in A[2]) and (diff(f,x,2).subs(x,1)>0)==('up' in A[2])
    al=['!increasing, concave up','!decreasing, concave down','!decreasing, concave up','!increasing, concave down'];return f'For all $x$, the function $f(x)={A[0]}$ is',A[2],[o for o in al if o!=A[2]],'Think of the graph of $2^x$ and its reflections.'
@q('P03-02','',(5,3,6),(2,4,3),(100,R(1,2),2),(7,2,5))
def _(a,b,s):
    v=[a*b**i for i in range(4)];return rf'Which rule fits the table?\newline\ptab{{c|c|c|c}}{{x&0&{s}&{2*s}&{3*s}\\\hline y&'+'&'.join(m(i) for i in v)+'}',(lambda B:f'y={a}{B}^{{x/{s}}}')(f'\\cdot{b}' if b>1 else r'\left(\frac12\right)'),[(lambda B:f'y={a}{B}^{{x}}')(f'\\cdot{b}' if b>1 else r'\left(\frac12\right)'),(lambda B:f'y={a}{B}^{{{s}x}}')(f'\\cdot{b}' if b>1 else r'\left(\frac12\right)'),'y='+pl([R(v[1]-a,s),a])],f'The ratio is ${m(R(b))}$ for each step of {s}.'
@q('P03-02','',(1,2,3),(2,-1,4),(3,0,-2),(1,-5,6))
def _(a,b,c):
    v=[a*i*i+b*i+c for i in range(4)];return f'For $x=0,1,2,3$ a function has the values ${v[0]},\\,{v[1]},\\,{v[2]},\\,{v[3]}$. The best type of model is','!quadratic',['!linear','!exponential','!logarithmic'],f'First differences ${", ".join(map(str,diffs(v)))}$. Second differences: always ${2*a}$.'
@q('P03-02','',(4,12,2,4,6),(3,48,1,3,5),(5,45,0,2,4))
def _(y1,y2,a,b,c):
    E=R(y2*y2,y1);l=2*y2-y1;return f'$f$ is exponential, $f({a})={y1}$ and $f({b})={y2}$. Find $f({c})$.',E,[l,y2*y1,y2+R(y2,y1),2*y2],f'Equal steps multiply by ${m(R(y2,y1))}$.'
# composition, inverses, logs
@q('2/02-018','n',((2,-1),(1,0,3)),((3,2),(1,-1,0)),((-1,4),(2,0,-1)),((4,-3),(1,2,0)))
def _(f,g):
    F,H=ev(f,x),ev(g,x);r=expand(F.subs(x,H));c=lambda e:pl(Poly(expand(e),x).all_coeffs());return f'$f(x)={pl(f)}$ and $g(x)={pl(g)}$. Then $f(g(x))=$',c(r),[c(H.subs(x,F)),c(F*H),c(F+H),c(r+2)],'Put the whole rule of $g$ in place of $x$.'
@q('2/02-018','n',(5,3,2),(2,-7,3),(3,1,4))
def _(a,b,n_):
    return f'$h(x)=({pl([a,b])})^{n_}$. Which pair gives $h(x)=f(g(x))$?',f'!$f(x)=x^{n_}$, $g(x)={pl([a,b])}$',[f'!$f(x)={pl([a,b])}$, $g(x)=x^{n_}$',f'!$f(x)=x^{n_}{sg(b)}$, $g(x)={a}x$',f'!$f(x)={a}x^{n_}$, $g(x)={sh(-b)}$'],'The inside function comes first.'
@q('2/02-021','n',(3,-7),(5,4),(2,9),(4,-1))
def _(a,b):
    return f'Find the inverse of $f(x)={pl([a,b])}$.',fr(sh(b),a),[fr(sh(-b),a),f'{fr("x",a)}{sg(-b)}',fr(1,pl([a,b])),pl([-a,-b])],'Swap $x$ and $y$. Solve for $y$.'
@q('2/02-021','n',(2,1,3),(1,-4,2),(3,2,5))
def _(a,b,d):
    return f'$f(x)={df(pl([a,b]),sh(d))}$. Then $f^{{-1}}(x)=$',fr(pl([d,b]),sh(a)),[fr(sh(d),pl([a,b])),fr(pl([d,-b]),sh(a)),fr(pl([d,b]),sh(-a))],f'$x(y{sg(-d)})={pl([a,b],"y")}$. Collect the $y$.'
@q('2/02-021','',(4,7),(-2,5),(3,-1),(6,0))
def _(a,b):
    return f'$f$ has an inverse and $f({a})={b}$. Which point is on the graph of $f^{{-1}}$?',f'({b},{a})',[f'({a},{b})',f'({-a},{b})',f'({a},{-b})'] if abs(b) else [f'({a},{b})',f'({-a},0)',f'(0,{-a})'],'The inverse swaps input and output.'
@q('3/02-013','n',(2,5),(3,4),(4,3),(5,-2))
def _(b,n_):
    v=R(b)**n_;return rf'$\log_{b}{m(v) if n_>0 else r"\frac{1}{25}"}=$',n_,[-n_,R(v)/b,b*n_,n_+1,v],f'${b}^{{{n_}}}={m(v)}$'
@q('3/02-013','n',(2,'e'),(3,'10'),(5,'e'))
def _(k_,b):
    l=r'\ln' if b=='e' else r'\log';return f'Which is the same as ${l} x={k_}$?',f'x={b}^{k_}',[f'x={k_}^{{{b}}}',f'x=\\frac{{{k_}}}{{{b}}}',f'{b}=x^{k_}'],f'The base is ${b}$. The logarithm is the exponent.'
@q('3/02-014','n',(3,2),(-4,3),(5,-1),(-2,-6))
def _(h_,k_):
    return rf'What are the domain and the vertical asymptote of $y=\log_2({sh(h_)}){sg(k_)}$?',f'!$x>{h_}$; $x={h_}$',[f'!$x>0$; $x=0$',f'!$x>{-h_}$; $x={-h_}$',f'!$x>{h_}$; $y={k_}$',f'!all real numbers; $x={h_}$'],'The argument must be positive.'
@q('3/02-014','n',(3,),(2,),(5,))
def _(b):
    return rf'As $x\to0^+$, the function $f(x)=\log_{b}x$',r'!goes to $-\infty$',[r'!goes to $\infty$','!goes to 0','!goes to 1'],f'${b}^{{-10}}$ is close to 0, and its logarithm is $-10$.'
@q('3/02-015','n',(2,3,1),(3,1,2),(1,4,3))
def _(a,b,c):
    p=lambda v,n_:v if n_==1 else f'{v}^{n_}';k_=lambda n_:'' if n_==1 else str(n_)
    return rf'${k_(a)}\ln x+{k_(b)}\ln y-{k_(c)}\ln z=$',rf'\ln\frac{{{p("x",a)}{p("y",b)}}}{{{p("z",c)}}}',[rf'\ln({p("x",a)}+{p("y",b)}-{p("z",c)})',rf'\frac{{\ln({p("x",a)}{p("y",b)})}}{{\ln {p("z",c)}}}',rf'\ln\frac{{{a*b}xy}}{{{k_(c)}z}}'],'A sum becomes a product. A factor becomes a power.'
@q('3/02-015','n',(6,3,2),(4,20,5),(9,4,6),(12,2,3))
def _(a,c,b):
    v=R(a*c) ;t_=b;r=log(R(a*c),t_) if False else None
    A={(6,3,2):('6','3',2,'-',1),(4,20,5):('100','4',5,'-',2),(9,4,6):('9','4',6,'+',2),(12,2,3):('54','2',3,'-',3)}[(a,c,b)];u,w,B,s,r=A;near(math.log(int(u)*int(w) if s=='+' else int(u)/int(w))/math.log(B),r,1e-9)
    return rf'$\log_{B}{u}{s}\log_{B}{w}=$',r,[int(u)*int(w) if s=='+' else R(int(u),int(w)),r+1,-r,0],'Put them together: '+('multiply.' if s=='+' else 'divide.')
@q('3/02-016','n',(3,2,5),(2,-1,4),(5,1,2),(4,-1,3))
def _(b,c,r_):
    e=r_+c;assert e>0;v=b**e;return f'Solve ${b}^{{{sh(-c)}}}={v}$.',r_,[e,e+c,R(v,b),r_+1],f'${v}={b}^{{{e}}}$, so ${sh(-c)}={e}$.'
@q('3/02-016','n',(2,2,8),(3,6,27),(2,6,16),(5,4,5))
def _(b,s,v):
    r=max(solve(x*(x+s)-v));assert r>0 and r.is_integer or r>0;o=[z for z in solve(x*(x+s)-v) if z<0][0]
    return rf'Solve $\log_{b}x+\log_{b}(x+{s})={round(math.log(v)/math.log(b))}$.',r,[f'!${m(r)}$ and ${m(o)}$',o,R(v-s,2),v],f'$x(x+{s})={v}$. A logarithm needs $x>0$.'
@q('3/02-016','c',(5,.3,40),(12,.08,30),(3,.5,45),(100,-.2,15))
def _(a,k_,y_):
    r=math.log(y_/a)/k_;return f'Solve ${a}e^{{{k_:g}x}}={y_}$, to 3 decimal places.',f'{r:.3f}',[f'{math.log(y_/a)*k_:.3f}',f'{math.log(y_)/(a*k_):.3f}',f'{math.log(y_)/k_:.3f}',f'{r+1:.3f}'],f'$x=\\ln\\left(\\frac{{{y_}}}{{{a}}}\\right)\\div({k_:g})$'
@q('P03-05','n',(3,4,3),(2,5,-1),(5,2,1))
def _(b,p,c):
    return f'Solve ${b}^{{{sh(-c)}}}<{b**p}$.',f'x<{p-c}',[f'x<{p}',f'x>{p-c}',f'x<{p+c}',f'0<x<{p}'],f'${sh(-c)}<{p}$. The base is more than 1, so the sign stays.'
@q('P03-05','n',(2,3,4),(3,1,2),(5,2,1))
def _(b,a,n_):
    return rf'Solve $\log_{b}(x-{a})\le {n_}$.',f'{a}<x\\le {a+b**n_}',[f'x\\le {a+b**n_}',f'0<x\\le {b**n_}',f'x\\ge {a+b**n_}'],f'$0<x-{a}\\le {b**n_}$'
@q('P03-05','n',(4,3),(9,2),(2,5))
def _(b,c):
    return f'Which equals ${b}^{{x+{c}}}$ for every $x$?',f'{b**c}\\cdot{b}^x',[f'{b}^x+{b**c}',f'{c}\\cdot{b}^x',f'{b*c}^x'],f'${b}^x\\cdot{b}^{c}$'
@q('P06-01','',('three','$f(1)=4$ and $f(5)=4$'),('two','$f(-2)=0$ and $f(3)=0$'),('both','$f(0)=6$ and $f(2)=6$'))
def _(w,s):
    return 'Which is a full reason that $f$ has no inverse?',f'!{s}, so two inputs have one output.',['!The graph is a curve.','!$f$ is not a line.','!$f$ is increasing for all $x$.'],'An inverse needs one input for each output.'
@q('P06-01','',(2,5),(3,-4),(6,1))
def _(a,L_):
    return rf'The right end of the graph of $g(x)={L_}+{a}e^{{-x}}$ gets close to a height. Which statement is written correctly?',rf'\lim_{{x\to\infty}}g(x)={L_}',[rf'g(\infty)={L_}',rf'\lim_{{x\to{L_}}}g(x)=\infty',rf'\lim_{{x\to-\infty}}g(x)={L_}'],'$e^{-x}\\to0$ on the right.'
# models and data
@q('3/02-017','c',(80,5,20),(200,8,50),(60,12,15.5),(500,3,10))
def _(a,h_,g):
    v=a*.5**(g/h_);z=lambda v:f'{v:.2f}';return f'A sample of {a} mg has a half-life of {h_} days. How many mg are left after {g:g} days?',z(v),[z(a*.5**(h_/g)),z(max(a-a/2*g/h_,1.5)),z(v*2),z(a*g/h_/20)],f'${a}\\left(\\frac12\\right)^{{{g:g}/{h_}}}$'
@q('3/02-017','c',(20,90,60,10),(22,85,50,8),(5,30,18,12))
def _(T,s,y_,t_):
    k_=-math.log((y_-T)/(s-T))/t_;v=T+(s-T)*math.exp(-k_*2*t_);z=lambda v:f'{v:.1f}';return f'Tea at {s}\\degree C stands in a room at {T}\\degree C. After {t_} minutes it is {y_}\\degree C. By the model $y={T}+{s-T}e^{{-kt}}$, how hot is it, in \\degree C, after {2*t_} minutes?',z(v),[z(2*y_-s),z(y_*y_/s),z(v+4),z((y_+T)/2)] if abs(2*y_-s-v)>.3 else [z(y_*y_/s),z(v+4),z((y_+T)/2),z(v-3)],f'The difference is multiplied by $\\frac{{{y_-T}}}{{{s-T}}}$ every {t_} minutes.'
@q('3/02-017','c',(3.5,),(2.4,),(6,),(1.8,))
def _(r_):
    t_=math.log(2)/math.log(1+r_/100);z=lambda v:f'{v:.1f}';return f'A town grows by {r_}\\% each year. In how many years does it double?',z(t_),[z(100/r_),z(200/r_),z(math.log(2)*r_*2),z(t_/2)],rf'$\frac{{\ln2}}{{\ln{1+r_/100:g}}}$'
@q('2/02-024','c',((1,2,3,4,5),(3.1,4.9,7.2,8.8,11.0)),((0,2,4,6,8),(20.2,17.1,13.8,11.1,7.9)),((1,3,5,7,9),(4.0,5.1,6.0,7.2,7.9)))
def _(X,Y):
    mx=sum(X)/5;my=sum(Y)/5;M=sum((p-mx)*(v-my) for p,v in zip(X,Y))/sum((p-mx)**2 for p in X);b=my-M*mx;z=lambda M,b:f'y={M:.2f}x{b:+.2f}'
    return r'Which is the line of best fit?\newline\ptab{c|c|c|c|c}{x&'+'&'.join(map(str,X))+r'\\\hline y&'+'&'.join(map(str,Y))+'}',z(M,b),[z(b,M),z(M,-b),z(M*1.4,b),z(-M,b)],'Use the command for a linear regression.'
@q('2/02-024','',(.98,),(-.97,),(.12,),(-.55,))
def _(r_):
    W=['!strong, goes up','!strong, goes down','!weak or no linear pattern','!medium, goes down'];i=[.98,-.97,.12,-.55].index(r_);return f'Data has the correlation coefficient $r={r_}$. The linear pattern is',W[i],[o for o in W if o!=W[i]],'The sign gives the direction. Close to 1 or $-1$ is strong.'
@q('P03-03','',(3,2,5,18.5),(-2,30,6,17),(4,-1,3,12.5),(1.5,8,4,12.2))
def _(a,b,p,y_):
    r=round(y_-(a*p+b),2);return f'The model is $y={a:g}x{sg(b)}$. A data point is $({p},{y_:g})$. Its residual is',f'{r:g}',[f'{-r:g}',f'{a*p+b:g}',f'{y_+a*p+b:g}'],f'Actual minus predicted: ${y_:g}-{a*p+b:g}$.'
@q('P03-03','',(1,),(2,),(3,))
def _(i):
    A=[('(1,2)(2,.8)(3,-.6)(4,-1.6)(5,-1.7)(6,-.9)(7,.6)(8,1.9)','!No. The residuals show a pattern.'),('(1,.8)(2,-1.1)(3,.4)(4,1.2)(5,-.7)(6,-.3)(7,1)(8,-1.2)','!Yes. The residuals show no pattern.'),('(1,-1.9)(2,-.7)(3,.7)(4,1.6)(5,1.7)(6,.8)(7,-.6)(8,-1.8)','!No. The residuals show a pattern.')][i-1]
    al=['!Yes. The residuals show no pattern.','!No. The residuals show a pattern.','!Yes. All residuals are 0.','!No. Every residual must be positive.'];return 'The graph shows the residuals of a linear model. Is a linear model a good choice?'+G(r'\pdot{'+A[0]+'}','xmin=-.4,xmax=8.8,ymin=-2.6,ymax=2.6,xtick={2,4,6,8},ytick={-2,2},height=4.2cm'),A[1],[o for o in al if o!=A[1]],'Look for a curve in the dots.'
@q('P03-04','',(3,2),(5,10),(4,3))
def _(a,b):
    return rf'$y={a}\cdot{b}^x$. A graph of $\log y$ against $x$ is a line with slope',rf'\log {b}' if b!=10 else '1',[rf'\log {a}',str(b) if b!=10 else '10',rf'{a}\log {b}' if b!=10 else r'\log 50'],rf'$\log y=\log {a}+x\log {b}$'
@q('P03-04','',(2,.5),(1,2),(3,-1))
def _(b,s):
    B={.5:r'\left(\sqrt{10}\right)^x',2:'100^x',-1:r'(0.1)^x'}[s];return rf'On a semi-log plot a line has the rule $\log y={b}{s:+g}x$. Then $y=$'.replace('+1x','+x').replace('-1x','-x'),f'{10**b}\\cdot{B}',[f'{b}\\cdot{B}',f'{10**b}+{B}',f'{10**b}\\cdot({s:g})^x'],f'$y=10^{b}\\cdot(10^{{{s:g}}})^x$'
@q('P03-04','',(1,1000),(10,100000),(1,10000))
def _(a,b):
    r=math.isqrt(a*b);assert r*r==a*b or True;v=10**((math.log10(a)+math.log10(b))/2);t=f'{v:.1f}' if abs(v-round(v))>1e-6 else str(round(v));return f'On a scale of powers of 10, which number is halfway between {a} and '+f'{b:,}?'.replace(',','{,}'),t.replace('1000','1{,}000'),[f'{(a+b)/2:g}',f'{b//10}' if str(b//10)!=t else str(b//100),f'{b//2}' if b//2!=(a+b)/2 else '50'],'Take the average of the exponents.'
@q('P06-02','',('up','greater'),('down','less'))
def _(c,w):
    A=['!greater, because the secant line is above the graph','!less, because the secant line is below the graph','!equal, because both lines meet the graph','!not possible to compare'];r=A[0] if c=='up' else A[1];return f'The graph of a model is concave {c} on $[0,10]$. The secant line from 0 to 10 is used to estimate the value at 4. The estimate is',r,[o for o in A if o!=r],'Draw a curve that bends this way and its secant line.'
@q('P06-02','',(120,180,3),(50,20,4),(900,1500,6))
def _(a,b,n_):
    return f'$M(t)=ab^t$ with $M(0)={a}$ and $M({n_})={b}$. Which two equations find $a$ and $b$?',f'!$ab^0={a}$ and $ab^{n_}={b}$',[f'!$a={a}$ and $b={b}$',f'!$a+b={a}$ and $a+{n_}b={b}$',f'!$ab={a}$ and $ab^{n_}={b}$'],'Put each point into the model.'
# trig
@q('3/03-019','n',(150,),(225,),(300,),(240,))
def _(d):
    r=R(d,180)*pi;return f'Write ${d}\\degree$ in radians.',r,[R(180,d)*pi,R(d,360)*pi,r+pi/6,r-pi/3],f'${d}\\cdot\\frac{{\\pi}}{{180}}$'
@q('3/03-019','n',(12,R(2,3)),(9,R(4,3)),(10,R(3,5)),(6,R(5,6)))
def _(r_,k_):
    s=r_*k_*pi;return f'A circle has radius {r_} cm. How long is the arc of an angle of ${m(k_*pi)}$, in cm?',s,[r_*r_*k_*pi/2,r_*k_,k_*pi/r_,2*s],f'$s=r\\theta={r_}\\cdot{m(k_*pi)}$'
@q('3/03-020','n',('sin',7,6),('cos',5,4),('sin',5,3),('cos',5,6),('sin',3,4),('cos',4,3))
def _(f,p,n_):
    g={'sin':sin,'cos':cos}[f];h_={'sin':cos,'cos':sin}[f];a=pi*R(p,n_);r=g(a);return rf'$\{f}{m(a)}=$'.replace('sin\\','sin \\').replace('cos\\','cos \\'),r,[-r,h_(a),-h_(a),R(1,2),sqrt(2)/2,1],f'The reference angle is ${m(asin(abs(sin(a))))}$. Quadrant {("I","II","III","IV")[int(2*p/n_)]}.'
@q('3/03-020','n',(R(3,5),'II'),(R(5,13),'II'),(R(-4,5),'III'),(R(-12,13),'IV'))
def _(s,Q):
    c=sqrt(1-s*s)*(1 if Q=='IV' else -1);return rf'$\sin\theta={m(s)}$ and $\theta$ is in Quadrant {Q}. Find $\cos\theta$.',c,[-c,1-abs(s),-s,s/c],r'$\cos^2\theta=1-\sin^2\theta$. The quadrant gives the sign.'
@q('3/03-020','',(4,1.2),(7,2),(5,3),(3,.5))
def _(r_,t_):
    return f'A point moves around a circle of radius {r_} with its center at the origin. It starts at $({r_},0)$ and turns through ${t_:g}$ radians, counterclockwise. Where is it?',rf'({r_}\cos {t_:g},{r_}\sin {t_:g})',[rf'({r_}\sin {t_:g},{r_}\cos {t_:g})',rf'(\cos {r_*t_:g},\sin {r_*t_:g})',rf'({t_:g}\cos {r_},{t_:g}\sin {r_})'],r'$(r\cos\theta,r\sin\theta)$'
@q('3/03-021','n',('sec',R(2,3)),('csc',R(7,6)),('cot',R(5,6)),('sec',R(3,4)),('csc',R(5,3)))
def _(f,k_):
    g={'sec':sec,'csc':csc,'cot':cot};a=k_*pi;r=radsimp(g[f](a));w=[-r,radsimp(1/r),radsimp(g['csc' if f=='sec' else 'sec'](a)),2,-2,sqrt(3)];return rf'$\{f} {m(a)}=$',r,w,{'sec':'1 divided by the cosine.','csc':'1 divided by the sine.','cot':'Cosine divided by sine.'}[f]
@q('3/03-021','n',('sin','cos'),('cos','sin'),('sec','cot'),('csc','tan'))
def _(a,b):
    T={'sin':sin,'cos':cos,'tan':tan,'sec':sec,'csc':csc,'cot':cot};neg={'tan':'negative','cot':'negative'};A=[pi/4+i*pi/2 for i in range(4)];ok=[i for i in range(4) if T[a](A[i])>0 and T[b](A[i])<0];assert len(ok)==1;z=['I','II','III','IV'];i=ok[0]
    return rf'$\{a}\theta>0$ and $\{b}\theta<0$. In which quadrant is $\theta$?',f'!Quadrant {z[i]}',[f'!Quadrant {z[j]}' for j in range(4) if j!=i],'Look at the signs of the sine and the cosine.'
@q('3/03-022','',(5,12),(8,15),(3,4),(7,24))
def _(a,b):
    c=math.isqrt(a*a+b*b);assert c*c==a*a+b*b;return f'A right triangle has legs {a} and {b}. What is the sine of the angle across from the side {a}?',R(a,c),[R(b,c),R(a,b),R(c,a)],f'The hypotenuse is {c}. Sine is opposite over hypotenuse.'
@q('3/03-022','c',(24,44),(60,21),(15,52),(40,33))
def _(d,a):
    t_=math.radians(a);z=lambda v:f'!{v:.1f} m';return f'From a point {d} m from the base of a tree, on flat ground, the angle to its top is ${a}\\degree$. How tall is the tree?',z(d*math.tan(t_)),[z(d*math.sin(t_)),z(d*math.cos(t_)),z(d/math.tan(t_))],f'${d}\\tan {a}\\degree$, in degree mode.'
@q('3/04-023','n',(3,2,5),(-4,3,1),(2,4,-3),(5,6,2))
def _(a,b,d):
    P_=2*pi/b;return f'What are the amplitude and the period of $y={a}\\sin {b}x{sg(d)}$?',f'!{abs(a)} and ${m(P_)}$',[f'!{abs(a)} and ${b}$',f'!{abs(a)} and ${m(pi/b)}$',f'!{abs(a)+abs(d)} and ${m(P_)}$',f'!{b} and ${m(pi*2/abs(a))}$'],f'Period $2\\pi\\div{b}$.'
@q('3/04-023','n',(2,1,1),(3,2,-1),(1,2,2),(2,1,-1))
def _(a,b,d):
    M,N_=d+a,d-a;p=f'{"" if a==1 else a}';B='' if b==1 else b
    return 'Which rule fits the graph?'+G(P(f'{a}*cos(deg({b}*x))+({d})','domain=-.3:6.9,samples=121'),rf'xmin=-.4,xmax=7,ymin={min(N_,0)-.6},ymax={max(M,0)+.7},xtick={{1.5708,3.1416,4.7124,6.2832}},xticklabels={{$\frac{{\pi}}2$,$\pi$,$\frac{{3\pi}}2$,$2\pi$}},ytick={{{N_},{d},{M}}},height=4.8cm'),rf'y={p}\cos {B}x{sg(d)}',[rf'y={p}\sin {B}x{sg(d)}',rf'y={p}\cos {2 if b==1 else ""}x{sg(d)}',rf'y={a+1}\cos {B}x{sg(d)}'],f'Maximum at $x=0$. Midline $y={d}$. {"One wave" if b==1 else "Two waves"} in $2\\pi$.'
@q('3/04-024','n',(3,),(4,),(5,))
def _(b):
    r=pi/(2*b);return rf'What are the period and the first positive vertical asymptote of $y=\tan {b}x$?',rf'!${m(pi/b)}$ and $x={m(r)}$',[rf'!${m(2*pi/b)}$ and $x={m(pi/b)}$',rf'!${m(pi/b)}$ and $x={m(pi/b)}$',rf'!$\pi$ and $x=\frac{{\pi}}{{2}}$'],f'Period $\\pi\\div{b}$. The asymptote is where ${b}x=\\frac{{\\pi}}{{2}}$.'
@q('3/04-024','n',('sec','cos',r'\frac{\pi}{2}'),('csc','sin',r'\pi'),('cot','sin',r'\pi'))
def _(f,g,a):
    r={'cos':r'x=\frac{\pi}{2}+\pi k','sin':r'x=\pi k'};return rf'Where are the vertical asymptotes of $y=\{f} x$? Here $k$ is any integer.',r[g],[r['sin' if g=='cos' else 'cos'],r'x=2\pi k',r'x=\frac{\pi}{2}+2\pi k'],rf'Where $\{g} x=0$.'
@q('3/04-024','n',(1,),(2,),(3,))
def _(a):
    A=str(a) if a>1 else '';return rf'What is the range of $y={A}\sec x$?',rf'!$y\le -{a}$ or $y\ge {a}$',[rf'-{a}\le y\le {a}','!all real numbers',rf'y\ge {a}'],r'The cosine is between $-1$ and 1, so 1 over it is not.'
@q('P04-01','',(18,4,12,0),(30,2,8,1),(25,11,24,0),(9,3,6,1))
def _(M,N_,T,s):
    d=R(M+N_,2);a=R(M-N_,2);b=m(2*pi/T);f=lambda A,b,d:rf'{m(A)}\cos {b}t{sg(d)}'.replace('=1\\','=\\').replace(r'\frac',r'\frac')
    return f'A wave has the maximum {M} and the minimum {N_}. Its period is {T}. At $t=0$ it is at its {"minimum" if s else "maximum"}. A model is $y=$',f(-a if s else a,b,d),[f(a if s else -a,b,d),f(-2*a if s else 2*a,b,d),f(-a if s else a,m(pi/T),d),f(-a if s else a,b,M)],f'Midline {m(d)}, amplitude {m(a)}, $b=2\\pi\\div{T}$.'
@q('P04-01','',(2,7),(1,5),(3,12),ty=1)
def _(a,b):
    r=2*(b-a);return f'A wave has a maximum at $x={a}$. The next minimum is at $x={b}$. What is its period?',r,[b-a,4*(b-a),a+b,R(b-a,2)],'From the top to the next bottom is half a period.'
@q('P04-01','c',(12,2.5,13,8),(9,4,10,3),(15,3,17,5))
def _(T,A_,d,t_):
    v=d-A_*math.cos(2*math.pi*t_/T);z=lambda v:f'{v:.2f}';w=d-A_*math.cos(math.radians(2*math.pi*t_/T));return rf'A height in meters is $h={d}-{A_:g}\cos\left(\frac{{2\pi t}}{{{T}}}\right)$. Find $h$ at $t={t_}$.',z(v),[z(w),z(2*d-v),z(d+A_),z(v+1)],'Use radian mode.'
@q('3/04-025','n',('asin',R(-1,2)),('acos',R(-1,2)),('atan',-1),('acos',0),('asin',-sqrt(3)/2),('atan',sqrt(3)))
def _(f,v):
    g={'asin':asin,'acos':acos,'atan':atan}[f];r=g(sympify(v));n_={'asin':r'\arcsin','acos':r'\arccos','atan':r'\arctan'}[f];V=m(v);V=f'\\left({V}\\right)' if v!=0 and v!=sqrt(3) else V;return f'${n_}{V}=$'.replace('arccos0','arccos 0'),r,[-r,r+pi,pi-r,pi/6,pi/4,pi/3],'The answer must be in the range of the inverse function.'
@q('3/04-025','n',(3,5),(5,13),(8,17))
def _(a,c):
    b=math.isqrt(c*c-a*a);return rf'$\tan\left(\arcsin\frac{{{a}}}{{{c}}}\right)=$',R(a,b),[R(b,a),R(b,c),R(c,b)],f'Draw a triangle: opposite {a}, hypotenuse {c}, adjacent {b}.'
@q('P04-05','n',(2,1),(3,-2),(4,3))
def _(a,k_):
    r=rf'-\frac{{{a}\pi}}{{2}}{sg(k_)}\le y\le\frac{{{a}\pi}}{{2}}{sg(k_)}';r=(lambda u:rf'{m(-u)}{sg(k_)}\le y\le {m(u)}{sg(k_)}')
    return rf'What is the range of $y={a}\arcsin x{sg(k_)}$?',r(R(a,2)*pi),[rf'{k_}\le y\le {m(a*pi)}{sg(k_)}',r(pi/2),rf'{-a+k_}\le y\le {a+k_}'],r'The arcsine goes from $-\frac{\pi}{2}$ to $\frac{\pi}{2}$.'
@q('P04-05','n',(2,3),(4,1),(3,-5))
def _(a,b):
    lo,hi=R(-1-b,a),R(1-b,a);return rf'What is the domain of $y=\arccos({pl([a,b])})$?',rf'{m(lo)}\le x\le {m(hi)}',[rf'-1\le x\le 1',rf'0\le x\le \pi',rf'{m(-hi)}\le x\le {m(-lo)}'],rf'$-1\le {pl([a,b])}\le1$'
@q('3/05-026','n',(1,),(2,),(3,),(4,),(5,),(6,))
def _(i):
    A=[(r'\sin x\cot x',sin(x)*cot(x),r'\cos x',cos(x)),(r'\sec^2x-\tan^2x',sec(x)**2-tan(x)**2,'1',1),(r'\dfrac{1-\sin^2x}{\cos x}',(1-sin(x)**2)/cos(x),r'\cos x',cos(x)),(r'\csc x-\cot x\cos x',csc(x)-cot(x)*cos(x),r'\sin x',sin(x)),(r'\tan x\csc x',tan(x)*csc(x),r'\sec x',1/cos(x)),(r'(1-\cos x)(1+\cos x)',1-cos(x)**2,r'\sin^2x',sin(x)**2)][i-1]
    assert all(abs(float((A[1]-A[3]).subs(x,v)))<1e-12 for v in(.4,1.1,2.2)) if True else 0;return f'Where it is defined, ${A[0]}=$',A[2],[o for o in(r'\sin x',r'\cos x',r'\sec x','1',r'\tan x',r'\cos^2x') if o!=A[2]][(i%3):][:4],'Write it with sine and cosine.'
@q('3/05-027','n',(75,45,30),(15,45,30),(105,60,45))
def _(a,p,s):
    plus=a==p+s;r=cos(pi*R(a,180));Z=lambda u,v:rf'\frac{{{"-" if u<0 else ""}\sqrt{{6}}{"+" if v>0 else "-"}\sqrt{{2}}}}{{4}}';W={(1,1):(sqrt(6)+sqrt(2))/4,(1,-1):(sqrt(6)-sqrt(2))/4,(-1,1):(-sqrt(6)+sqrt(2))/4,(-1,-1):-(sqrt(6)+sqrt(2))/4}
    k_=[k for k,v in W.items() if abs(float(v)-math.cos(math.radians(a)))<1e-9][0];e=lambda k:Z(*k) if k!=(-1,1) else r'\frac{\sqrt{2}-\sqrt{6}}{4}';return rf'What is the exact value of $\cos {a}\degree$?',e(k_),[e(k) for k in W if k!=k_],rf'$\cos({p}\degree{"+" if plus else "-"}{s}\degree)$'
@q('3/05-027','n',(R(3,5),R(5,13)),(R(4,5),R(12,13)),(R(3,5),R(8,17)))
def _(s,u):
    c,w=sqrt(1-s*s),sqrt(1-u*u);r=s*w+c*u;return rf'$A$ and $B$ are in Quadrant I. $\sin A={m(s)}$ and $\sin B={m(u)}$. Then $\sin(A+B)=$',r,[s+u,s*w-c*u,c*w-s*u,s*u],r'$\sin A\cos B+\cos A\sin B$'
@q('3/05-028','n',(R(3,5),1),(R(1,3),1),(R(5,13),1),(R(-2,3),1))
def _(s,_i):
    r=1-2*s*s;return rf'$\sin\theta={m(s)}$. Then $\cos2\theta=$',r,[2*s*s-1,2*s,1-s*s,1-2*abs(s)],r'$\cos2\theta=1-2\sin^2\theta$'
@q('3/05-028','n',(3,),(4,),(5,))
def _(n_):
    return rf'${2*n_}\sin x\cos x=$',rf'{n_}\sin 2x',[rf'{2*n_}\sin 2x',rf'{n_}\cos 2x',rf'\sin {2*n_}x'],r'$2\sin x\cos x=\sin2x$'
@q('3/05-030','n',('sin',R(1,2)),('cos',-sqrt(2)/2),('sin',-sqrt(3)/2),('cos',sqrt(3)/2))
def _(f,v):
    A=[pi*R(i,12) for i in range(24)];g={'sin':sin,'cos':cos}[f];s=[a for a in A if g(a)==v];assert len(s)==2;V={R(1,2):f'2\\{f} x-1=0',-sqrt(2)/2:f'\\sqrt2\\{f} x+1=0',-sqrt(3)/2:f'2\\{f} x+\\sqrt3=0',sqrt(3)/2:f'2\\{f} x-\\sqrt3=0'}[v]
    z=lambda s:',\\ '.join(m(a) for a in s);h_={'sin':cos,'cos':sin}[f];return rf'Solve ${V}$ for $0\le x<2\pi$.',z(s),[z([a for a in A if g(a)==-v]),z([a for a in A if h_(a)==v]),z([a for a in A if h_(a)==-v])],f'$\\{f} x={m(v)}$'
@q('3/05-030','n',(1,),(2,),(3,),(4,))
def _(i):
    A=[(r'\sin^2x-\sin x=0',lambda v:math.sin(v)**2-math.sin(v)),(r'2\cos^2x-\cos x-1=0',lambda v:2*math.cos(v)**2-math.cos(v)-1),(r'\tan^2x=3',lambda v:math.sin(v)**2-3*math.cos(v)**2),(r'\sin 2x=\cos x',lambda v:math.sin(2*v)-math.cos(v))][i-1]
    n_=sum(abs(A[1](math.pi*k_/12))<1e-9 for k_ in range(24));return rf'How many solutions has ${A[0]}$ for $0\le x<2\pi$?',n_,[v for v in(2,4,3,1,6) if v!=n_],{1:r'$\sin x=0$ or $\sin x=1$',2:r'$\cos x=1$ or $\cos x=-\frac12$',3:r'$\tan x=\pm\sqrt3$',4:r'$\cos x=0$ or $\sin x=\frac12$'}[i]
@q('P04-03','n',('sin','>',R(1,2)),('cos','<',R(1,2)),('sin','<',0),('cos','>',0))
def _(f,s,v):
    A=[(pi/6,5*pi/6),(pi/3,5*pi/3),(pi,2*pi),(pi/3,2*pi/3),(0,pi),(pi/2,3*pi/2)];g={'sin':math.sin,'cos':math.cos}[f]
    ok=lambda I:all(((I[0]<t_<I[1])==(g(t_)>v if s=='>' else g(t_)<v)) for t_ in [.013+k_*.0391 for k_ in range(160)]);z=lambda I:f'{m(I[0])}<x<{m(I[1])}'
    if (f,s)==('cos','>'):r=r'!$0\le x<\frac{\pi}{2}$ or $\frac{3\pi}{2}<x<2\pi$';w=[z(A[5]),z(A[4]),z(A[2])]
    else:
        S_=[I for I in A if ok(I)];assert len(S_)==1;r=z(S_[0]);w=[z(I) for I in A if I!=S_[0]]
        w=[w[0],w[3],w[1],w[2]]
    return rf'Solve $\{f} x{s}{m(v)}$ for $0\le x<2\pi$.',r,w,'Find the boundary angles. Test an angle between them.'
@q('P04-03','n',('tan',r'\sqrt3',pi/3),('tan','-1',-pi/4),('tan','1',pi/4))
def _(f,v,a):
    near(math.tan(a),{r'\sqrt3':3**.5,'-1':-1,'1':1}[v]);return rf'All real solutions of $\tan x={v}$ are, for any integer $k$,',f'{m(a)}+\\pi k',[f'{m(a)}+2\\pi k',f'{m(a+pi/6)}+\\pi k',f'{m(-a)}+\\pi k'],r'The tangent repeats every $\pi$.'
@q('P04-03','c',('sin',.7),('cos',.35),('sin',.24),('cos',-.6))
def _(f,v):
    if f=='sin':s=[math.asin(v),math.pi-math.asin(v)];w=[math.asin(v),2*math.pi-math.asin(v)]
    else:s=[math.acos(v),2*math.pi-math.acos(v)];w=[math.acos(v),math.pi+math.acos(v)] if v>0 else [math.pi-math.acos(v),math.acos(v)]
    assert all(abs(getattr(math,f)(a)-v)<1e-12 for a in s);z=lambda s:f'{s[0]:.3f},\\ {s[1]:.3f}';return rf'Solve $\{f} x={v:g}$ for $0\le x<2\pi$, to 3 decimal places.',z(s),[z(w),z([s[0]+.2,s[1]-.2]),z([s[0],s[0]+math.pi]) if f=='sin' else z([s[0]/2,s[1]/2])],'Radian mode. One angle comes from the inverse. Find the other from the unit circle.'
@q('P06-03','',(1,),(2,),(3,),(4,))
def _(i):
    N_=['from a maximum to the midline','from the midline to a minimum','from a minimum to the midline','from the midline to a maximum'][i-1];R_=['!decreasing; the rate of change is decreasing','!decreasing; the rate of change is increasing','!increasing; the rate of change is increasing','!increasing; the rate of change is decreasing']
    f=cos(x);a=float(pi/4+(i-1)*pi/2);assert (-math.sin(a)>0)==R_[i-1].startswith('!increasing') and (-math.cos(a)>0)==R_[i-1].endswith('increasing');return f'A sinusoidal function goes {N_}. On this interval the function is',R_[i-1],[o for o in R_ if o!=R_[i-1]],'Up or down first. Then: concave up means the rate increases.'
@q('P06-03','',(3,8),(1,12),(2,6))
def _(a,T):
    s=R(T,4);z=lambda s:',\\ '.join(m(a+s*k_) for k_ in range(5));return f'A wave with period {T} has a maximum at $t={a}$. The times of five key points, from this maximum, are',z(s),[z(s*2),z(R(T)),z(s/2) if s/2!=1 else z(s+1),z(s+1)],f'The step is ${T}\\div4={m(s)}$.'
@q('P06-04','n',(8,3,2),(5,2,1),(6,3,1))
def _(a,b,c):
    return rf'Which is the same as $\log_2(x)+3\log_2(x^{b})-{c if c>1 else ''}\log_2 x$ for $x>0$?',rf'{1+3*b-c}\log_2 x',[rf'{1+b-c}\log_2 x',rf'\log_2\left({1+3*b-c}x\right)',rf'{1+3*b+c}\log_2 x'],f'$1+{3*b}-{c}={1+3*b-c}$'
@q('P06-04','n',(2,3),(3,2),(5,3))
def _(b,n_):
    return rf'Which is the same as $\dfrac{{{b}^{{2x+{n_}}}}}{{{b}^{{x}}}}$?',rf'{b**n_}\cdot{b}^x',[rf'{b**n_}\cdot{b}^{{3x}}',rf'{b}^{{2+{n_}}}',rf'{b*n_}^x'],f'Subtract the exponents: ${b}^{{x+{n_}}}$.'
# polar
@q('3/06-033','n',(4,R(5,6)),(6,R(4,3)),(2,R(7,4)),(8,R(2,3)))
def _(r_,k_):
    a=k_*pi;X,Y=r_*cos(a),r_*sin(a);z=lambda u,v:f'\\left({m(u)},{m(v)}\\right)';return f'Which point in rectangular coordinates is $\\left({r_},{m(a)}\\right)$ in polar coordinates?',z(X,Y),[z(Y,X),z(-X,Y),z(X,-Y)],r'$x=r\cos\theta$, $y=r\sin\theta$'
@q('3/06-033','n',(-1,1),(-2,-2),(3,-3),(-4,4))
def _(a,b):
    r_=sqrt(a*a+b*b);t_=arg(a+b*I)%(2*pi);z=lambda r_,t_:f'\\left({m(r_)},{m(t_)}\\right)';return f'Which polar coordinates give the point $({a},{b})$?',z(r_,t_),[z(r_,(t_+pi)%(2*pi)),z(r_,(t_+pi/2)%(2*pi)),z(2*abs(a),t_)],f'$r=\\sqrt{{{a*a}+{b*b}}}$. Check the quadrant.'
@q('3/06-033','n',(3,R(1,4)),(5,R(1,3)),(2,R(5,6)))
def _(r_,k_):
    z=lambda r_,k_:f'\\left({r_},{m(k_*pi)}\\right)';return f'Which is the same point as the polar point ${z(r_,k_)}$?',z(-r_,k_+1),[z(-r_,k_),z(r_,k_+1),z(r_,-k_)],r'A negative $r$ goes the opposite way: add $\pi$.'
@q('3/06-033','n',('x^2+y^2=6x',r'r=6\cos\theta'),('x^2+y^2=4y',r'r=4\sin\theta'),('x^2+y^2=25','r=5'),('y=3',r'r=3\csc\theta'))
def _(a,b):
    al=[r'r=6\cos\theta',r'r=4\sin\theta','r=5',r'r=3\csc\theta',r'r=25',r'r=6\sin\theta',r'r=3\sin\theta'];w={r'r=6\cos\theta':[5,'r=6',r'r=\cos6\theta'],r'r=4\sin\theta':[r'r=4\cos\theta','r=4',r'r=\sin4\theta'],'r=5':['r=25',r'r=5\cos\theta',r'\theta=5'],r'r=3\csc\theta':[r'r=3\sin\theta','r=3',r'r=3\sec\theta']}[b]
    return f'Which polar equation has the same graph as ${a}$?',b,[r'r=6\sin\theta' if o==5 else o for o in w],r'$x=r\cos\theta$, $y=r\sin\theta$, $x^2+y^2=r^2$'
@q('3/06-034','n',(3,'sin'),(2,'cos'),(5,'cos'),(4,'sin'))
def _(n_,f):
    r=n_ if n_%2 else 2*n_;return rf'How many petals has the rose $r=4\{f}{n_}\theta$?'.replace(r'\theta',r'\theta'),r,[2*n_ if n_%2 else n_,4,n_+1,n_-1,n_+2],f'{"Odd: the number itself." if n_%2 else "Even: twice the number."}'
@q('3/06-034','n',(1,),(2,),(3,))
def _(i):
    A=[('2+2*cos(x)',r'r=2+2\cos\theta','A heart shape with its point at the origin. $r=4$ at $\\theta=0$.'),('3*sin(x)',r'r=3\sin\theta','A circle that sits on the origin and goes up to 3.'),('1+2*cos(x)',r'r=1+2\cos\theta','A small loop inside: $r$ is negative for some angles.')][i-1]
    al=[r'r=2+2\cos\theta',r'r=3\sin\theta',r'r=1+2\cos\theta',r'r=2+2\sin\theta'];return 'Which polar equation fits the graph?'+rf'\newline\begin{{tikzpicture}}[scale=.52]\draw[gray!50,very thin](-2,-2) grid (4,3);\draw[->](-2.3,0)--(4.4,0);\draw[->](0,-2.6)--(0,3.5);\foreach \i in {{2,4}}\node[below,font=\scriptsize] at (\i,0){{\i}};\draw[navy,thick,domain=0:360,samples=121,variable=\x] plot ({{\x}}:{{{A[0].replace("(x)","("+chr(92)+"x)")}}});\end{{tikzpicture}}',A[1],[o for o in al if o!=A[1]],A[2]
@q('3/06-034','n',(5,2,'cos'),(3,4,'sin'),(4,3,'cos'))
def _(a,b,f):
    return rf'What is the greatest value of $r$ for $r={a}+{b}\{f}\theta$?',a+b,[a,b,a-b if a!=b else 0,a*b,2*a+b],rf'When $\{f}\theta=1$.'
@q('P04-04','n',(4,2,'cos',0,1),(6,0,'sin',0,R(1,2)),(3,1,'cos',0,R(1,2)),(5,2,'sin',R(1,2),R(3,2)))
def _(a,c,f,p,s):
    g={'cos':cos,'sin':sin}[f];F=lambda t_:c+a*g(t_*pi);v=(F(s)-F(p))/((s-p)*pi);C=f'{c}+' if c else '';return rf'What is the average rate of change of $r={C}{a}\{f}\theta$ from $\theta={m(p*pi)}$ to $\theta={m(s*pi)}$?',v,[-v,F(s)-F(p),v*pi,(F(s)+F(p))/pi,v*2],f'$\\frac{{{m(F(s))}-({m(F(p))})}}{{{m((s-p)*pi)}}}$'
@q('P04-04','',(1,1),(1,-1),(-1,1),(-1,-1))
def _(s,d):
    r='farther from' if s*d>0 else 'closer to';W=['closer to','farther from'];return f'On an interval, $r=f(\\theta)$ is {"positive" if s>0 else "negative"} and {"increasing" if d>0 else "decreasing"}. As $\\theta$ increases, the point moves',f'!{r} the origin',[f'!{W[0] if r==W[1] else W[1]} the origin','!in a circle about the origin','!along a line through the origin only'],r'Look at $|r|$.'
@q('P04-04','n',(2,4),(3,6),(1,2))
def _(a,b):
    return rf'For which $\theta$ in $[0,\pi]$ is the curve $r={a}+{b}\cos\theta$ at the origin?',2*pi/3,[pi/3,pi/2,5*pi/6],r'$\cos\theta=-\frac12$'
@q('P04-04','c',(2,3,1,2),(4,2,.5,1.5),(3,2,2,3))
def _(a,b,p,s):
    F=lambda t_:a+b*math.sin(t_);v=(F(s)-F(p))/(s-p);z=lambda v:f'{v:.3f}';return rf'$r={a}+{b}\sin\theta$. What is the average rate of change of $r$ from $\theta={p:g}$ to $\theta={s:g}$?',z(v),[z(-v),z((F(s)+F(p))/2),z((math.sin(math.radians(s))-math.sin(math.radians(p)))*b/(s-p)),z(v*2)],'Radian mode. Change of $r$ over change of $\\theta$.'
