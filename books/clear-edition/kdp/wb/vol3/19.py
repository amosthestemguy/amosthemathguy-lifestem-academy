from api import *
import re
# ---- figures: every picture is drawn to scale from its numbers ----
rad=math.radians; deg=math.degrees
def rn(v,s): return f'{float(v):.{len(s.split(".")[1]) if "." in s else 0}f}'==s   # v rounds to s
def _u(p,q): d=math.hypot(q[0]-p[0],q[1]-p[1]); return ((q[0]-p[0])/d,(q[1]-p[1])/d)
def _size(t):   # about how wide and high the words t are, in cm
    v=re.sub(r'\\[a-z]+|[\^$ {}]','',t); return .18*len(v)+.15*sum(v.count(c) for c in '+-=')+.08,.3
def _place(A,D,r,t):   # the nearest spot inside the angle where the words t fit
    W,H=_size(t); best=None
    for i in range(5,96,3):
        m=A+D*i/100; L=r
        while L<6:
            X,Y=L*math.cos(m),L*math.sin(m); L+=.03
            if math.hypot(max(abs(X)-W/2,0),max(abs(Y)-H/2,0))<r+.1: continue
            if all(0<=((math.atan2(Y+b*(H/2+.05),X+a*(W/2+.05))-A)*(1 if D>0 else -1))%(2*pi)<=abs(D) for a in(-1,1) for b in(-1,1)):
                k=L+.004*abs(i-50)
                if best is None or k<best[0]: best=(k,(X,Y))
                break
    return best[1]
def tp(b): return r'\begin{tikzpicture}[line join=round,font=\small,baseline=(current bounding box.north)]'+b+r'\end{tikzpicture}'
def fig(poly,pts,w=4.4,h=2.3,lab={},vert='',right=(),ang={},seg=(),dash=(),mid={},tick={},par={},vd={},r=.45,extra=lambda P:'',circ=None,arc={},dots=''):
    """poly: corners in order; pts: {name:(x,y)}; lab: side labels outside; mid: {'AB':(text,+1 left/-1 right,fraction)}; ang: {'BAC':text}
    circ: (x,y,radius) of a circle; arc: {direction in degrees: text} outside it (inside if the text starts with -); dots: points to mark"""
    E=list(pts.values())+([(circ[0]+i*circ[2],circ[1]+j*circ[2]) for i in(-1,1) for j in(-1,1)] if circ else [])
    X0=min(p[0] for p in E); Y0=min(p[1] for p in E); dx=max(p[0] for p in E)-X0; dy=max(p[1] for p in E)-Y0
    s=min(w/dx,h/dy); Z={k:((p[0]-X0)*s,(p[1]-Y0)*s) for k,p in pts.items()}; g=lambda p:f'({p[0]:.3f},{p[1]:.3f})'; o=[]
    if circ: cx,cy=(circ[0]-X0)*s,(circ[1]-Y0)*s; o.append(r'\draw[semithick] %s circle[radius=%.3f];'%(g((cx,cy)),circ[2]*s))
    if poly:
        o.append(r'\draw[semithick,fill=black!5] '+'--'.join(g(Z[c]) for c in poly)+'--cycle;'); cx=sum(Z[c][0] for c in poly)/len(poly); cy=sum(Z[c][1] for c in poly)/len(poly)
    if circ and poly: cx,cy=(circ[0]-X0)*s,(circ[1]-Y0)*s
    for a in seg: o.append(r'\draw[semithick] '+g(Z[a[0]])+'--'+g(Z[a[1]])+';')
    for a in dash: o.append(r'\draw[dashed] '+g(Z[a[0]])+'--'+g(Z[a[1]])+';')
    def put(p,d,t): o.append(r'\node[inner sep=2.5pt,anchor=%.1f] at %s {%s};'%((math.degrees(d)+180)%360,g(p),t))
    def side(p,d,t):
        W,H=_size(t); c,e=math.cos(d),math.sin(d); L=W/2*abs(c)+H/2*abs(e)+.07; o.append(r'\node[inner sep=0pt] at %s {%s};'%(g((p[0]+L*c,p[1]+L*e)),t))
    for t,w_ in arc.items(): side((cx+circ[2]*s*math.cos(rad(t)),cy+circ[2]*s*math.sin(rad(t))),rad(t)+(pi if w_[0]=='-' else 0),w_.lstrip('-'))
    for c in dots: o.append(r'\fill %s circle[radius=1.4pt];'%g(Z[c]))
    for a in right:
        V=Z[a[1]]; u=_u(V,Z[a[0]]); v=_u(V,Z[a[2]]); q=.2
        o.append(r'\draw[thin] '+g((V[0]+q*u[0],V[1]+q*u[1]))+'--'+g((V[0]+q*(u[0]+v[0]),V[1]+q*(u[1]+v[1])))+'--'+g((V[0]+q*v[0],V[1]+q*v[1]))+';')
    for a,t in ang.items():
        V=Z[a[1]]; u=_u(V,Z[a[0]]); v=_u(V,Z[a[2]]); A=math.degrees(math.atan2(u[1],u[0])); B=math.degrees(math.atan2(v[1],v[0])); D=(B-A+180)%360-180
        o.append(r'\draw[thin] '+g((V[0]+r*u[0],V[1]+r*u[1]))+f' arc[start angle={A:.2f},end angle={A+D:.2f},radius={r}];')
        c=_place(math.radians(A),math.radians(D),r,t); o.append(r'\node[inner sep=0pt] at %s {%s};'%(g((V[0]+c[0],V[1]+c[1])),t))
    for a,t in lab.items():
        p,q=Z[a[0]],Z[a[1]]; m=((p[0]+q[0])/2,(p[1]+q[1])/2); u=_u(p,q); n=(-u[1],u[0])
        if n[0]*(m[0]-cx)+n[1]*(m[1]-cy)<0: n=(-n[0],-n[1])
        side(m,math.atan2(n[1],n[0]),t)
    for a,(t,sd,f) in mid.items():
        p,q=Z[a[0]],Z[a[1]]; m=(p[0]+f*(q[0]-p[0]),p[1]+f*(q[1]-p[1])); u=_u(p,q); side(m,math.atan2(sd*u[0],-sd*u[1]),t)
    for a,k in tick.items():
        p,q=Z[a[0]],Z[a[1]]; u=_u(p,q)
        for i in range(k):
            f=(i-(k-1)/2)*.08; m=((p[0]+q[0])/2+f*u[0],(p[1]+q[1])/2+f*u[1]); o.append(r'\draw[semithick] '+g((m[0]-.09*u[1],m[1]+.09*u[0]))+'--'+g((m[0]+.09*u[1],m[1]-.09*u[0]))+';')
    for a,k in par.items():
        p,q=Z[a[0]],Z[a[1]]; u=_u(p,q)
        for i in range(k):
            f=(i-(k-1)/2)*.14+.05; m=((p[0]+q[0])/2+f*u[0],(p[1]+q[1])/2+f*u[1]); w1=(m[0]-.13*u[0]-.09*u[1],m[1]-.13*u[1]+.09*u[0]); w2=(m[0]-.13*u[0]+.09*u[1],m[1]-.13*u[1]-.09*u[0]); o.append(r'\draw[semithick] '+g(w1)+'--'+g(m)+'--'+g(w2)+';')
    for c in vert:
        put(Z[c],math.radians(vd[c]) if c in vd else math.atan2(Z[c][1]-cy,Z[c][0]-cx),f'${c}$')
    return tp(''.join(o)+extra(Z))
