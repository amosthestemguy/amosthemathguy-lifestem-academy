# Statistics functions and picture makers for the AP Statistics book. scipy is not installed: normal, t and chi-square come from mpmath.
import mpmath as mp, math, os, sys
from math import sqrt, comb, exp, pi
from decimal import Decimal, ROUND_HALF_UP
INF=1e99
def _c(x):return mp.inf if x>=1e90 else -mp.inf if x<=-1e90 else mp.mpf(x)
def Phi(z):return float(mp.ncdf(z)) if abs(z)<1e90 else (1. if z>0 else 0.)
def normalcdf(a,b,m=0,s=1):return Phi((b-m)/s if abs(b)<1e90 else b)-Phi((a-m)/s if abs(a)<1e90 else a)
def _inv(F,p,lo,hi):
    for _ in range(200):
        c=(lo+hi)/2
        if F(c)<p:lo=c
        else:hi=c
    return (lo+hi)/2
def invnorm(p,m=0,s=1):return m+s*float(mp.sqrt(2)*mp.erfinv(2*mp.mpf(p)-1))
def _T(t,v):
    if abs(t)>1e90:return 1. if t>0 else 0.
    x=float(mp.betainc(mp.mpf(v)/2,.5,0,mp.mpf(v)/(v+mp.mpf(t)**2),regularized=True))/2
    return 1-x if t>0 else x
def tcdf(a,b,v):return _T(b,v)-_T(a,v)
def _it(p,v):
    lo,hi=-700.,700.
    for _ in range(70):
        c=(lo+hi)/2
        if _T(c,v)<p:lo=c
        else:hi=c
    return (lo+hi)/2
def invt(p,v):return _it(p,v)
def _X(x,v):return 1. if x>1e90 else float(mp.gammainc(mp.mpf(v)/2,0,mp.mpf(x)/2,regularized=True))
def chicdf(a,b,v):return _X(b,v)-_X(a,v)
def invchi(p,v):
    lo,hi=0.,900.
    for _ in range(70):
        c=(lo+hi)/2
        if _X(c,v)<p:lo=c
        else:hi=c
    return (lo+hi)/2
