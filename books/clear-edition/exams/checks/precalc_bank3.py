# Question bank 3: algebra, systems, triangles, conics, linear models (CLEP chapters), and more graph questions. Every answer is computed.
from precalc_engine import *
import re
@q('2/05-039','n',(3,-2,4),(2,-3,5),(5,-1,2),(4,-2,3))
def _(a,m_,n_):
    M=-2*m_;N_=-2*n_;return f'Simplify $({a}x^{{{m_}}}y^{{{n_}}})^{{-2}}$. Use only positive exponents.',rf'\frac{{x^{{{M}}}}}{{{a*a}y^{{{-N_}}}}}',[rf'\frac{{{a*a}x^{{{M}}}}}{{y^{{{-N_}}}}}',rf'\frac{{y^{{{-N_}}}}}{{{a*a}x^{{{M}}}}}',rf'-\frac{{{2*a}x^{{{M}}}}}{{y^{{{-N_}}}}}'],rf'Multiply the exponents by $-2$. ${a}^{{-2}}=\frac{{1}}{{{a*a}}}$'
@q('2/05-039','n',(2,3),(4,5),(3,5),(5,2))
def _(a,b):
    r=R(1,a)+R(1,b);return f'${a}^{{-1}}+{b}^{{-1}}=$',r,[R(1,a+b),R(-(a+b)),R(2,a+b),R(1,a*b)],rf'$\frac{{1}}{{{a}}}+\frac{{1}}{{{b}}}$'
@q('2/08-065','n',(8,2,3),(27,-2,3),(16,3,4),(32,-3,5),(81,3,4),(64,5,6),ty=0)
def _(a,p,s):
    r=root(R(a),s)**p;return f'${a}^{{{p}/{s}}}=$',r,[-r,R(a*p,s),R(1)/r,r*2],rf'$\sqrt[{s}]{{{a}}}={root(R(a),s)}$. Then the power ${p}$.'
@q('2/08-065','n',(1,2,1,3),(2,3,3,4),(3,4,1,2),(5,6,1,3))
def _(a,b,c,d):
    r=R(a,b)-R(c,d);P_=lambda r:f'x^{{{r.p}/{r.q}}}' if r.q>1 else f'x^{{{r}}}' if r!=1 else 'x';return rf'For $x>0$, $x^{{{a}/{b}}}\div x^{{{c}/{d}}}=$',P_(r),[P_(R(a,b)+R(c,d)),P_(R(a,b)*R(c,d)),P_(R(a,b)/R(c,d)),P_(R(a+c,b+d))],f'Subtract the exponents: ${m(R(a,b))}-{m(R(c,d))}$.'
@q('2/06-049','n',(2,3),(1,4),(3,1),(5,2),ty=0)
def _(a,b):
    c=lambda v,x_:x_ if v==1 else f'{v}{x_}';return f'Factor ${c(a**3,"x^3")}-{b**3}$.',f'({c(a,"x")}-{b})({c(a*a,"x^2")}+{c(a*b,"x")}+{b*b})',[f'({c(a,"x")}-{b})^3',f'({c(a,"x")}-{b})({c(a*a,"x^2")}+{c(2*a*b,"x")}+{b*b})',f'({c(a,"x")}+{b})({c(a*a,"x^2")}-{c(a*b,"x")}+{b*b})'],'$a^3-b^3=(a-b)(a^2+ab+b^2)$'
@q('2/06-049','n',(5,7),(3,4),(4,9),(2,11))
def _(a,b):
    return f'Factor ${a*a}x^2-{b*b}$.',f'({a}x-{b})({a}x+{b})',[f'({a}x-{b})^2',f'({a*a}x-{b})(x+{b})',f'({a}x+{b})^2'],'A difference of two squares.'
@q('2/06-049','n',(2,-3),(3,5),(4,-1),(5,3))
def _(a,b):
    return f'For which $k$ is ${a*a}x^2{sg(2*a*b)}x+k$ a perfect square?',b*b,[abs(b)*2,2*a*abs(b),a*a*b*b,a*b*b],f'$({a}x{sg(b)})^2$'
@q('2/07-055','n',(3,2,1,-1),(5,-3,2,4),(4,1,-2,3),(2,5,3,-2))
def _(a,p,b,q_):
    n_=[a+b,a*q_*-1+0-b*p] ;t_=expand(a*(x-q_)+b*(x-p));c=Poly(t_,x).all_coeffs();B=f'({sh(p)})({sh(q_)})'
    return f'${df(a,sh(p))}{"+" if b>0 else "-"}{df(abs(b),sh(q_))}=$',fr(pl(c),B),[fr(a+b,B),fr(pl([c[0],-c[1]]),B),fr(a+b,f'2x{sg(-p-q_)}' if p+q_ else '2x'),fr(pl([c[0]+1,c[1]]),B)],'Use the common denominator.'