def cgrid(x0,x1,y0,y1,u=.42,poly='',pts={},vd={},seg=(),dots=True,step=2,poly2=(),extra=''):
    """a labeled grid, with a polygon on it if wanted"""
    o=[f'\\begin{{scope}}[x={u}cm,y={u}cm]\\draw[black!30,thin,step=1] ({x0},{y0}) grid ({x1},{y1});\\draw[semithick,->,>=Stealth] ({x0},0)--({x1}+.7,0) node[right,inner sep=1pt]{{\\scriptsize$x$}};\\draw[semithick,->,>=Stealth] (0,{y0})--(0,{y1}+.7) node[above,inner sep=1pt]{{\\scriptsize$y$}};']
    for i in range(x0,x1+1):
        if i and i%step==0: o.append(f'\\node[below,font=\\tiny,inner sep=1.5pt] at ({i},0){{${i}$}};')
    for i in range(y0,y1+1):
        if i and i%step==0: o.append(f'\\node[left,font=\\tiny,inner sep=1.5pt] at (0,{i}){{${i}$}};')
    if poly:
        cx=sum(pts[c][0] for c in poly)/len(poly); cy=sum(pts[c][1] for c in poly)/len(poly); o.append(r'\draw[thick,fill=black,fill opacity=.08] '+'--'.join(f'({pts[c][0]},{pts[c][1]})' for c in poly)+'--cycle;')
    if poly2: o.append(r'\draw[thick,dashed] '+'--'.join(f'({pts[c][0]},{pts[c][1]})' for c in poly2)+'--cycle;')
    o.append(extra)
    for a in seg: o.append(f'\\draw[semithick,dashed] ({pts[a[0]][0]},{pts[a[0]][1]})--({pts[a[1]][0]},{pts[a[1]][1]});')
    for c,p in pts.items():
        if dots: o.append(f'\\fill ({p[0]},{p[1]}) circle[radius=1.6pt];')
        if poly2 and c in poly2: cx=sum(pts[k][0] for k in poly2)/len(poly2); cy=sum(pts[k][1] for k in poly2)/len(poly2)
        d=vd[c] if c in vd else (math.degrees(math.atan2(p[1]-cy,p[0]-cx)) if poly else 45); o.append(f'\\node[inner sep=3pt,font=\\footnotesize,anchor={(d+180)%360:.1f}] at ({p[0]},{p[1]}){{${c}$}};')
    return tp(''.join(o)+r'\end{scope}')
def Fg(t,f): return t+r'\par\smallskip\hspace*{1.9em}'+f      # words, then the picture
def Fr(t,f,a=.52): return r'\begin{minipage}[t]{%.2f\linewidth}\raggedright %s\end{minipage}\hfill\begin{minipage}[t]{%.2f\linewidth}\vspace{0pt}\centering %s\end{minipage}'%(a,t,.9-a,f)   # picture at the right

def _size(t):   # units have a wide m and a small space
    v=re.sub(r'\\[a-z]+|[\^${}]','',t); return .18*len(v.replace(' ',''))+.1*v.count(' ')+.12*v.count('m')+.15*sum(v.count(c) for c in '+-=')+.06,.3
def ok2(v,u): return near(float(v),float(u))
KX,KZ=.42,.3
def dim(x_,y0,y1,t): return r'\draw[thin,|<->|,>=Stealth] (%.3f,%.3f)--(%.3f,%.3f) node[midway,left,inner sep=3pt] {%s};'%(x_,y0,x_,y1,t)     # a height, shown beside the figure
def flat(p): return (p[0]+KX*p[1],p[2]+KZ*p[1])
def solid(V,faces,w=4.2,h=2.5,seg=[],dash=[],**k):     # a convex solid seen from the front, a little right and above; hidden edges are dashed
    c=[sum(p[i] for p in V.values())/len(V) for i in range(3)]; vis={}
    for f in faces:
        a,b,d=(V[x_] for x_ in f[:3]); u=[b[i]-a[i] for i in range(3)]; v=[d[i]-a[i] for i in range(3)]
        n=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]]
        if sum(n[i]*(a[i]-c[i]) for i in range(3))<0: n=[-q for q in n]
        s=n[0]*KX-n[1]+n[2]*KZ>1e-9
        for p,q in zip(f,f[1:]+f[0]): e=''.join(sorted(p+q)); vis[e]=vis.get(e,False) or s
    P2={c_:flat(p) for c_,p in V.items()}
    return fig('',P2,w,h,seg=[e for e in vis if vis[e]]+seg,dash=[e for e in vis if not vis[e]]+dash,**k)
def FVE(faces): return (len(faces),len(set(''.join(faces))),len({''.join(sorted(p+q)) for f in faces for p,q in zip(f,f[1:]+f[0])}))
def box(a,b,c,la,lb,lc,w=4.2,h=2.5):
    V=dict(zip('ABCDEFGH',[(0,0,0),(a,0,0),(a,b,0),(0,b,0),(0,0,c),(a,0,c),(a,b,c),(0,b,c)]))
    return solid(V,['ABCD','EFGH','ABFE','BCGF','CDHG','DAEH'],w,h,mid={'AB':(la,-1,.5),'BC':(lb,-1,.5),'AE':(lc,1,.5)})