def binompdf(n,p,x):return comb(n,x)*p**x*(1-p)**(n-x)
def binomcdf(n,p,x):return sum(binompdf(n,p,k) for k in range(0,x+1))
def zs(C):return invnorm((1+C)/2)
def ts(C,v):return invt((1+C)/2,v)
# ---- data ----
def mean(d):return sum(d)/len(d)
def sd(d):m=mean(d);return sqrt(sum((x-m)**2 for x in d)/(len(d)-1))
def lst(d):return ', '.join(show(x,'4z') for x in d)
def med(d):d=sorted(d);n=len(d);return d[n//2] if n%2 else (d[n//2-1]+d[n//2])/2
def five(d):
    d=sorted(d);n=len(d);return (d[0],med(d[:n//2]),med(d),med(d[(n+1)//2:]),d[-1])
def fences(d):_,a,_,b,_=five(d);return a-1.5*(b-a),b+1.5*(b-a)
def outl(d):a,b=fences(d);return [x for x in sorted(d) if x<a or x>b]
def rv(x,p):
    assert abs(sum(p)-1)<1e-9;m=sum(a*b for a,b in zip(x,p));return m,sqrt(sum((a-m)**2*b for a,b in zip(x,p)))
def linreg(x,y):
    mx,my=mean(x),mean(y);sxy=sum((a-mx)*(b-my) for a,b in zip(x,y));sxx=sum((a-mx)**2 for a in x);syy=sum((b-my)**2 for b in y)
    b=sxy/sxx;return my-b*mx,b,sxy/sqrt(sxx*syy)
# ---- inference ----
def _tail(F,s,alt):return F(s,INF) if alt=='>' else F(-INF,s) if alt=='<' else 2*F(abs(s),INF)
def zint1(x,n,C):p=x/n;m=zs(C)*sqrt(p*(1-p)/n);return p-m,p+m
def ztest1(x,n,p0,alt):z=(x/n-p0)/sqrt(p0*(1-p0)/n);return z,_tail(normalcdf,z,alt)
def se2(x,n,y,m):p,q=x/n,y/m;return sqrt(p*(1-p)/n+q*(1-q)/m)
def zint2(x,n,y,m,C):d=x/n-y/m;e=zs(C)*se2(x,n,y,m);return d-e,d+e
def ztest2(x,n,y,m,alt):
    c=(x+y)/(n+m);z=(x/n-y/m)/sqrt(c*(1-c)*(1/n+1/m));return z,_tail(normalcdf,z,alt)
def tint(xb,s,n,C):e=ts(C,n-1)*s/sqrt(n);return xb-e,xb+e
def ttest(xb,s,n,m0,alt):t=(xb-m0)/(s/sqrt(n));return t,_tail(lambda a,b:tcdf(a,b,n-1),t,alt)
def wdf(s,n,r,m):a,b=s*s/n,r*r/m;return (a+b)**2/(a*a/(n-1)+b*b/(m-1))
def tint2(x,s,n,y,r,m,C):v=wdf(s,n,r,m);e=ts(C,v)*sqrt(s*s/n+r*r/m);return x-y-e,x-y+e
def ttest2(x,s,n,y,r,m,alt):v=wdf(s,n,r,m);t=(x-y)/sqrt(s*s/n+r*r/m);return t,_tail(lambda a,b:tcdf(a,b,v),t,alt)
def expected(T):
    R=[sum(r) for r in T];C=[sum(c) for c in zip(*T)];N=sum(R);return [[a*b/N for b in C] for a in R]
def chi2(T):
    E=expected(T);x=sum((o-e)**2/e for r,q in zip(T,E) for o,e in zip(r,q));v=(len(T)-1)*(len(T[0])-1);return x,v,chicdf(x,INF,v)
# ---- printing ----
def show(v,f=''):
    if f=='raw':return v
    if f=='' :
        if isinstance(v,str):return v
        if isinstance(v,float):assert abs(v-round(v))<1e-9,('needs a format',v);v=round(v)
        return str(v)
    if f==',':return f'{round(v):,}'
    if f=='%':f='0%'
    pc=f.endswith('%')
    if pc:v*=100;f=f[:-1]
    z=f.endswith('z');n=int(f.rstrip('z'))
    s=str(Decimal(repr(round(float(v),10))).quantize(Decimal(1).scaleb(-n),ROUND_HALF_UP))
    if z and '.' in s:s=s.rstrip('0').rstrip('.')
    if float(s)==0:s=s.lstrip('-')
    return s+('\\%' if pc else '')
_S=''
def topic(p):
    global _S;os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../..');_S=open(p).read()
def chk(v,f,printed):
    s=show(v,f);assert s==printed,(s,printed);assert printed in _S,printed
# ---- pictures (TikZ, drawn from the same numbers) ----
def _n(x):return f'{x:.4f}'.rstrip('0').rstrip('.')
def _axis(lo,hi,step,w,lab,y=0,fmt=None):
    k=w/(hi-lo);o=[f'\\draw[side](-.1,{y})--({w+.1:.2f},{y});'];t=lo
    while t<=hi+1e-9:o.append(f'\\draw[side]({(t-lo)*k:.3f},{y+.05})--({(t-lo)*k:.3f},{y-.05}) node[below=1pt,font=\\scriptsize,black]{{${show(t,"4z")}$}};');t+=step
    if lab:o.append(f'\\node[font=\\scriptsize,below] at ({w/2},{y-.42}) {{{lab}}};')
    return ''.join(o)
def dot(d,lo,hi,step,lab='',w=5.4,r=None,name=''):
    k=w/(hi-lo);c={};o=[];u=sorted(set(d));gap=min([b-a for a,b in zip(u,u[1:])] or [1])*k;r=r or min(.085,gap*.46)
    for x in sorted(d):c[x]=c.get(x,0)+1;o.append(f'\\fill[navy]({(x-lo)*k:.3f},{.03+r+(c[x]-1)*2.15*r:.3f}) circle({r:.3f});')
    if name:o.append(f'\\node[font=\\scriptsize,anchor=east] at (-.15,.2) {{{name}}};')
    return '\\begin{tikzpicture}'+_axis(lo,hi,step,w,lab)+''.join(o)+'\\end{tikzpicture}'
def _yax(top,ystep,h,lab,w=0,dec='4z'):
    o=[f'\\draw[side](0,0)--(0,{h+.1:.2f});'];t=0
    while t<=top+1e-9:
        y=t*h/top;o.append((f'\\draw[rulec](0,{y:.3f})--({w},{y:.3f});' if t else '')+f'\\node[left=1pt,font=\\scriptsize] at (0,{y:.3f}) {{{show(t,dec)}}};');t+=ystep
    L=max(len(show(i*ystep,dec).replace('{,}',',')) for i in range(int(top/ystep+1.001)))
    if lab:o.append(f'\\node[font=\\scriptsize,rotate=90] at ({-.4-.15*L:.2f},{h/2}) {{{lab}}};')
    return ''.join(o)
def hist(lo,width,counts,top,ystep,lab='',ylab='Frequency',w=5,h=2.5,every=1):
    n=len(counts);k=w/n;o=[_yax(top,ystep,h,ylab,w)]
    for i,c in enumerate(counts):
        if c:o.append(f'\\filldraw[fill=navy!35,draw=navy]({i*k:.3f},0) rectangle ({(i+1)*k:.3f},{c*h/top:.3f});')
    return '\\begin{tikzpicture}'+''.join(o)+_axis(lo,lo+n*width,width*every,w,lab)+'\\end{tikzpicture}'
def bins(d,lo,width,n):return [sum(1 for x in d if lo+i*width<=x<lo+(i+1)*width) for i in range(n)]
def bars(cats,vals,top,ystep,lab='',ylab='',w=5,h=2.5,dec='4z',vals2=None,key=None):
    n=len(cats);k=w/n;o=[_yax(top,ystep,h,ylab,w,dec)]
    for i,(c,v) in enumerate(zip(cats,vals)):
        if vals2 is None:o.append(f'\\filldraw[fill=navy!45,draw=navy]({(i+.2)*k:.3f},0) rectangle ({(i+.8)*k:.3f},{v*h/top:.3f});')
        else:
            u=vals2[i];o.append(f'\\filldraw[fill=navy!55,draw=navy]({(i+.14)*k:.3f},0) rectangle ({(i+.5)*k:.3f},{v*h/top:.3f});\\filldraw[fill=orange!45,draw=orange]({(i+.5)*k:.3f},0) rectangle ({(i+.86)*k:.3f},{u*h/top:.3f});')
        o.append(f'\\node[font=\\scriptsize,anchor=north] at ({(i+.5)*k:.3f},-.04) {{\\strut {c}}};')
    if key:o.append(_key(key,w,h))
    o.append(f'\\draw[side](0,0)--({w},0);'+(f'\\node[font=\\scriptsize] at ({w/2},-.62) {{{lab}}};' if lab else ''))
    return '\\begin{tikzpicture}'+''.join(o)+'\\end{tikzpicture}'
_F=['navy!60','orange!50','navy!18','orange!18','side!45']
def _key(key,w,h):
    o='';x=0
    for i,t in enumerate(key):o+=f'\\filldraw[fill={_F[i]},draw=navy]({x:.2f},{h+.28:.2f}) rectangle +(.22,.18);\\node[font=\\scriptsize,anchor=west] at ({x+.22:.2f},{h+.37:.2f}) {{{t}}};';x+=.62+.155*len(t)
    return o
def seg(cats,T,key,w=5,h=2.6,widths=None):
    """Segmented bars. T: a row of counts for each bar. widths=True makes a mosaic plot."""
    N=sum(map(sum,T));o=[_yax(1,.25,h,'Relative frequency',0)];n=len(cats);x=0
    for i,r in enumerate(T):
        s=sum(r);ww=w*s/N if widths else w/n*.6;x0=x if widths else (i+.2)*w/n;y=0;x+=ww
        for j,c in enumerate(r):o.append(f'\\filldraw[fill={_F[j]},draw=navy]({x0:.3f},{y:.3f}) rectangle ({x0+ww:.3f},{y+c/s*h:.3f});');y+=c/s*h
        o.append(f'\\node[font=\\scriptsize,anchor=north] at ({x0+ww/2:.3f},-.04) {{\\strut {cats[i]}}};')
    return '\\begin{tikzpicture}'+''.join(o)+f'\\draw[side](0,0)--({w},0);'+_key(key,w,h)+'\\end{tikzpicture}'
def pie(cats,vals,r=1.15):
    N=sum(vals);a=90;o=''
    for i,(c,v) in enumerate(zip(cats,vals)):
        b=a-360*v/N;m=(a+b)/2;o+=f'\\filldraw[fill={_F[i]},draw=navy](0,0)--({a:.2f}:{r}) arc({a:.2f}:{b:.2f}:{r})--cycle;\\node[font=\\scriptsize,align=center] at ({m:.2f}:{r*1.45:.2f}) {{{c}}};';a=b
    return '\\begin{tikzpicture}'+o+'\\end{tikzpicture}'
def box(items,lo,hi,step,lab='',w=5.4):
    """items: (name, data) or (name, (min,Q1,med,Q3,max), [outliers])"""
    k=w/(hi-lo);o='';y=.4+.62*(len(items)-1);X=lambda v:f'{(v-lo)*k:.3f}'
    for it in items:
        if len(it)==2:
            d=sorted(it[1]);f=five(d);u=outl(d);g=[x for x in d if x not in u];f=(g[0],f[1],f[2],f[3],g[-1])
        else:f,u=it[1],it[2]
        o+=f'\\draw[navy,thick]({X(f[0])},{y:.2f})--({X(f[1])},{y:.2f})({X(f[3])},{y:.2f})--({X(f[4])},{y:.2f})({X(f[0])},{y-.1:.2f})--({X(f[0])},{y+.1:.2f})({X(f[4])},{y-.1:.2f})--({X(f[4])},{y+.1:.2f});\\draw[navy,thick,fill=tint]({X(f[1])},{y-.19:.2f}) rectangle ({X(f[3])},{y+.19:.2f});\\draw[orange,very thick]({X(f[2])},{y-.19:.2f})--({X(f[2])},{y+.19:.2f});'
        o+=''.join(f'\\node[navy,font=\\small] at ({X(v)},{y-.05:.2f}) {{$*$}};' for v in u)
        if it[0]:o+=f'\\node[font=\\scriptsize,anchor=east] at (-.15,{y:.2f}) {{{it[0]}}};'
        y-=.62
    return '\\begin{tikzpicture}'+_axis(lo,hi,step,w,lab)+o+'\\end{tikzpicture}'
def norm(m=0,s=1,shade=(),lab='',ticks=None,w=5.4,h=1.9,text='',R=3.4,dec='4z',df=None):
    """Normal curve (or t curve with df) with shaded parts [(a,b),...] in the units of the variable."""
    k=w/(2*R);f=(lambda z:exp(-z*z/2)) if df is None else (lambda z:(1+z*z/df)**(-(df+1)/2));o=''
    P=lambda z:f'({(z+R)*k:.3f},{f(z)*h:.3f})'
    for a,b in shade:
        a=max(-R,(a-m)/s);b=min(R,(b-m)/s);n=24;o+=f'\\fill[orange!45]({(a+R)*k:.3f},0)--'+'--'.join(P(a+(b-a)*i/n) for i in range(n+1))+f'--({(b+R)*k:.3f},0)--cycle;'
    o+='\\draw[navy,thick] plot[smooth] coordinates{'+''.join(P(-R+2*R*i/60) for i in range(61))+'};'
    o+=f'\\draw[side](-.1,0)--({w+.1},0);'
    for t in (ticks if ticks is not None else [m+i*s for i in range(-3,4)]):
        z=(t-m)/s;o+=f'\\draw[side]({(z+R)*k:.3f},.05)--({(z+R)*k:.3f},-.05) node[below=1pt,font=\\scriptsize,black]{{${show(t,dec)}$}};'
    if text:o+=f'\\node[font=\\scriptsize,align=center] at {text};'
    if lab:o+=f'\\node[font=\\scriptsize] at ({w/2},-.55) {{{lab}}};'
    return '\\begin{tikzpicture}'+o+'\\end{tikzpicture}'
def curves(L,lo=-4,hi=4,w=5.4,h=2,lab='',step=1):
    """L: (kind, parameter, colour, name, where)"""
    k=w/(hi-lo);o='';F={'z':lambda x,p:exp(-x*x/2)/sqrt(2*pi),'t':lambda x,v:float(mp.gamma((v+1)/2)/mp.gamma(v/2))/sqrt(v*pi)*(1+x*x/v)**(-(v+1)/2),'x':lambda x,v:0 if x<=0 else float(mp.mpf(x)**(v/2-1)*mp.exp(-x/2)/2**(v/2)/mp.gamma(v/2)),'n':lambda x,p:exp(-((x-p[0])/p[1])**2/2)/p[1]/sqrt(2*pi)}
    V=[[(lo+(hi-lo)*i/80,F[q[0]](lo+(hi-lo)*i/80,q[1])) for i in range(81)] for q in L];M=max(y for v in V for _,y in v)
    for q,v in zip(L,V):o+=f'\\draw[{q[2]},thick] plot coordinates{{'+''.join(f'({(x-lo)*k:.3f},{y/M*h:.3f})' for x,y in v)+'};'+f'\\node[font=\\scriptsize,{q[2]}] at {q[4]} {{{q[3]}}};'
    return '\\begin{tikzpicture}'+_axis(lo,hi,step,w,lab)+o+'\\end{tikzpicture}'
def chicurve(v,x,hi,step,w=5.2,h=1.8,lab='$\\chi^2$'):
    k=w/hi;f=lambda t:0 if t<=0 else t**(v/2-1)*exp(-t/2);M=max(f(hi*i/400) for i in range(1,401)) if v>1 else f(hi/60);P=lambda t:f'({t*k:.3f},{min(1,f(t)/M)*h:.3f})'
    o=''
    if x is not None:o+=f'\\fill[orange!45]({x*k:.3f},0)--'+'--'.join(P(x+(hi-x)*i/30) for i in range(31))+f'--({w},0)--cycle;\\draw[orange,thick]({x*k:.3f},0)--({x*k:.3f},{.55*h:.2f}) node[above,font=\\scriptsize]{{{show(x,"2")}}};'
    a=hi/60 if v<=2 else 0
    o+='\\draw[navy,thick] plot coordinates{'+''.join(P(a+(hi-a)*i/90) for i in range(91))+'};'
    return '\\begin{tikzpicture}'+_axis(0,hi,step,w,lab)+o+'\\end{tikzpicture}'
def scat(x,y,xr,yr,xlab='',ylab='',line=None,w=5,h=3.1,mark=None,zero=False,seglist=(),size=.06):
    (x0,x1,xs),(y0,y1,ys)=xr,yr;a,b=w/(x1-x0),h/(y1-y0);P=lambda u,v:f'({(u-x0)*a:.3f},{(v-y0)*b:.3f})';o=''
    t=y0
    while t<=y1+1e-9:o+=f'\\draw[rulec]{P(x0,t)}--{P(x1,t)};\\node[left=1pt,font=\\scriptsize] at {P(x0,t)} {{${show(t,"4z")}$}};';t+=ys
    t=x0
    while t<=x1+1e-9:o+=f'\\draw[side]{P(t,y0)}--+(0,-.06) node[below,font=\\scriptsize,black]{{${show(t,"4z")}$}};';t+=xs
    o+=f'\\draw[side]{P(x0,y0)}--{P(x1,y0)} {P(x0,y0)}--{P(x0,y1)};'
    if zero:o+=f'\\draw[navy,dashed]{P(x0,0)}--{P(x1,0)};'
    if line:
        c,d=line;L=[]
        for u in (x0,x1):
            v=c+d*u
            if not y0<=v<=y1:v=min(max(v,y0),y1);u=(v-c)/d
            L.append((u,v))
        o+=f'\\draw[orange,thick]{P(*L[0])}--{P(*L[1])};'
    for u,v,v2 in seglist:o+=f'\\draw[side,dashed]{P(u,v)}--{P(u,v2)};'
    for u,v in zip(x,y):o+=f'\\fill[{"orange" if mark and (u,v) in mark else "navy"}]{P(u,v)} circle({size});'
    if xlab:o+=f'\\node[font=\\scriptsize] at ({w/2},-.62) {{{xlab}}};'
    if ylab:o+=f'\\node[font=\\scriptsize,rotate=90] at (-.85,{h/2}) {{{ylab}}};'
    return '\\begin{tikzpicture}'+o+'\\end{tikzpicture}'
def tree(A,B,p,q,r,fmt='4z',w=1.9,h=.95):
    """Tree: p=P(A1), q=P(B1|A1), r=P(B1|A2). A,B: pairs of names."""
    f=lambda v:v if isinstance(v,str) else show(v,fmt);c=lambda v:show(1-v,fmt);n='fill=white,inner sep=1pt,font=\\scriptsize'
    o=''
    for y,a,v in ((h,A[0],f(p)),(-h,A[1],c(p))):o+=f'\\draw[navy,thick](0,0)--node[{n}]{{{v}}}({w},{y});\\node[anchor=west,font=\\scriptsize](n) at ({w},{y}) {{{a}}};'
    L=max(len(A[0]),len(A[1]))*.13+.35
    for y,v in ((h,q),(-h,r)):
        for s,b,t in ((.45*h,B[0],f(v)),(-.45*h,B[1],c(v))):o+=f'\\draw[orange,thick]({w+L:.2f},{y})--node[{n}]{{{t}}}({2*w+L:.2f},{y+s:.3f});\\node[anchor=west,font=\\scriptsize] at ({2*w+L:.2f},{y+s:.3f}) {{{b}}};'
    return '\\begin{tikzpicture}'+o+'\\end{tikzpicture}'
def tab(rows,cols,T,total=True,corner='',fmt=''):
    s=lambda v:show(v,fmt) if fmt else (f'{v:,}' if isinstance(v,int) else str(v))
    body=[[r]+[s(v) for v in t]+([s(sum(t))] if total else []) for r,t in zip(rows,T)]
    if total:body.append(['Total']+[s(sum(c)) for c in zip(*T)]+[s(sum(map(sum,T)))])
    n=len(cols)+1+(1 if total else 0);H=[corner]+list(cols)+(['Total'] if total else [])
    return '{\\small\\renewcommand{\\arraystretch}{1.12}\\begin{tabular}{|l|'+'c|'*(n-1)+'}\\hline\\rowcolor{tint}'+'&'.join(H)+'\\\\\\hline '+'\\\\\\hline '.join('&'.join(r) for r in body)+'\\\\\\hline\\end{tabular}}'
def stem(d,div=10,key=True,left=None,unit=''):
    d=sorted(d);S=range(d[0]//div if not left else min(d[0],min(left))//div,(d[-1] if not left else max(d[-1],max(left)))//div+1);o='{\\small\\begin{tabular}{'+('r|' if left else '')+'r|l}'
    for s in S:o+=('\\ '.join(str(x%div) for x in sorted(left,reverse=True) if x//div==s)+'&' if left else '')+f'{s}&'+'\\ '.join(str(x%div) for x in d if x//div==s)+'\\\\'
    return o+'\\end{tabular}}'+(f'\\par{{\\footnotesize Key: {d[0]//div}\\,$|$\\,{d[0]%div} means {d[0]}{unit}}}' if key else '')