@q('2/07-055','n',(2,),(3,),(5,))
def _(a):
    return f'${df("1","x")}-{df("1",f"x+{a}")}=$',fr(a,f'x(x+{a})'),[fr(1,f'x(x+{a})'),fr(-1,str(a)),fr(f'2x+{a}',f'x(x+{a})')],f'The top is $(x+{a})-x$.'
@q('2/07-056','n',(3,),(2,),(5,))
def _(a):
    return rf'Simplify $\dfrac{{\;\frac{{1}}{{x}}+\frac{{1}}{{{a}}}\;}}{{\;\frac{{1}}{{x^2}}-\frac{{1}}{{{a*a}}}\;}}$.',fr(f'{a}x',f'{a}-x'),[fr(f'{a}x',f'x-{a}'),fr(f'{a}-x',f'{a}x'),fr(f'{a*a}x',f'{a}+x'),'x'],f'Multiply the top and the bottom by ${a*a}x^2$. Factor. Cancel $x+{a}$.'
@q('2/07-056','n',(3,2),(4,3),(5,4))
def _(a,b):
    return rf'Simplify $\dfrac{{\;\frac{{x}}{{{a}}}\;}}{{\;\frac{{x^2}}{{{b}}}\;}}$.',fr(b,f'{a}x'),[fr('x^3',str(a*b)),fr(f'{a}x',b),fr(a,f'{b}x')],'Multiply by the reciprocal of the bottom.'
# ch 2
@q('2/01-003','',(3,4,5,-6),(7,-2,3,10),(4,5,-2,17),(6,-1,2,-13),ty=1)
def _(a,b,c,d):
    r=R(d-b,a-c);return f'Solve ${pl([a,b])}={pl([c,d])}$.',r,[R(d+b,a-c),R(d-b,a+c),-r,r+1,d-b],f'${pl([a-c,0])}={d-b}$'
@q('2/01-003','',(3,4,2),(5,2,3),(2,7,4),(6,5,1))
def _(a,b,c):
    return f'Solve ${a}x-{b}y={c}$ for $y$.'.replace('-1y','-y'),fr(f'{a}x-{c}',b),[fr(f'{c}-{a}x',b),f'{a}x-{fr(c,b)}',fr(f'{a}x+{c}',b)],f'${b}y={a}x-{c}$'
@q('2/06-050','n',(2,-5,-3),(3,7,2),(2,1,-15),(6,-1,-2))
def _(a,b,c):
    s=sorted(solve(a*x*x+b*x+c));z=lambda s:',\\ '.join(m(v) for v in sorted(s));return f'Solve ${pl([a,b,c])}=0$.',z(s),[z([-v for v in s]),z([s[0]*a if s[0].q>1 else s[0],s[1]*a if s[1].q>1 else s[1]]),z([1/v for v in s]),z([s[0],-s[1]])],'Factor. Then set each factor equal to 0.'
@q('2/09-072','',(1,-6,4),(1,4,-3),(2,-8,3),(3,6,1))
def _(a,b,c):
    D=b*b-4*a*c;s=lambda B,D_:simplify(R(-B,2*a)),;h=R(-b,2*a);w=sqrt(R(D,4*a*a));z=lambda h,w:f'{m(h)}\\pm {m(w)}';return f'Solve ${pl([a,b,c])}=0$.',z(h,w),[z(-h,w),z(h,2*w),z(h,sqrt(R(b*b+4*abs(a*c),4*a*a)) if c>0 else sqrt(R(abs(b*b+4*a*c)+1,4*a*a))),z(2*h,w)],f'$b^2-4ac={D}$'
@q('2/09-072','',(2,5),(3,-4),(1,7),(4,3))
def _(a,b):
    k_=R(b*b,4*a);return f'For which $k$ has ${pl([a,b])[:-0 or None].replace("x","x^2",1).rsplit("+" if b>0 else "-",1)[0]}{sg(b)}x+k=0$ exactly one real solution?',k_,[-k_,R(b*b,a),R(abs(b),2*a),b*b],f'$b^2-4ac=0$: ${b*b}={4*a}k$'