def ngon(n,r,z,st,c): return {k:(r*cos(rad(st+360*i/n)),r*sin(rad(st+360*i/n)),z) for i,k in enumerate(c)}
def prism(n,r,h,st,w=3.2,hh=2.5): a,b='ABCDEFGHIJ'[:n],'abcdefghij'[:n]; f=[a,b]+[a[i]+a[(i+1)%n]+b[(i+1)%n]+b[i] for i in range(n)]; return ngon(n,r,0,st,a)|ngon(n,r,h,st,b),f
def tprism(p,L,mid,w=4.4,h=2.4,right=(),**k):          # the triangle p in front, going back L
    V={c:(q[0],0,q[1]) for c,q in zip('ABC',p)}|{c:(q[0],L,q[1]) for c,q in zip('DEF',p)}
    return solid(V,['ABC','DEF','ABED','BCFE','CADF'],w,h,mid=mid,right=right,**k)
def pyr(a,b,h,la,lb='',lh='',ll='',w=4.2,hh=2.7):      # rectangle a by b, top point over the center
    V={'A':(0,0,0),'B':(a,0,0),'C':(a,b,0),'D':(0,b,0),'T':(a/2,b/2,h),'O':(a/2,b/2,0),'M':(a/2 if not ll or lh=='' else a,0 if lh=='' else b/2,0)}
    if not ll: V.pop('M')
    base={k:v for k,v in V.items() if k in 'ABCDT'}; m={'AB':(la,-1,.5)}|({'BC':(lb,-1,.5)} if lb else {})
    if ll: m|=({'TM':(ll,1,.5)} if lh else {})
    c={k:flat(v) for k,v in V.items()}; 
    full=[e for e in ('AB','BC','AT','BT','CT')]; hid=['CD','AD','DT']
    return fig('',c,w,hh,seg=full+(['TM'] if ll and lh=='' else []),dash=hid+(['TO'] if lh else [])+(['OM','TM'] if ll and lh else []),mid=m,right=(['TOM'] if ll and lh else [])+(['TMB'] if ll and lh=='' else []),extra=(lambda Z:dim(-.2,Z['O'][1],Z['T'][1],lh)+('' if ll else r'\draw[thin] (%.3f,%.3f)--++(.16,0)--++(0,-.16);'%(Z['O'][0],Z['O'][1]+.16))) if lh else (lambda Z:r'\draw[thin] (%.3f,%.3f)--(.1,%.3f) node[left,inner sep=2pt] {%s};'%((Z['T'][0]+Z['M'][0])/2,(Z['T'][1]+Z['M'][1])/2,(Z['T'][1]+Z['M'][1])/2+.25,ll)))
EL=.27
def cyl(r,h,rl='',hl='',w=3.4,hh=2.5,diam=False):
    s=min(w/(2*r),hh/(h+2*EL*r)); r,h=r*s,h*s; b=EL*r; W,_=_size(rl)
    o=r'\draw[semithick] (%.3f,%.3f)--(%.3f,0) arc[start angle=180,end angle=360,x radius=%.3f,y radius=%.3f]--(%.3f,%.3f);\draw[dashed] (%.3f,0) arc[start angle=0,end angle=180,x radius=%.3f,y radius=%.3f];\draw[semithick] (0,%.3f) ellipse[x radius=%.3f,y radius=%.3f];'%(-r,h,-r,r,b,r,h,r,r,b,h,r,b)
    if rl: o+=r'\draw[semithick] (%.3f,%.3f)--(%.3f,%.3f);\node[above,inner sep=2pt] at (%.3f,%.3f) {%s};'%(-r if diam else 0,h,r,h,0 if diam else r/2,h+b,rl)+('' if diam else r'\fill (0,%.3f) circle[radius=1.2pt];'%h)
    if hl: o+=r'\node[right,inner sep=3pt] at (%.3f,%.3f) {%s};'%(r,h/2,hl)
    return tp(o)
def cone(r,h,rl='',hl='',ll='',w=3.4,hh=2.6,diam=False):
    s=min(w/(2*r),hh/(h+EL*r)); r,h=r*s,h*s; b=EL*r; y=b*b/h; x0=r*sqrt(1-(b/h)**2); t=deg(asin(b/h)); u=_u((0,h),(x0,y)); a=math.atan2(u[0],-u[1]); W,H=_size(ll or 'x'); d=W/2*abs(cos(a))+H/2*abs(sin(a))+.07
    o=r'\draw[semithick] (0,%.3f)--(%.3f,%.3f) arc[start angle=%.2f,end angle=%.2f,x radius=%.3f,y radius=%.3f]--cycle;\draw[dashed] (%.3f,%.3f) arc[start angle=%.2f,end angle=%.2f,x radius=%.3f,y radius=%.3f];'%(h,-x0,y,180-t,360+t,r,b,x0,y,t,180-t,r,b)
    if hl: o+=r'\draw[dashed] (0,%.3f)--(0,0);\draw[thin] (0,.18)--(.18,.18)--(.18,0);'%h; W2,_=_size(hl); o+=dim(-r-.2,0,h,hl) if r*(1-(h*.36+.15)/h)<W2+.15 else r'\node[inner sep=0pt] at (%.3f,%.3f) {%s};'%(-W2/2-.06,h*.36,hl)
    if rl: o+=(r'\draw[semithick] (%.3f,0)--(%.3f,0);\node[below,inner sep=3pt] at (%.3f,%.3f) {%s};\fill (0,0) circle[radius=1.2pt];'%(-r if diam else 0,r,0 if diam else r/2,-b*(1 if diam else .87),rl))
    if ll: m=(x0*.5,h+(y-h)*.5); o+=r'\node[inner sep=0pt] at (%.3f,%.3f) {%s};'%(m[0]+d*cos(a),m[1]+d*sin(a),ll)
    return tp(o)
def sph(l,diam=False,R_=1.15,hemi=False):
    b=EL*R_
    o=(r'\draw[semithick] (%s,0) arc[start angle=0,end angle=180,radius=%s];'%(R_,R_) if hemi else r'\draw[semithick] (0,0) circle[radius=%s];'%R_)+r'\draw[semithick] (%s,0) arc[start angle=180,end angle=360,x radius=%s,y radius=%.3f];\draw[dashed] (%s,0) arc[start angle=0,end angle=180,x radius=%s,y radius=%.3f];'%(-R_,R_,b,R_,R_,b)
    return tp(o+r'\fill (0,0) circle[radius=1.3pt];\draw[semithick] (%s,0)--(%s,0);\node[%s,inner sep=2.5pt] at (%s,%.3f) {%s};'%(-R_ if diam else 0,R_,'above',0 if diam else R_*.44,b if diam else b*.87,l))
def pair(a,b): return a+r'\hspace{6mm}'+b
def eul(F_,V,E_): return F_+V==E_+2

T('19-119',split=2)
R(r"Euler's formula: $F+V=E+2$ (faces, vertices, edges). \; A prism has 2 equal bases. A pyramid has 1 base and 1 top point. \; A cross section is the flat shape made by a cut.")
F(r"The base of a prism has 10 sides. Count its faces, vertices and edges. Check with Euler's formula.",[
 (r'F=2+10=\blk',r'2 bases and 10 sides.'),
 (r'V=10+10=\blk',r'10 corners on each base.'),
 (r'E=10+10+10=\blk',r'Top, bottom, upright.'),
 (r'12+20=30+2=\blk',r'Check: both sides are equal.')],['12','20','30','32'])
eul(12,20,30) or 1/0
_V,_f=prism(8,1,1.6,8); assert FVE(_f)==(10,16,24)
P(Fg(r'Count $F$, $V$ and $E$ for this prism.',solid(_V,_f,3.2,2.6)),r'$F=10$, $V=16$, $E=24$',FVE(_f)==(10,16,24) and eul(10,16,24))
_V={'A':(0,0,0),'B':(1,0,0),'C':(1,1,0),'D':(0,1,0),'E':(0,0,1),'F':(1,0,1),'G':(1,1,1),'H':(0,1,1),'T':(.5,.5,1.8)}; _g=['ABCD','ABFE','BCGF','CDHG','DAEH','EFT','FGT','GHT','HET']
P(Fg(r'A pyramid stands on a cube. Count $F$, $V$ and $E$ of the whole solid.',solid(_V,_g,3.2,2.7)),r'$F=9$, $V=9$, $E=16$',FVE(_g)==(9,9,16) and eul(9,9,16))
_V=ngon(3,1,0,-60,'ABC')|{'T':(0,0,1.3),'S':(0,0,-1.3)}; _h=['ABT','BCT','CAT','ABS','BCS','CAS']
P(Fg(r'Two triangular pyramids are joined at their bases. Count $F$, $V$ and $E$.',solid(_V,_h,3.2,2.7)),r'$F=6$, $V=5$, $E=9$',FVE(_h)==(6,5,9) and eul(6,5,9))
_V=ngon(3,1,0,-50,'ABC')|ngon(3,1,1.9,-50,'abc'); _j=['ABC','abc','ABba','BCcb','CAac']
P(Fg(r'A plane cuts this prism parallel to its bases. Name the cross section.',solid(_V,_j,3.2,2.7)),r'a triangle, the same size as the bases','hand: naming a shape')
P(r'The base of a pyramid has 10 sides. Count $F$, $V$ and $E$.',r'$F=11$, $V=11$, $E=20$',(1+10,10+1,10+10)==(11,11,20) and eul(11,11,20))
P(r'A convex polyhedron has 14 faces and 24 edges. How many vertices does it have?',r'12',24+2-14==12)
P(r'A convex polyhedron has 24 vertices and 36 edges. How many faces does it have?',r'14',36+2-24==14)
P(r'A prism has 36 edges. How many sides does its base have? Find $F$ and $V$.',r'12 sides; $F=14$, $V=24$',36/3==12 and eul(12+2,2*12,36))
P(r'A pyramid has 14 edges. How many sides does its base have? Find $F$ and $V$.',r'7 sides; $F=8$, $V=8$',14/2==7 and eul(8,8,14))
P(r'An icosahedron has 20 faces. Each face is a triangle. Find $E$ and $V$.',r'$E=\frac{20\cdot3}{2}=30$; $V=12$',20*3/2==30 and eul(20,12,30))
M(r'Ahmed counts a hexagonal prism: \; $F=8$, $V=12$, $E=12$. \; Use $F+V=E+2$ to test it. What went wrong? Write the correct answer.',r'$8+12=20$ but $12+2=14$. The 6 upright edges are missing: $E=18$',eul(2+6,12,18) and 12+6==18)
W(r'A quartz crystal is shaped like a hexagonal prism with a hexagonal pyramid on top. Find $F$, $V$ and $E$.',r'$F=1+6+6=13$, $V=6+6+1=13$, $E=6\cdot4=24$',eul(1+6+6,6+6+1,6+6+6+6))
W(r'A round cheese is a cylinder. Yara cuts it straight down through the center. Rafael cuts a second cheese parallel to its base. Name each cross section.',r'Yara: a rectangle. Rafael: a circle.','hand: naming shapes')
X(r'A convex polyhedron has 7 faces and 12 edges. Find $V$.',r'7',12+2-7==7)
X(r'The base of a prism has 7 sides. How many edges does the prism have?',r'21',3*7==21)
X(r'How many faces does a pyramid have if its base has 5 sides?',r'6',1+5==6)

def Sb(a,b,c): return 2*(a*b+b*c+a*c)
def Sc(r,h): return 2*r*r+2*r*h      # times pi
T('19-120',split=2)
R(r'Prism: $S=2B+Ph$. \; Cylinder: $S=2\pi r^2+2\pi rh$. \; That is two bases plus the sides. The lateral area is the sides only.')
F(r'A cylinder has radius 5 cm and surface area $130\pi\text{ cm}^2$. Find the height.',[
 (r'130\pi=2\pi(5)^2+2\pi(5)h',r'Put in the numbers you know.'),
 (r'130\pi=\blk\pi+\blk\pi h',r'Two circles, then the side.'),
 (r'\blk\pi=10\pi h',r'Subtract $50\pi$.'),
 (r'h=\blk\text{ cm}',r'Divide by $10\pi$.')],['50','10','80','8'])