@q('2/01-006','n',(2,3,11),(3,-6,9),(4,1,13),(5,-5,20))
def _(a,b,c):
    s=sorted([R(c-b,a),R(-c-b,a)]);z=lambda s:'!$'+m(s[0])+'$ and $'+m(s[1])+'$';return f'Solve $|{pl([a,b])}|={c}$.',z(s),[f'!${m(s[1])}$ only',z([-s[1],s[1]]) if s[0]!=-s[1] else z([0,s[1]]),z([-s[1],-s[0]]),'!no solution'],f'${pl([a,b])}={c}$ or ${pl([a,b])}={-c}$'
@q('2/03-025','n',(-3,5,17),(-2,7,1),(-4,-1,11),(-5,3,-12))
def _(a,b,c):
    r=R(c-b,a);return f'Solve ${pl([a,b])}<{c}$.',f'x>{m(r)}',[f'x<{m(r)}',f'x>{m(-r)}',f'x<{m(-r)}'],f'Dividing by ${a}$ turns the sign around.'
@q('2/03-027','n',(2,-1,7),(3,6,12),(1,-5,2),(2,3,9))
def _(a,b,c):
    l,h_=R(-c-b,a),R(c-b,a);return rf'Solve $|{pl([a,b])}|\ge {c}$.',rf'!$x\le {m(l)}$ or $x\ge {m(h_)}$',[rf'{m(l)}\le x\le {m(h_)}',rf'x\ge {m(h_)}',rf'!$x\le {m(-h_)}$ or $x\ge {m(-l)}$' if l!=-h_ else 'x\\ge 0'],'At least that far from 0: two outside parts.'
@q('2/03-027','n',(1,-4,3),(2,6,8),(1,2,5))
def _(a,b,c):
    l,h_=R(-c-b,a),R(c-b,a);return f'Solve $|{pl([a,b])}|<{c}$.',f'{m(l)}<x<{m(h_)}',[f'x<{m(h_)}',f'!$x<{m(l)}$ or $x>{m(h_)}$',f'{m(-h_)}<x<{m(-l)}'],f'${-c}<{pl([a,b])}<{c}$'
@q('2/09-069','n',(3,-3),(7,-5),(2,0),(6,0),ty=0)
def _(c,d):
    # sqrt(x+c)=x+d
    s=[v for v in solve(x+c-(x+d)**2) if v+d>=0];al=solve(x+c-(x+d)**2);
    if len(s)!=1 or not s[0].is_integer:raise AssertionError((c,d,al))
    o=[v for v in al if v!=s[0]][0];return rf'Solve $\sqrt{{x+{c}}}={pl([1,d])}$.',s[0],[f'!${s[0]}$ and ${o}$',o,'!no solution'],f'Squaring gives ${s[0]}$ and ${o}$. Check both: ${o}$ fails.'
@q('2/07-058','n',(2,3,1),(3,5,2),(1,4,3))
def _(a,b,c):
    s=solve(R(a)/x+R(b)/(x+c)-1);s=[v for v in s];return None
BANK.pop()
@q('2/07-058','n',(4,6),(3,12),(5,20),(2,6))
def _(a,b):
    r=R(a*b,a+b);return f'Solve ${df(1,a)}+{df(1,b)}={df(1,"x")}$.',r,[a+b,R(1)/r,R(a+b,2),a*b],f'Multiply by ${a*b}x$: ${a+b}x={a*b}$.'
@q('2/07-058','n',(3,2),(5,4),(4,7))
def _(a,k_):
    return rf'Solve $\dfrac{{x}}{{x-{a}}}={k_}+\dfrac{{{a}}}{{x-{a}}}$.','!no solution',[a,R(k_*a,k_-1) if k_!=2 else 2*a,0,f'!all real numbers'],f'The algebra gives $x={a}$, but then the bottom is 0.'
# ch 3
@q('2/04-029','',(2,-1,3,2,12),(1,4,2,-3,-7),(3,-5,2,1,5),(-2,7,4,3,11),ty=0)
def _(M,b,p,q_,c):
    X=R(c-q_*b,p+q_*M);Y=M*X+b;assert X.is_integer,(X,);z=lambda a,b:f'({m(a)},{m(b)})';return f'Solve $y={pl([M,b])}$ and ${pl([p])}x{"+" if q_>0 else "-"}{"" if abs(q_)==1 else abs(q_)}y={c}$.',z(X,Y),[z(Y,X),z(-X,Y),z(X,-Y),z(X+1,Y+M)],f'Put ${pl([M,b])}$ in place of $y$.'