Sc(5,8)==130 or 1/0
P(Fg(r'Find the surface area of the box.',box(7,4,6,'7 cm','4 cm','6 cm')),r'$188\text{ cm}^2$',Sb(7,4,6)==188)
P(Fg(r'The bases are right triangles with hypotenuse 13 in. Find the surface area.',tprism([(0,0),(12,0),(0,5)],10,{'AB':('12 in',-1,.5),'AC':('5 in',1,.5),'BE':('10 in',-1,.5)},right=['BAC'],h=2.2)),r'$360\text{ in}^2$',5**2+12**2==13**2 and 5*12+(5+12+13)*10==360)
P(Fg(r'Find the exact surface area.',cyl(4,9,'4 m','9 m')),r'$104\pi\text{ m}^2$',Sc(4,9)==104)
P(Fg(r'Find the exact surface area.',cyl(6,5,'12 ft','5 ft',diam=True,w=3)),r'$132\pi\text{ ft}^2$',Sc(6,5)==132)
P(r'A cube has edge 9 in. Find the surface area.',r'$486\text{ in}^2$',6*9**2==486)
P(r'A prism has base area $20\text{ cm}^2$, base perimeter 18 cm and height 7 cm. Find the surface area.',r'$166\text{ cm}^2$',2*20+18*7==166)
P(r'A cylinder has radius 9 m and height 4 m. Find the exact lateral area.',r'$72\pi\text{ m}^2$',2*9*4==72)
P(r'A cylinder has radius 2.5 cm and height 8 cm. Find the surface area to two decimal places.',r'$52.5\pi\approx164.93\text{ cm}^2$',Sc(2.5,8)==52.5 and rn(52.5*pi,'164.93'))
P(r'A cube has surface area $384\text{ ft}^2$. Find the edge.',r'8 ft',6*8**2==384)
P(r'A box has base 8 m by 3 m and surface area $180\text{ m}^2$. Find the height.',r'6 m',Sb(8,3,6)==180)
M(r'A cylinder has radius 6 cm and height 10 cm. Ivan writes: \; $S=2\pi(6)(10)=120\pi\text{ cm}^2$. \; What went wrong? Write the correct answer.',r'That is only the side. Add the two circles: $72\pi+120\pi=192\pi\text{ cm}^2$',Sc(6,10)==192 and 2*6*10==120)
W(r'A gift box is 30 cm by 20 cm by 10 cm. How much paper covers it exactly, with no overlap?',r'$2{,}200\text{ cm}^2$',Sb(30,20,10)==2200)
W(r'A pool is 10 m long, 5 m wide and 2 m deep. Workers tile the floor and the four walls. How many square meters do they tile?',r'floor 50, walls $30\cdot2=60$; $110\text{ m}^2$',10*5+2*(10+5)*2==110)
X(r'A cube has edge 5 cm. Find the surface area.',r'$150\text{ cm}^2$',6*25==150)
X(r'A cylinder has radius 2 in and height 5 in. Find the exact surface area.',r'$28\pi\text{ in}^2$',Sc(2,5)==28)
X(r'A box is 6 ft by 2 ft by 1 ft. Find the surface area.',r'$40\text{ ft}^2$',Sb(6,2,1)==40)

def Sp(s,l): return s*s+2*s*l
def Sk(r,l): return r*r+r*l         # times pi
T('19-121',split=2)
R(r'Regular pyramid: $S=B+\frac12P\ell$. \; Cone: $S=\pi r^2+\pi r\ell$. \; $\ell$ is the slant height. Cone: $\ell^2=r^2+h^2$. Square pyramid: $\ell^2=\left(\frac s2\right)^2+h^2$.')
F(r'A cone has radius 9 cm and height 40 cm. Find the exact surface area.',[
 (r'\ell^2=9^2+40^2=\blk',r'Find the slant height first.'),
 (r'\ell=\blk',r'Square root.'),
 (r'S=\pi(9)^2+\pi(9)(41)=\blk\pi+\blk\pi',r'Base, then the side.'),
 (r'S=\blk\pi\text{ cm}^2',r'Add.')],['1681','41','81','369','450'])
(9**2+40**2==41**2 and Sk(9,41)==450) or 1/0
P(Fg(r'Find the surface area of the square pyramid.',pyr(8,8,sqrt(20),'8 m',ll='6 m')),r'$160\text{ m}^2$',Sp(8,6)==160)
P(Fg(r'Find the slant height $\ell$ and the surface area of the square pyramid.',pyr(18,18,12,'18 ft',lh='12 ft',ll=r'$\ell$')),r'$\ell=15$ ft; $864\text{ ft}^2$',9**2+12**2==15**2 and Sp(18,15)==864)
P(Fg(r'Find the exact surface area of the cone.',cone(4,sqrt(33),'4 cm',ll='7 cm')),r'$44\pi\text{ cm}^2$',Sk(4,7)==44)
P(Fg(r'Find the slant height $\ell$ and the exact surface area of the cone.',cone(12,5,'12 in','5 in',r'$\ell$',w=4)),r'$\ell=13$ in; $300\pi\text{ in}^2$',12**2+5**2==13**2 and Sk(12,13)==300)
P(r'A regular pyramid has base perimeter 36 cm and slant height 8 cm. Find the lateral area.',r'$144\text{ cm}^2$',Q(36*8,2)==144)
P(r'A square pyramid has base edge 40 m and height 21 m. Find the surface area.',r'$\ell=29$ m; $3{,}920\text{ m}^2$',20**2+21**2==29**2 and Sp(40,29)==3920)
P(r'A cone has radius 2.5 ft and slant height 6 ft. Find the surface area to two decimal places.',r'$21.25\pi\approx66.76\text{ ft}^2$',Sk(2.5,6)==21.25 and rn(21.25*pi,'66.76'))
P(r'A cone has radius 6 cm and lateral area $90\pi\text{ cm}^2$. Find the slant height.',r'15 cm',6*15==90)
P(r'A square pyramid has base edge 6 in and surface area $132\text{ in}^2$. Find the slant height.',r'8 in',Sp(6,8)==132)
P(r'A cone has radius 12 m and slant height 20 m. Find the height and the exact surface area.',r'16 m; $384\pi\text{ m}^2$',20**2-12**2==16**2 and Sk(12,20)==384)
M(r'A square pyramid has base edge 24 cm and height 5 cm. Aisha writes: \; $S=24^2+\frac12(96)(5)=816\text{ cm}^2$. \; What went wrong? Write the correct answer.',r'5 is the height, not the slant height. $\ell=\sqrt{12^2+5^2}=13$, so $S=576+624=1{,}200\text{ cm}^2$',12**2+5**2==13**2 and Sp(24,13)==1200 and 576+48*5==816)
W(r'A tent is a cone with radius 3 m and height 4 m. It has no floor. Find the area of the cloth, to two decimal places.',r'$\ell=5$ m; $15\pi\approx47.12\text{ m}^2$',3**2+4**2==5**2 and rn(15*pi,'47.12'))
W(r'The Great Pyramid in Egypt had a square base with sides about 230 m. Its slant height was about 186 m. Find the area of its four sides.',r'$\frac12(920)(186)=85{,}560$; about $86{,}000\text{ m}^2$',Q(4*230*186,2)==85560)
X(r'A cone has radius 5 m and slant height 8 m. Find the exact lateral area.',r'$40\pi\text{ m}^2$',5*8==40)
X(r'A square pyramid has base edge 5 cm and slant height 9 cm. Find $S$.',r'$115\text{ cm}^2$',Sp(5,9)==115)
X(r'A cone has radius 8 in and height 6 in. Find the slant height.',r'10 in',8**2+6**2==10**2)