@q('2/04-030','',(3,2,2,-5,4,-3),(2,3,4,-1,1,2),(5,2,3,-4,2,-1),(3,-4,2,5,-1,3))
def _(a,b,c,d,X,Y):
    e,f=a*X+b*Y,c*X+d*Y;l=lambda a,b,e:f'{a}x{"+" if b>0 else "-"}{"" if abs(b)==1 else abs(b)}y={e}';return f'If ${l(a,b,e)}$ and ${l(c,d,f)}$, then $x+y=$',X+Y,[X-Y,X*Y,e+f,X+Y+2],f'$x={X}$, $y={Y}$'
@q('2/04-030','n',(2,3,4),(3,-1,2),(1,5,3),(4,3,2))
def _(a,b,k_):
    return f'For which $c$ has the system ${pl([a])}x{sg(b)}y=5$, ${a*k_}x+cy=1$ no solution?'.replace('+1y','+y').replace('-1y','-y').replace('$1x','$x'),b*k_,[b,-b*k_,b+k_,a*k_],f'The lines must be parallel. Multiply the first left side by {k_}.'
@q('2/04-030','',(6,4,5,34,150),(8,5,4,27,168),(12,7,5,40,330),ty=0)
def _(A_,B_,_i,n_,T):
    a=R(T-B_*n_,A_-B_);assert a.is_integer and 0<a<n_,(a,);return rf'A hall sold {n_} tickets for \${T}. An adult pays \${A_}, a child \${B_}. How many adult tickets were sold?',a,[n_-a,R(T,A_+B_) if R(T,A_+B_).is_integer else a+2,a+5,a-3],f'$a+c={n_}$ and ${A_}a+{B_}c={T}$'
@q('2/04-034','',(2,-3,1),(-1,4,2),(3,1,-2))
def _(M,b,c):
    pts=[(0,b-1),(0,b+3),(c,M*c+b),(-5,b+2-5*M)];ok=lambda p:p[1]<M*p[0]+b and p[0]>-4;g=[p for p in [(0,b-1),(1,M+b-2),(2,2*M+b-3)] if ok(p)][M%3-0 if M%3<3 else 0];w=[(0,b+3),(1,M+b),(-5,b-5*M-1),(2,2*M+b+2)];assert not any(ok(p) for p in w) and ok(g);z=lambda p:f'({p[0]},{p[1]})';return f'Which point solves both $y<{pl([M,b])}$ and $x>-4$?',z(g),[z(p) for p in w],'Test each point in both. A point on a dashed line does not count.'
@q('P05-01','n',(1,-2,3),(-1,3,2),(2,-1,4))
def _(p,r_,k_):
    # y=x^2+k ; line through x=p,r_
    M=p+r_;b=k_-p*r_;z=lambda s:'!'+' and '.join(f'$({u},{v})$' for u,v in s);A=[(p,p*p+k_),(r_,r_*r_+k_)];assert all(M*u+b==v for u,v in A);return f'Where do $y={pl([1,0,k_])}$ and $y={pl([M,b])}$ meet?',z(sorted(A)),[z(sorted([(-u,v) for u,v in A])),z(sorted([(v,u) for u,v in A])),z([sorted(A)[0]])[0:]+' only',z(sorted([(u,v+1) for u,v in A]))],f'${pl([1,-M,k_-b])}=0$'
@q('P05-01','n',(25,7),(13,5),(34,16),(41,9))
def _(s,d):
    a,b=sqrt(R(s+d,2)),sqrt(R(s-d,2));assert a.is_integer and b.is_integer;return f'How many real solutions has the system $x^2+y^2={s}$, $x^2-y^2={d}$?','4',['1','2','0'],rf'$x=\pm{a}$ and $y=\pm{b}$: every pair works.'
@q('P05-01','n',(4,3),(6,2),(5,1))
def _(r_,k_):
    n_=2;return f'The circle $x^2+y^2={r_*r_}$ and the parabola $y=x^2-{r_}$ meet in how many points?','3',['1','2','4'],f'$x^2=y+{r_}$ gives $y=-{r_}$ (one point) and $y={r_-1}$ (two points).'
@q('P05-01','n',(5,6),(7,10),(9,20),(11,24))
def _(s,p):
    r=sorted(solve(x*x-s*x+p));assert len(r)==2 and r[0].is_integer;return f'Two numbers have the sum {s} and the product {p}. What is the greater number?',r[1],[r[0],s,R(p,s),r[1]+1],f'$x({s}-x)={p}$'
# ch 4 graphs
@q('P01-03','',(1,),(2,),(3,),(4,))
def _(i):
    A=[('-(x-2)^2+3','-(x-2)^2+3',['-(x+2)^2+3','(x-2)^2+3','-(x-2)^2-3']),('abs(x+1)-2','|x+1|-2',['|x-1|-2','|x+1|+2','-|x+1|-2']),('(x+2)^2-3','(x+2)^2-3',['(x-2)^2-3','(x+2)^2+3','-(x+2)^2-3']),('-abs(x-1)+3','-|x-1|+3',['|x-1|+3','-|x+1|+3','-|x-1|-3'])][i-1]
    return 'Which rule fits the graph?'+G(P(A[0],'domain=-4.6:4.6,samples=139'),'xmin=-4.6,xmax=4.6,ymin=-3.6,ymax=3.8,xtick={-4,-2,2,4},ytick={-2,2},restrict y to domain=-7:7,height=4.8cm'),'y='+A[1],['y='+o for o in A[2]],'Find the corner or the vertex. Then see if it opens up or down.'
@q('2/02-016','',(1,),(2,),(3,))
def _(i):
    V=[[(-3,1),(-1,3),(2,-2),(4,0)],[(-4,-1),(-2,2),(1,2),(3,-3)],[(-2,-3),(0,1),(3,3),(4,2)]][i-1];X=[p[0] for p in V];Y=[p[1] for p in V];z=lambda a,b:rf'{a}\le y\le {b}'
    return 'The graph shows all of $f$. What is its range?'+G(rf'\addplot[navy,thick] coordinates {{{"".join(f"({a},{b})" for a,b in V)}}};\pdot{{({V[0][0]},{V[0][1]})({V[-1][0]},{V[-1][1]})}}','xmin=-4.6,xmax=4.8,ymin=-3.6,ymax=3.8,xtick={-4,...,4},ytick={-3,...,3},height=4.8cm'),z(min(Y),max(Y)),[z(min(X),max(X)),z(min(V[0][1],V[-1][1]),max(V[0][1],V[-1][1])),z(0,max(Y)),z(min(Y),max(X)) ],'The range is read on the $y$-axis: lowest to highest.'
@q('2/02-021','',(1,),(2,),(3,))
def _(i):
    A=[('y=x^2','!No. A horizontal line meets the graph twice.',1),('y=x^3','!Yes. Each output comes from one input.',0),('y=|x|','!No. A horizontal line meets the graph twice.',1)][i-1];al=['!Yes. Each output comes from one input.','!No. A horizontal line meets the graph twice.','!Yes. Every function has an inverse function.','!No. A vertical line meets the graph twice.'];return f'Has ${A[0]}$ (all real $x$) an inverse function?',A[1],[o for o in al if o!=A[1]],'The horizontal line test.'
# ch 5
@q('3/01-002','',(2,-12,7),(-1,6,-4),(3,6,-1),(-2,8,3))
def _(a,b,c):
    h_=R(-b,2*a);k_=ev([a,b,c],h_);return f'What is the vertex of $f(x)={pl([a,b,c])}$?',f'({h_},{k_})',[f'({-h_},{ev([a,b,c],-h_)})',f'({h_},{c})',f'({2*h_},{c})',f'({k_},{h_})'],f'$x=-\\frac{{b}}{{2a}}={h_}$'
@q('3/01-002','',(64,16),(96,16),(48,16),(80,16),ty=1)
def _(v,g):
    r=R(v*v,4*g);return f'A ball is thrown up. Its height in feet is $h=-{g}t^2+{v}t$. What is its greatest height?',r,[R(v,2*g),2*r,v,R(v,g),4*r],f'The top is at $t={m(R(v,2*g))}$.'
@q('3/01-002','n',(1,-3,2),(-2,1,5),(3,4,-1))
def _(a,h_,k_):
    y0=a*h_*h_+k_;return f'A parabola has the vertex $({h_},{k_})$ and the $y$-intercept ${y0}$. Its rule is',f'y={pl([a],"")}({sh(h_)})^2{sg(k_)}'.replace('=1(','=('),[f'y={pl([a],"")}({sh(-h_)})^2{sg(k_)}'.replace('=1(','=('),f'y={pl([-a],"")}({sh(h_)})^2{sg(k_)}'.replace('=-1(','=-('),f'y={pl([a],"")}({sh(h_)})^2{sg(y0)}'.replace('=1(','=(')],f'Put in $x=0$: $a\\cdot{h_*h_}{sg(k_)}={y0}$.'