T('19-122',split=2)
R(r'$V=Bh$, the area of the base times the height. \; Box: $V=\ell wh$. \; Cylinder: $V=\pi r^2h$. \; Volume is in cubic units.')
F(r'A cylinder has volume $245\pi\text{ m}^3$ and height 5 m. Find the radius.',[
 (r'245\pi=\pi r^2(\blk)',r'Put in the numbers you know.'),
 (r'r^2=\blk',r'Divide by $5\pi$.'),
 (r'r=\blk\text{ m}',r'Square root.')],['5','49','7'])
7**2*5==245 or 1/0
P(Fg(r'Find the volume of the box.',box(8,3,7,'8 in','3 in','7 in')),r'$168\text{ in}^3$',8*3*7==168)
P(Fg(r'Find the volume of the triangular prism.',(lambda V:fig('',{k:flat(v) for k,v in V.items()},4.4,2.4,seg=['AB','BC','CA','BE','CF','EF'],dash=['AD','DE','DF','CH'],right=['CHB'],mid={'AB':('10 cm',-1,.5),'BE':('9 cm',-1,.5)},extra=lambda Z:dim(-.2,0,Z['C'][1],'6 cm')))({'A':(0,0,0),'B':(10,0,0),'C':(4,0,6),'D':(0,9,0),'E':(10,9,0),'F':(4,9,6),'H':(4,0,0)})),r'$270\text{ cm}^3$',Q(10*6,2)*9==270)
P(Fg(r'Find the exact volume.',cyl(5,6,'5 ft','6 ft',w=3)),r'$150\pi\text{ ft}^3$',5**2*6==150)
P(Fg(r'Find the exact volume.',cyl(4,11,'8 m','11 m',diam=True)),r'$176\pi\text{ m}^3$',4**2*11==176)
P(r'A cube has edge 8 cm. Find the volume.',r'$512\text{ cm}^3$',8**3==512)
P(r'A cylinder has radius 2.5 in and height 4 in. Find the volume to two decimal places.',r'$25\pi\approx78.54\text{ in}^3$',2.5**2*4==25 and rn(25*pi,'78.54'))
P(r'A prism has volume $135\text{ m}^3$ and base area $27\text{ m}^2$. Find the height.',r'5 m',Q(135,27)==5)
P(r'A cylinder has volume $320\pi\text{ cm}^3$ and radius 8 cm. Find the height.',r'5 cm',8**2*5==320)
P(r'A cube has volume $343\text{ ft}^3$. Find the edge.',r'7 ft',7**3==343)
P(r'A pipe is 30 cm long. Its outer radius is 4 cm and its inner radius is 3 cm. Find the exact volume of the metal.',r'$210\pi\text{ cm}^3$',(4**2-3**2)*30==210)
M(r'A box is 2 m by 50 cm by 30 cm. Kwame writes: \; $V=2\cdot50\cdot30=3{,}000\text{ cm}^3$. \; What went wrong? Write the correct answer.',r'The units are mixed. 2 m $=200$ cm, so $V=200\cdot50\cdot30=300{,}000\text{ cm}^3$',200*50*30==300000)
W(r'A pool is 25 m long, 10 m wide and 1.6 m deep. One cubic meter is 1,000 liters. How many liters fill the pool?',r'$400\text{ m}^3=400{,}000$ liters',near(25*10*1.6,400))
W(r'A can must hold $330\text{ cm}^3$ of juice. Its radius is 3 cm. How tall must it be, to one decimal place?',r'$h=\dfrac{330}{9\pi}\approx11.7$ cm',rn(330/(9*pi),'11.7'))
X(r'A box is 9 in by 5 in by 2 in. Find the volume.',r'$90\text{ in}^3$',9*5*2==90)
X(r'A cylinder has radius 4 m and height 5 m. Find the exact volume.',r'$80\pi\text{ m}^3$',4**2*5==80)
X(r'A prism has base area $14\text{ cm}^2$ and height 6 cm. Find the volume.',r'$84\text{ cm}^3$',14*6==84)

T('19-123',split=2)
R(r'Pyramid and cone: $V=\frac13Bh$. \; Cone: $V=\frac13\pi r^2h$. \; This is one third of the prism or cylinder. \; Use the height $h$, not the slant height $\ell$.')
F(r'A cone has radius 8 cm and slant height 17 cm. Find the exact volume.',[
 (r'h^2=17^2-8^2=\blk',r'Find the height first.'),
 (r'h=\blk',r'Square root.'),
 (r'V=\tfrac13\pi(8)^2(15)=\tfrac13\pi(\blk)(15)',r'Square the radius.'),
 (r'V=\blk\pi\text{ cm}^3',r'$64\cdot5$')],['225','15','64','320'])