@q('3/01-008','n',(3,2),(5,1),(1,4))
def _(a,b):
    return rf'What is the inverse of $f(x)=\sqrt{{x-{a}}}+{b}$?',rf'!$f^{{-1}}(x)=(x-{b})^2+{a}$, $x\ge {b}$',[rf'!$f^{{-1}}(x)=(x-{b})^2+{a}$, $x\ge {a}$',rf'!$f^{{-1}}(x)=(x+{b})^2-{a}$, $x\ge 0$',rf'!$f^{{-1}}(x)=x^2+{a}-{b}$, $x\ge {b}$'],f'The outputs of $f$ are $y\\ge {b}$. They are the inputs of the inverse.'
@q('3/01-008','n',(2,5),(1,-4),(4,3))
def _(a,b):
    return f'Find the inverse of $f(x)={pl([a,0,0,b])}$.',rf'\sqrt[3]{{{fr(sh(b),a) if a>1 else sh(b)}}}',[rf'\sqrt[3]{{{fr(sh(-b),a) if a>1 else sh(-b)}}}',rf'\sqrt[3]{{x}}{sg(-b)}',rf'\sqrt{{{fr(sh(b),a) if a>1 else sh(b)}}}'],'Swap. Undo the last step first.'
# ch 7
@q('3/06-031','c',(40,65,12),(35,80,20),(52,71,9),(28,110,15))
def _(A,B,a):
    s=lambda d:math.sin(math.radians(d));z=lambda v:f'{v:.2f}';v=a*s(B)/s(A);return f'In triangle $ABC$, $A={A}\\degree$, $B={B}\\degree$ and $a={a}$. Find $b$.',z(v),[z(a*s(A)/s(B)),z(a*s(180-A-B)/s(A)),z(a*B/A),z(v+1)],r'Law of Sines: $\frac{a}{\sin A}=\frac{b}{\sin B}$'
@q('3/06-031','n',(8,10,30),(6,12,150),(9,4,30),(14,10,150))
def _(a,b,C):
    r=R(a*b,4);return f'Two sides of a triangle are {a} and {b}. The angle between them is ${C}\\degree$. What is the area?',r,[2*r,4*r,r+a,R(a*b,4)*sqrt(3)],r'$\frac12ab\sin C$, and the sine is $\frac12$.'
@q('3/06-032','n',(5,8,60),(3,5,120),(7,8,120),(7,15,60))
def _(a,b,C):
    c2=a*a+b*b-(a*b if C==60 else -a*b);r=sqrt(R(c2));assert r.is_integer;return f'Two sides of a triangle are {a} and {b}. The angle between them is ${C}\\degree$. How long is the third side?',r,[sqrt(R(a*a+b*b)),sqrt(R(a*a+b*b+(a*b if C==60 else -a*b))),a+b,r+1],rf'${a*a}+{b*b}-2({a})({b})\cos {C}\degree={c2}$'
@q('3/06-032','n',(5,6,7),(4,5,6),(7,8,9),(3,5,7))
def _(a,b,c):
    v=R(a*a+b*b-c*c,2*a*b);return f'A triangle has sides {a}, {b} and {c}. What is the cosine of its largest angle?',v,[-v,R(b*b+c*c-a*a,2*b*c),R(a*a+c*c-b*b,2*a*c),R(a*a+b*b,c*c)],f'The largest angle is across from {c}.'
@q('P04-06','c',(120,9,'elevation'),(300,14,'depression'),(85,32,'elevation'))
def _(h_,a,w):
    t_=math.radians(a);z=lambda v:f'!{v:.0f} m';s={'elevation':f'The top of a tower {h_} m high has an angle of elevation of ${a}\\degree$ from a boat.','depression':f'From the top of a cliff {h_} m high, the angle of depression of a boat is ${a}\\degree$.'}[w];return s+' How far is the boat from the foot?',z(h_/math.tan(t_)),[z(h_*math.tan(t_)),z(h_/math.sin(t_)) if abs(h_/math.sin(t_)-h_/math.tan(t_))>9 else z(h_/math.cos(t_)),z(h_*math.cos(t_)),z(h_*2)],f'${h_}\\div\\tan {a}\\degree$'
@q('P04-06','c',(30,40,'E'),(24,10,'E'),(50,20,'W'))
def _(e,n_,w):
    a=math.degrees(math.atan2(e,n_));W=w;z=lambda v:f'!N ${v:.1f}\\degree$ {W}';return f'A ship sails {n_} km north and then {e} km {"east" if w=="E" else "west"}. What is the bearing from the start to the ship?',z(a),[z(90-a),z(a/2),z(a+12)],f'$\\arctan\\frac{{{e}}}{{{n_}}}$, measured from north'
@q('P04-06','',(30,5),(45,4),(20,9))
def _(r_,n_):
    v=2*r_*n_*pi;return f'A wheel of radius {r_} cm turns {n_} times each second. How fast does a point on the rim move, in cm per second?',v,[r_*n_,r_*n_*pi,r_*r_*n_*pi,2*n_*pi],f'One turn is $2\\pi\\cdot{r_}$ cm.'
# ch 10
@q('2/02-013','',(2,-3,4,1),(-3,2,6,-2),(4,1,-8,3),(-2,5,2,7))
def _(M,b,p,s):
    m2=R(-1,M);return f'Which line passes through $({p},{s})$ and is perpendicular to $y={pl([M,b])}$?','y='+pl([m2,s-m2*p]),['y='+pl([M,s-M*p]),'y='+pl([-m2,s+m2*p]),'y='+pl([m2,s]),'y='+pl([-M,s+M*p])],f'The slope is ${m(m2)}$.'
@q('2/02-013','',(3,4,7),(2,-5,1),(5,2,-3))
def _(a,b,c):
    M=R(-a,b);l=f'{a}x{sg(b)}y={c}';return f'What is the slope of every line parallel to ${l}$?',M,[-M,1/M,-1/M,a],f'Solve for $y$.'
@q('3/03-018','n',(-2,3,4,-5),(1,-1,7,7),(-3,-4,5,2),(2,6,-3,-6))
def _(a,b,c,d):
    r=sqrt(R((a-c)**2+(b-d)**2));return f'What is the distance between $({a},{b})$ and $({c},{d})$?',r,[abs(a-c)+abs(b-d),sqrt(R((a+c)**2+(b+d)**2)),sqrt(R(abs(a-c)+abs(b-d))),r*2],f'$\\sqrt{{{(a-c)**2}+{(b-d)**2}}}$'
@q('3/07-039','n',(3,-2,5),(-4,1,3),(2,6,4),(-1,-5,6))
def _(h_,k_,r_):
    f=(h_*h_+k_*k_-r_*r_);e=f'x^2+y^2{sg(-2*h_)}x{sg(-2*k_)}y{sg(f) if f else ""}=0';return f'What are the center and the radius of ${e}$?',f'!$({h_},{k_})$; {r_}',[f'!$({-h_},{-k_})$; {r_}',f'!$({h_},{k_})$; {r_*r_}',f'!$({-2*h_},{-2*k_})$; {r_}'],'Complete both squares.'
@q('3/07-039','n',(1,2,4,6),(-3,1,5,7),(0,-4,6,4))
def _(a,b,c,d):
    h_,k_=R(a+c,2),R(b+d,2);r2=(a-h_)**2+(b-k_)**2;z=lambda h_,k_,r:f'({sh(h_)})^2+({sh(k_)})^2={m(r)}'.replace('(x)','x').replace('(y)','y');z=lambda h_,k_,r:f'({sh(h_)})^2+({sh(k_,"y")})^2={m(r)}'.replace('(y)^2','y^2').replace('(x)^2','x^2');return f'A circle has the diameter from $({a},{b})$ to $({c},{d})$. Its equation is',z(h_,k_,r2),[z(h_,k_,4*r2),z(-h_,-k_,r2),z(a,b,4*r2)],f'The center is the midpoint. $r^2={m(r2)}$'
@q('3/07-040','n',(5,3),(5,4),(13,5),(10,6))
def _(a,b):
    c=sqrt(R(a*a-b*b));return rf'What are the foci of $\dfrac{{x^2}}{{{a*a}}}+\dfrac{{y^2}}{{{b*b}}}=1$?',rf'(\pm {c},0)',[rf'(0,\pm {c})',rf'(\pm {a},0)',rf'(\pm {m(sqrt(R(a*a+b*b)))},0)'],f'$c^2=a^2-b^2={a*a-b*b}$'
@q('3/07-040','n',(3,7),(2,6),(4,9))
def _(a,b):
    e=lambda p,s:rf'\frac{{x^2}}{{{p}}}+\frac{{y^2}}{{{s}}}=1';return rf'An ellipse has its center at the origin and passes through $(\pm {a},0)$ and $(0,\pm {b})$. Its equation is',e(a*a,b*b),[e(b*b,a*a),e(a,b),rf'\frac{{x^2}}{{{a*a}}}-\frac{{y^2}}{{{b*b}}}=1'],'The square of each half-axis goes under its letter.'