(17**2-8**2==15**2 and Q(64*15,3)==320) or 1/0
P(Fg(r'Find the volume of the square pyramid.',pyr(10,10,12,'10 m',lh='12 m')),r'$400\text{ m}^3$',Q(100*12,3)==400)
P(Fg(r'The base is a rectangle. Find the volume of the pyramid.',pyr(7,6,9,'7 in','6 in',lh='9 in')),r'$126\text{ in}^3$',Q(42*9,3)==126)
P(Fg(r'Find the exact volume of the cone.',cone(3,10,'3 cm','10 cm')),r'$30\pi\text{ cm}^3$',Q(9*10,3)==30)
P(Fg(r'Find the exact volume of the cone.',cone(6,7,'12 ft','7 ft',diam=True)),r'$84\pi\text{ ft}^3$',Q(36*7,3)==84)
P(r'A pyramid has base area $50\text{ m}^2$ and height 9 m. Find the volume.',r'$150\text{ m}^3$',Q(50*9,3)==150)
P(r'A cone has radius 4 in and height 5 in. Find the volume to two decimal places.',r'$\dfrac{80\pi}{3}\approx83.78\text{ in}^3$',Q(16*5,3)==Q(80,3) and rn(80*pi/3,'83.78'))
P(r'A cone has radius 7 cm and slant height 25 cm. Find the height and the exact volume.',r'24 cm; $392\pi\text{ cm}^3$',25**2-7**2==24**2 and Q(49*24,3)==392)
P(r'The base of a pyramid is a right triangle with legs 6 ft and 9 ft. The pyramid is 8 ft high. Find the volume.',r'$72\text{ ft}^3$',Q(6*9,2)*Q(8,3)==72)
P(r'A cone has volume $147\pi\text{ m}^3$ and height 9 m. Find the radius.',r'7 m',Q(49*9,3)==147)
P(r'A square pyramid has volume $128\text{ cm}^3$ and base edge 8 cm. Find the height.',r'6 cm',Q(64*6,3)==128)
M(r'A cone has radius 9 in and slant height 15 in. Minh writes: \; $V=\frac13\pi(9)^2(15)=405\pi\text{ in}^3$. \; What went wrong? Write the correct answer.',r'15 is the slant height. $h=\sqrt{15^2-9^2}=12$, so $V=\frac13\pi(81)(12)=324\pi\text{ in}^3$',15**2-9**2==12**2 and 27*12==324 and 27*15==405)
W(r'An ice cream cone has radius 3 cm and height 12 cm. How much ice cream fills it to the top, to two decimal places?',r'$36\pi\approx113.10\text{ cm}^3$',Q(9*12,3)==36 and rn(36*pi,'113.10'))
W(r'A cup is a cone with radius 4 cm and height 9 cm. Zara fills it with water and pours it into an empty glass. The glass is a cylinder with radius 4 cm. How high is the water?',r'3 cm (one third of 9 cm)',Q(16*9,3)==16*3)
X(r'A cone has radius 2 m and height 6 m. Find the exact volume.',r'$8\pi\text{ m}^3$',Q(4*6,3)==8)
X(r'A square pyramid has base edge 3 ft and height 8 ft. Find the volume.',r'$24\text{ ft}^3$',Q(9*8,3)==24)
X(r'A cylinder holds 60 L. A cone has the same base and height. What does it hold?',r'20 L',Q(60,3)==20)

def Vs(r): return Q(4,3)*Q(r)**3
T('19-124',split=2)
R(r'Sphere: $S=4\pi r^2$ and $V=\frac43\pi r^3$. \; Hemisphere: $V=\frac23\pi r^3$. \; To go back from $r^2$, take a square root. To go back from $r^3$, take a cube root.')
F(r'A sphere has volume $4{,}500\pi\text{ cm}^3$. Find the radius and the surface area.',[
 (r'4{,}500\pi=\tfrac43\pi r^3',r'Put in the volume.'),
 (r'r^3=4{,}500\cdot\tfrac34=\blk',r'Divide by $\pi$. Multiply by $\frac34$.'),
 (r'r=\blk\text{ cm}',r'Cube root.'),
 (r'S=4\pi(15)^2=\blk\pi\text{ cm}^2',r'Use $S=4\pi r^2$.')],['3375','15','900'])
(Vs(15)==4500 and 4*15**2==900 and 15**3==3375) or 1/0
P(Fg(r'Find the exact surface area of the sphere.',sph('13 cm')),r'$676\pi\text{ cm}^2$',4*13**2==676)
P(Fg(r'Find the exact volume of the sphere.',sph('36 in',True)),r'$7{,}776\pi\text{ in}^3$',Vs(18)==7776)
P(r'A sphere has radius 1 m. Find its exact surface area and volume.',r'$4\pi\text{ m}^2$; $\dfrac{4\pi}{3}\text{ m}^3$',4*1==4 and Vs(1)==Q(4,3))
P(Fg(r'Find the exact volume of the hemisphere.',sph('12 ft',hemi=True,R_=1.4)),r'$1{,}152\pi\text{ ft}^3$',Vs(12)/2==1152)
P(r'A sphere has radius 2.5 cm. Find the surface area to two decimal places.',r'$25\pi\approx78.54\text{ cm}^2$',4*2.5**2==25 and rn(25*pi,'78.54'))
P(r'A sphere has diameter 3 in. Find the volume to two decimal places.',r'$4.5\pi\approx14.14\text{ in}^3$',Vs(Q(3,2))==Q(9,2) and rn(4.5*pi,'14.14'))
P(r'A solid hemisphere has radius 7 m. Find the exact surface area, with the flat base.',r'$147\pi\text{ m}^2$',2*49+49==147)
P(r'A sphere has surface area $400\pi\text{ ft}^2$. Find the radius.',r'10 ft',4*10**2==400)
P(r'A sphere has surface area $324\pi\text{ cm}^2$. Find the exact volume.',r'$r=9$; $972\pi\text{ cm}^3$',4*9**2==324 and Vs(9)==972)
P(r'A sphere has volume $\frac{256\pi}{3}\text{ m}^3$. Find the radius and the exact surface area.',r'4 m; $64\pi\text{ m}^2$',Vs(4)==Q(256,3) and 4*16==64)
M(r'A sphere has radius 6 in. Pedro writes: \; $V=\frac43\pi(6)^3=\frac43\pi(18)=24\pi\text{ in}^3$. \; What went wrong? Write the correct answer.',r'$6^3$ means $6\cdot6\cdot6=216$, not $6\cdot3$. $V=\frac43\pi(216)=288\pi\text{ in}^3$',Vs(6)==288 and Q(4*18,3)==24)
W(r'A basketball is about 24 cm across. Find its surface area, to the nearest square centimeter.',r'$576\pi\approx1{,}810\text{ cm}^2$',4*12**2==576 and round(576*pi)==1810)
W(r'Three balls of radius 3 cm just fit in a can, one on top of the other. The can has radius 3 cm. Find the exact volume of the empty space.',r'$h=18$ cm; $162\pi-108\pi=54\pi\text{ cm}^3$',9*(3*6)==162 and 3*Vs(3)==108 and 162-108==54)
X(r'A sphere has radius 9 m. Find the exact surface area.',r'$324\pi\text{ m}^2$',4*81==324)
X(r'A sphere has radius 3 in. Find the exact volume.',r'$36\pi\text{ in}^3$',Vs(3)==36)
X(r'A sphere has surface area $16\pi\text{ cm}^2$. Find the radius.',r'2 cm',4*2**2==16)