@q('3/07-041','n',(3,4),(2,5),(6,9),(5,12))
def _(a,b):
    r=R(b,a);z=lambda r:rf'y=\pm {m(r)}x';return rf'What are the asymptotes of $\dfrac{{x^2}}{{{a*a}}}-\dfrac{{y^2}}{{{b*b}}}=1$?',z(r),[z(1/r),z(R(b*b,a*a)),rf'x=\pm {a}'],r'$y=\pm\frac{b}{a}x$'
@q('3/07-041','n',(4,3),(12,5),(8,6),(8,15))
def _(a,b):
    c=sqrt(R(a*a+b*b));return rf'What are the foci of $\dfrac{{y^2}}{{{a*a}}}-\dfrac{{x^2}}{{{b*b}}}=1$?',rf'(0,\pm {c})',[rf'(\pm {c},0)',rf'(0,\pm {a})',rf'(0,\pm {m(sqrt(R(abs(a*a-b*b))))})'],f'$c^2=a^2+b^2$. The $y^2$ term is first, so the foci are on the $y$-axis.'
@q('3/07-042','n',(2,),(3,),(5,),(1,))
def _(p):
    return f'What are the focus and the directrix of $x^2={4*p}y$?',f'!$(0,{p})$; $y=-{p}$',[f'!$({p},0)$; $x=-{p}$',f'!$(0,{4*p})$; $y=-{4*p}$',f'!$(0,-{p})$; $y={p}$'],f'$4p={4*p}$'
@q('3/07-042','n',(1,3,2),(-2,1,3),(4,-1,1))
def _(h_,k_,p):
    # vertex (h,k), focus (h+p,k)
    e=lambda h_,k_,p:f'({sh(k_,"y")})^2={4*p}({sh(h_)})';return f'A parabola has the vertex $({h_},{k_})$ and the focus $({h_+p},{k_})$. Its equation is',e(h_,k_,p),[f'({sh(h_)})^2={4*p}({sh(k_,"y")})',f'({sh(k_,"y")})^2=-{4*p}({sh(h_)})',f'({sh(-k_,"y")})^2={4*p}({sh(-h_)})'],f'$p={p}$. It opens to the right.'
@q('3/07-043','n',('4x^2+9y^2-8x=5','ellipse'),('x^2-4y^2+6y=9','hyperbola'),('3x^2+3y^2-12x=1','circle'),('2x^2-8x+y=7','parabola'),('5y^2-2x^2+3x=11','hyperbola'))
def _(e,r):
    W=['circle','ellipse','hyperbola','parabola'];return f'What is the graph of ${e}$?','!'+r,['!'+w for w in W if w!=r],{'ellipse':'Same signs, different numbers with the squares.','hyperbola':'The squares have different signs.','circle':'The squares have the same number.','parabola':'Only one square.'}[r]
# ch 11
@q('2/02-023','',(250,18,520),(400,35,1450),(90,12,330),(120,15,570),ty=1)
def _(b,r_,T):
    v=R(T-b,r_);assert v.is_integer;return rf'A club has \${b} and saves \${r_} each week. After how many weeks has it \${T}?',v,[R(T+b,r_) if R(T+b,r_).is_integer else v+4,v+1,v-2,v*2],f'${b}+{r_}w={T}$'
@q('2/02-023','',(3,41,8,66),(2,130,6,90),(4,75,10,45))
def _(a,b,c,d):
    M=R(d-b,c-a);z=lambda M,k_:'y='+pl([M,k_],'t');return f'A quantity is linear in time $t$. It is {b} at $t={a}$ and {d} at $t={c}$. The model is',z(M,b-M*a),[z(M,b),z(-M,b+M*a),z(M,b+M*a),z(R(1)/M,b)],f'Rate ${m(M)}$. At $t=0$ it is ${m(b-M*a)}$.'
@q('2/02-023','',(40,8,65,3),(25,12,60,7),(30,9,90,4))
def _(a,r1,b,r2):
    v=R(b-a,r1-r2);assert v.is_integer;return rf'Shop A charges \${a} plus \${r1} an hour. Shop B charges \${b} plus \${r2} an hour. For how many hours is the cost the same?',v,[v+2,R(a+b,r1+r2) if R(a+b,r1+r2).is_integer else v+3,v-1,b-a],f'${a}+{r1}h={b}+{r2}h$'
@q('2/02-023','',(4,30),(3,20),(6,45))
def _(M,b):
    return f'The model $C={M}n+{b}$ gives the cost in dollars of a party for $n$ guests. What does the {M} mean?',f'!Each more guest adds \\${M}.',[f'!A party with no guests costs \\${M}.',f'!Each \\${M} allows {b} guests.',f'!The party has at least {M} guests.'],'The slope is a rate: dollars for each guest.'