T('19-125',split=2)
R(r'Scale factor $\frac ab$: \; surface areas have ratio $\frac{a^2}{b^2}$; \; volumes have ratio $\frac{a^3}{b^3}$. \; To go back, take square roots of areas or cube roots of volumes.')
F(r'Two similar prisms have volumes $24\text{ cm}^3$ and $81\text{ cm}^3$. The smaller surface area is $52\text{ cm}^2$. Find the larger surface area.',[
 (r'\dfrac{24}{81}=\dfrac{8}{\blk}',r'Simplify the ratio of volumes.'),
 (r'\dfrac{\sqrt[3]{8}}{\sqrt[3]{27}}=\dfrac{2}{\blk}',r'Cube roots give the scale factor.'),
 (r'\dfrac{2^2}{3^2}=\dfrac{4}{\blk}=\dfrac{52}{S}',r'Surface areas: square it.'),
 (r'S=\blk\text{ cm}^2',r'$4S=9(52)$. Divide by 4.')],['27','3','9','117'])
(Q(24,81)==Q(2,3)**3 and 52*Q(9,4)==117) or 1/0
P(Fg(r'Are the cylinders similar? Show why.',pair(cyl(2,5,'2 cm','5 cm',.9,9),cyl(3,8,'3 cm','8 cm',1.35,9))),r'no; $\frac23\neq\frac58$',Q(2,3)!=Q(5,8))
P(Fg(r'The cones are similar. The smaller volume is $32\pi\text{ m}^3$. Find the larger volume.',pair(cone(4,6,hl='6 m',w=1.8,hh=9),cone(6,9,hl='9 m',w=2.7,hh=9))),r'$108\pi\text{ m}^3$',Q(16*6,3)==32 and 32*Q(9,6)**3==108==Q(36*9,3))
P(r'Box 1 is 2 by 4 by 5. Box 2 is 6 by 12 by 15. Are they similar? If so, give the scale factor.',r'yes; $1:3$',Q(2,6)==Q(4,12)==Q(5,15)==Q(1,3))
P(r'The scale factor is $2:7$. Find the ratio of the surface areas and the ratio of the volumes.',r'$4:49$; $8:343$',(2**2,7**2,2**3,7**3)==(4,49,8,343))
P(r'Two similar solids have volumes $64\text{ in}^3$ and $125\text{ in}^3$. Find the scale factor.',r'$4:5$',(4**3,5**3)==(64,125))
P(r'Two similar solids have surface areas $36\text{ m}^2$ and $121\text{ m}^2$. Find the ratio of the volumes.',r'$216:1{,}331$',(6**2,11**2,6**3,11**3)==(36,121,216,1331))
P(r'The scale factor is $1:4$. The smaller volume is $3\text{ ft}^3$. Find the larger volume.',r'$192\text{ ft}^3$',3*4**3==192)
P(r'The scale factor is $3:5$. The larger volume is $250\text{ cm}^3$. Find the smaller volume.',r'$54\text{ cm}^3$',250*Q(3,5)**3==54)
P(r'The scale factor is $4:5$. The smaller surface area is $48\text{ m}^2$. Find the larger surface area.',r'$75\text{ m}^2$',48*Q(5,4)**2==75)
P(r'Two similar solids have surface areas $12\text{ in}^2$ and $27\text{ in}^2$. The smaller volume is $16\text{ in}^3$. Find the larger volume.',r'$2:3$; $54\text{ in}^3$',Q(12,27)==Q(2,3)**2 and 16*Q(3,2)**3==54)
M(r'Two similar solids have scale factor $2:5$. The smaller volume is $16\text{ cm}^3$. Nia writes: \; $16\cdot\frac{25}{4}=100\text{ cm}^3$. \; What went wrong? Write the correct answer.',r'Nia squared the scale factor. For volume, cube it: $16\cdot\frac{125}{8}=250\text{ cm}^3$',16*Q(5,2)**3==250 and 16*Q(25,4)==100)
W(r'An artist makes a small clay model of a statue. Every length is $\frac{1}{20}$ of the real one. The model uses $50\text{ cm}^3$ of clay. How much clay does the statue use? ($1\text{ m}^3=1{,}000{,}000\text{ cm}^3$)',r'$50\cdot20^3=400{,}000\text{ cm}^3=0.4\text{ m}^3$',50*20**3==400000)
W(r'A round balloon grows until its radius is 2 times as long. How many times as much air is inside? How many times as large is its surface?',r'8 times the air; 4 times the surface',(2**3,2**2)==(8,4))
X(r'Two spheres have radii 2 and 9. Find the ratio of the surface areas.',r'$4:81$',(4,81)==(2**2,9**2))
X(r'The scale factor is $1:5$. Find the ratio of the volumes.',r'$1:125$',5**3==125)
X(r'Two cubes have volumes 8 and 27. Find the ratio of the edges.',r'$2:3$',(2**3,3**3)==(8,27))
