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
D=r'^\circ'
def ok2(v,u): return near(float(v),float(u))
def Tk(b): return tp(b)
def pg(b,h,s,bl,hl,sl='',w=4.4,hh=1.9):      # parallelogram: base b, height h, slanted side s
    k=sqrt(s*s-h*h); return fig('ABCD',{'A':(0,0),'B':(b,0),'C':(b+k,h),'D':(k,h),'H':(k,0)},w,hh,lab={'AB':bl}|({'AD':sl} if sl else {}),dash=['DH'],right=['DHB'],mid={'DH':(hl,1,.5)})
def tri(b,h,k,bl,hl,w=4.4,hh=2.1):           # triangle: base b, top point k along it
    p={'A':(0,0),'B':(b,0),'C':(k,h),'H':(k,0)}; o=k>b
    return fig('ABC',p,w,hh,lab={'AB':bl},dash=['CH']+(['BH'] if o else []),right=['CHB' if not o else 'CHA'],mid={'CH':(hl,1,.5)})
def trz(a,b,k,h,al,bl,hl,w=4.2,hh=1.9):      # trapezoid: bottom a, top b starting at k
    return fig('ABCD',{'A':(0,0),'B':(a,0),'C':(k+b,h),'D':(k,h),'H':(k,0)},w,hh,lab={'AB':al,'CD':bl},dash=['DH'] if k else [],right=['DHB'] if k else ['DAB'],mid={('DH' if k else 'DA'):(hl,-1 if k==0 else 1,.5)})
def dia(p,q,f,w=2.9,hh=2.4):                 # kite or rhombus: across p, up q, the diagonals cross f of the way along p
    return fig('ABCD',{'A':(0,0),'B':(f*p,-q/2),'C':(p,0),'D':(f*p,q/2)},w,hh,dash=['AC','BD'])
def sect(n,rl,L='',R_=1.15,st=0,show=True,r=.3,seg=False):   # a sector of n degrees, shaded
    a,b=rad(st),rad(st+n); o=r'\draw[thin] (0,0) circle[radius=%s];'%R_
    if seg: o+=r'\draw[semithick,fill=black!18] (%.3f,%.3f) arc[start angle=%s,end angle=%s,radius=%s]--cycle;\draw[semithick] (%.3f,%.3f)--(0,0)--(%.3f,%.3f);'%(R_*cos(a),R_*sin(a),st,st+n,R_,R_*cos(a),R_*sin(a),R_*cos(b),R_*sin(b))
    else: o+=r'\draw[semithick,fill=black!10] (0,0)--(%.3f,%.3f) arc[start angle=%s,end angle=%s,radius=%s]--cycle;'%(R_*cos(a),R_*sin(a),st,st+n,R_)
    if L: o+=r'\draw[very thick] (%.3f,%.3f) arc[start angle=%s,end angle=%s,radius=%s];'%(R_*cos(a),R_*sin(a),st,st+n,R_)
    if n==90: o+=r'\draw[thin,rotate=%s] (.18,0)--(.18,.18)--(0,.18);'%st
    elif show:
        X,Y=_place(a,rad(n),r,f'${n}{D}$'); o+=r'\draw[thin] (%.3f,%.3f) arc[start angle=%s,end angle=%s,radius=%s];\node[inner sep=0pt] at (%.3f,%.3f) {$%s%s$};'%(r*cos(a),r*sin(a),st,st+n,r,X,Y,n,D)
    W,H=_size(rl); q=a-pi/2; d=W/2*abs(cos(q))+H/2*abs(sin(q))+.07; m=.55*R_
    o+=r'\node[inner sep=0pt] at (%.3f,%.3f) {%s};'%(m*cos(a)+d*cos(q),m*sin(a)+d*sin(q),rl)
    if L: c=rad(st+n/2); W,H=_size(L); d=R_+.1+W/2*abs(cos(c))+H/2*abs(sin(c)); o+=r'\node[inner sep=0pt] at (%.3f,%.3f) {%s};'%(d*cos(c),d*sin(c),L)
    return Tk(o)
def cir(l,diam=False,R_=1.1): return Tk(r'\draw[semithick] (0,0) circle[radius=%s];\fill (0,0) circle[radius=1.3pt];\draw[semithick] (%s,0)--(%s,0);\node[above,inner sep=2.5pt] at (%s,0) {%s};'%(R_,-R_ if diam else 0,R_,0 if diam else R_/2,l))
def ring(R1,r2,l1,l2,s=1.2):
    k=s/R1; return Tk(r'\draw[semithick,fill=black!18] (0,0) circle[radius=%.3f];\draw[semithick,fill=white] (0,0) circle[radius=%.3f];\fill (0,0) circle[radius=1.3pt];\draw[semithick] (0,0)--(%.3f,0) node[midway,above,inner sep=2pt]{%s};\draw[semithick] (0,0)--(%.3f,%.3f);\node[right,inner sep=1pt] at (%.3f,%.3f) {%s};\draw[thin] (%.3f,%.3f)--(%.3f,%.3f);'%(s,r2*k,r2*k,l2,s*cos(rad(-60)),s*sin(rad(-60)),s+.35,-.9*s,l1,s*.8*cos(rad(-60)),s*.8*sin(rad(-60)),s+.3,-.9*s))
def rpoly(n,sl,al,R_=1.25,rl=''):            # a regular polygon on a side, with its apothem
    c='ABCDEFGHIJ'[:n]; st=-90-180/n; P_={k:(R_*cos(rad(st+360*i/n)),R_*sin(rad(st+360*i/n))) for i,k in enumerate(c)}; ap=R_*cos(pi/n)
    return fig(c,P_|{'O':(0,0),'M':(0,-ap)},9,2*R_*(.95 if n>4 else .8),lab={'AB':sl},seg=['OM']+(['OB'] if rl else []),right=['OMB'],mid={'OM':(al,-1,.38)}|({'OB':(rl,1,.5)} if rl else {}),dots='O')
def nline(t,part,u,lab=None):                # number line or a segment; t: places, part: the thick part
    o=r'\draw[semithick] (0,0)--(%.3f,0);\draw[line width=2.6pt] (%.3f,0)--(%.3f,0);'%(t[-1]*u,part[0]*u,part[1]*u)
    for i,v in enumerate(t): o+=r'\draw[semithick] (%.3f,-.1)--(%.3f,.1);\node[below,inner sep=5pt] at (%.3f,0) {$%s$};'%(v*u,v*u,v*u,lab[i] if lab else v)
    if lab:
        for a,b in zip(t,t[1:]): o+=r'\node[above,inner sep=4pt] at (%.3f,0) {%s cm};'%((a+b)/2*u,b-a)
    return Tk(o)

T('18-112',split=3)
R(r'Parallelogram: $A=bh$. \; Triangle: $A=\frac12bh$. \; The height $h$ is perpendicular to the base. It is never the slanted side.')
F(r'A parallelogram has sides 14 cm and 8 cm. The height to the 14 cm side is 6 cm. Find the height to the 8 cm side.',[
 (r'A=(14)(6)=\blk',r'Area from the 14 cm base.'),
 (r'\blk=8h',r'Same area from the 8 cm base.'),
 (r'h=\blk\text{ cm}',r'Divide by 8.')],['84','84','10.5'])
P(Fg(r'Find the area.',pg(13,5,6,'13 cm','5 cm','6 cm')),r'$65\text{ cm}^2$',13*5==65)
P(Fg(r'Find the area.',tri(16,7,10,'16 in','7 in')),r'$56\text{ in}^2$',Q(16*7,2)==56)
P(Fg(r'Find the area.',tri(8,9,11,'8 m','9 m',hh=2.2)),r'$36\text{ m}^2$',Q(8*9,2)==36)
P(Fg(r'Find the area of the triangle.',cgrid(0,10,-2,6,.34,'ABC',{'A':(2,-1),'B':(9,-1),'C':(5,5)})),r'$b=7$, $h=6$; 21 square units',Q((9-2)*(5+1),2)==21)
P(r'The sides of a right triangle are 9 cm, 12 cm and 15 cm. Find its area.',r'$54\text{ cm}^2$',9**2+12**2==15**2 and Q(9*12,2)==54)
P(r'A parallelogram has area $91\text{ ft}^2$ and base 13 ft. Find the height.',r'7 ft',Q(91,13)==7)
P(r'A triangle has area $45\text{ m}^2$ and base 18 m. Find the height.',r'5 m',Q(45*2,18)==5)
P(r'A parallelogram has sides 16 in and 10 in with a $30^\circ$ angle between them. Find the area.',r'$h=5$ in; $80\text{ in}^2$',ok2(16*10*sin(rad(30)),80))
P(r'The base of a triangle is 2 times its height. The area is $36\text{ cm}^2$. Find the height and the base.',r'$h=6$ cm, $b=12$ cm',Q(6*12,2)==36 and 12==2*6)
P(r'An isosceles triangle has sides 13 ft, 13 ft and 10 ft. Find the height to the 10 ft side. Find the area.',r'12 ft; $60\text{ ft}^2$',13**2-5**2==12**2 and Q(10*12,2)==60)
M(r'A triangle has base 12 m and height 7 m. Femi writes: \; $A=12\cdot7=84\text{ m}^2$. \; What went wrong? Write the correct answer.',r'84 is the parallelogram. A triangle is half of it: $42\text{ m}^2$',Q(12*7,2)==42)
W(r'The top of a barn wall is a triangle 24 ft wide and 9 ft high. One can of paint covers $50\text{ ft}^2$. How many cans are needed for one coat?',r'$108\text{ ft}^2$; $108\div50=2.16$, so 3 cans',Q(24*9,2)==108 and math.ceil(108/50)==3)
W(r'A slanted parking space is a parallelogram. It is 10 ft long at the curb. The far side is 18 ft from the curb, measured straight across. Find its area.',r'$180\text{ ft}^2$',10*18==180)
X(r'Find the area of a triangle with base 11 in and height 6 in.',r'$33\text{ in}^2$',Q(66,2)==33)
X(r'A parallelogram has base 15 cm and height 4 cm. Find the area.',r'$60\text{ cm}^2$',15*4==60)
X(r'A triangle has area $20\text{ m}^2$ and height 5 m. Find the base.',r'8 m',Q(40,5)==8)

T('18-113',split=2)
R(r'Trapezoid: $A=\frac12(b_1+b_2)h$. Add the two parallel sides first. \; Rhombus or kite: $A=\frac12d_1d_2$, half the product of the diagonals.')
F(r'A trapezoid has area $78\text{ in}^2$, height 6 in and one base 9 in. Find the other base $b$.',[
 (r'78=\tfrac12(9+b)(\blk)',r'Put in the numbers you know.'),
 (r'\blk=6(9+b)',r'Multiply both sides by 2.'),
 (r'\blk=9+b',r'Divide by 6.'),
 (r'b=\blk\text{ in}',r'Subtract 9.')],['6','156','26','17'])
Q((9+17)*6,2)==78 or 1/0
P(Fg(r'Find the area.',trz(15,9,2,4,'15 cm','9 cm','4 cm')),r'$48\text{ cm}^2$',Q((15+9)*4,2)==48)
P(Fg(r'Find the area.',trz(13,7,0,8,'13 m','7 m','8 m',w=3.4)),r'$80\text{ m}^2$',Q((13+7)*8,2)==80)
P(Fg(r'The diagonals of the rhombus are 20 ft and 9 ft. Find the area.',dia(20,9,.5,3.8)),r'$90\text{ ft}^2$',Q(20*9,2)==90)
P(Fg(r'The diagonals of the kite are 11 in and 6 in. Find the area.',dia(11,6,.32,3.6)),r'$33\text{ in}^2$',Q(11*6,2)==33)
P(r'A trapezoid has area $72\text{ cm}^2$ and bases 7 cm and 11 cm. Find the height.',r'8 cm',Q(72*2,7+11)==8)
P(r'A kite has area $70\text{ m}^2$. One diagonal is 14 m. Find the other.',r'10 m',Q(140,14)==10)
P(r'Find the area of the rhombus with vertices $(5,0)$, $(0,2)$, $(-5,0)$ and $(0,-2)$.',r'20 square units',Q((5+5)*(2+2),2)==20)
P(r'A rhombus has side 25 cm. One diagonal is 14 cm. Find the other diagonal and the area.',r'48 cm; $336\text{ cm}^2$',25**2-7**2==24**2 and Q(14*48,2)==336)
P(r'An isosceles trapezoid has bases 8 in and 20 in. Each leg is 10 in. Find the height and the area.',r'$h=8$ in; $112\text{ in}^2$',10**2-Q(20-8,2)**2==8**2 and Q((8+20)*8,2)==112)
P(r'A trapezoid has area $99\text{ ft}^2$ and height 9 ft. One base is 2 ft longer than the other. Find both bases.',r'10 ft and 12 ft',solve((x+x+2)*9-198,x)==[10])
M(r'The diagonals of a rhombus are 12 cm and 7 cm. Mei writes: \; $A=12\cdot7=84\text{ cm}^2$. \; What went wrong? Write the correct answer.',r'84 is the rectangle around it. Take half of the product: $42\text{ cm}^2$',Q(12*7,2)==42)
W(r'A garden bed is a trapezoid. Its parallel sides are 6 m and 10 m, and they are 3 m apart. One bag of soil covers $4\text{ m}^2$. How many bags are needed?',r'$24\text{ m}^2$; 6 bags',Q((6+10)*3,2)==24 and 24/4==6)
W(r'Camila makes 5 paper kites. Each kite has diagonals 40 cm and 70 cm. How much paper is in the 5 kites?',r'$5(1{,}400)=7{,}000\text{ cm}^2$',5*Q(40*70,2)==7000)
X(r'A trapezoid has bases 4 ft and 10 ft and height 7 ft. Find the area.',r'$49\text{ ft}^2$',Q(14*7,2)==49)
X(r'A rhombus has diagonals 6 cm and 15 cm. Find the area.',r'$45\text{ cm}^2$',Q(90,2)==45)
X(r'A kite has area $24\text{ in}^2$. One diagonal is 8 in. Find the other.',r'6 in',Q(48,8)==6)

T('18-114',split=2)
R(r'Scale factor $\frac ab$: \; perimeters have ratio $\frac ab$; \; areas have ratio $\frac{a^2}{b^2}$. \; To go back from areas, take square roots.')
F(r'Two similar figures have areas $98\text{ cm}^2$ and $162\text{ cm}^2$. The smaller perimeter is 35 cm. Find the larger perimeter.',[
 (r'\dfrac{98}{162}=\dfrac{49}{\blk}',r'Simplify the ratio of areas.'),
 (r'\dfrac{\sqrt{49}}{\sqrt{81}}=\dfrac{7}{\blk}',r'Square roots give the scale factor.'),
 (r'\dfrac79=\dfrac{35}{P}\quad\Rightarrow\quad7P=\blk',r'Perimeters: same ratio. Cross multiply.'),
 (r'P=\blk\text{ cm}',r'Divide by 7.')],['81','9','315','45'])
(Q(98,162)==Q(49,81) and Q(35*9,7)==45) or 1/0
def rects(a,b,k,al,bl,cl,dl,u=.2):
    f=lambda x_,w,h,p,q:r'\draw[semithick,fill=black!5] (%.3f,0) rectangle (%.3f,%.3f);\node[below,inner sep=2.5pt] at (%.3f,0) {%s};\node[right,inner sep=2.5pt] at (%.3f,%.3f) {%s};'%(x_,x_+w,h,x_+w/2,p,x_+w,h/2,q)
    return Tk(f(0,a*u,b*u,al,bl)+f(a*u+1.2,a*k*u,b*k*u,cl,dl))
P(Fg(r'The rectangles are similar. Find the ratio of the perimeters and the ratio of the areas.',rects(6,3,5/3,'6 cm','3 cm','10 cm','5 cm')),r'$3:5$; $9:25$',Q(6,10)==Q(3,5) and Q(18,50)==Q(9,25))
def trs(l1,l2,k,u=1.2):
    A=[(0,0),(1,0),(.3,.75)]; f=lambda x_,s,l:r'\draw[semithick,fill=black!5] (%.3f,0)--(%.3f,0)--(%.3f,%.3f)--cycle;\node[below,inner sep=2.5pt] at (%.3f,0) {%s};'%(x_,x_+s,x_+.3*s,.75*s,x_+s/2,l)
    return Tk(f(0,u,l1)+f(u+.5,u*k,l2))
P(Fg(r'The triangles are similar. The smaller area is $28\text{ in}^2$. Find the larger area.',trs('8 in','12 in',1.5)),r'$63\text{ in}^2$',28*Q(12,8)**2==63)
P(r'The scale factor is $4:9$. Find the ratio of the perimeters and the ratio of the areas.',r'$4:9$; $16:81$',(4**2,9**2)==(16,81))
P(r'Two similar figures have areas $25\text{ ft}^2$ and $81\text{ ft}^2$. Find the ratio of the sides.',r'$5:9$',(5**2,9**2)==(25,81))
P(r'Two similar figures have areas $12\text{ m}^2$ and $75\text{ m}^2$. Find the ratio of the perimeters.',r'$2:5$',Q(12,75)==Q(2,5)**2)
P(r'The scale factor is $3:7$. The smaller perimeter is 18 cm. Find the larger perimeter.',r'42 cm',Q(18*7,3)==42)
P(r'The scale factor is $2:7$. The smaller area is $12\text{ in}^2$. Find the larger area.',r'$147\text{ in}^2$',12*Q(7,2)**2==147)
P(r'The scale factor is $4:3$. The larger area is $80\text{ m}^2$. Find the smaller area.',r'$45\text{ m}^2$',80*Q(3,4)**2==45)
P(r'Two similar figures have perimeters 20 ft and 45 ft. The larger area is $162\text{ ft}^2$. Find the smaller area.',r'$32\text{ ft}^2$',162*Q(20,45)**2==32)
P(r'A figure is enlarged so its area is 5 times as large. By what factor does each side grow?',r'$\sqrt5$',ok2(sqrt(5)**2,5))
M(r'Two similar figures have scale factor $1:3$. The smaller area is $7\text{ cm}^2$. Oluchi writes: \; ``The larger area is $7\cdot3=21\text{ cm}^2$.\textquotedblright{} \; What went wrong? Write the correct answer.',r'Areas grow by the \emph{square} of the scale factor: $7\cdot3^2=63\text{ cm}^2$',7*3**2==63)
W(r'On a map, 1 cm stands for 5 km. A park covers $3\text{ cm}^2$ on the map. Find the real area of the park.',r'$3\cdot5^2=75\text{ km}^2$',3*5**2==75)
W(r'A photo is printed again with every side 1.5 times as long. The small print used 8 mL of ink. How much ink does the large print use?',r'$8(1.5)^2=18$ mL',8*1.5**2==18)
X(r'The scale factor is $5:6$. Find the ratio of the areas.',r'$25:36$',(5**2,6**2)==(25,36))
X(r'Two similar figures have areas 4 and 49. Find the ratio of the sides.',r'$2:7$',(2**2,7**2)==(4,49))
X(r'Every side of a figure is doubled. Its area was 9. Find the new area.',r'36',9*2**2==36)

def arcL(n,r): return Q(n,360)*2*r       # in units of pi
def secA(n,r): return Q(n,360)*r*r
T('18-115',split=2)
R(r'Circumference: $C=2\pi r=\pi d$. \; Arc length: $L=\frac{n}{360}\cdot2\pi r$. The arc is $\frac{n}{360}$ of the whole circle.')
F(r'An $80^\circ$ arc has length $8\pi$ cm. Find the radius.',[
 (r'8\pi=\dfrac{\blk}{360}\cdot2\pi r',r'Put in the numbers you know.'),
 (r'8\pi=\dfrac29\cdot2\pi r=\dfrac{\blk\pi}{9}r',r'Simplify: $\frac{80}{360}=\frac29$.'),
 (r'72=\blk r',r'Multiply by 9. Divide by $\pi$.'),
 (r'r=\blk\text{ cm}',r'Divide by 4.')],['80','4','4','18'])
arcL(80,18)==8 or 1/0
P(Fg(r'Find the exact circumference.',cir('11 cm')),r'$22\pi$ cm',2*11==22)
P(Fg(r'Find the exact circumference.',cir('13 ft',True)),r'$13\pi$ ft',Q(13,2)*2==13)
P(Fg(r'Find the exact arc length $L$.',sect(100,'18 m','$L$')),r'$10\pi$ m',arcL(100,18)==10)
P(Fg(r'Find the exact arc length $L$.',sect(270,'6 in','$L$')),r'$9\pi$ in',arcL(270,6)==9)
P(r'The radius is 6.2 m. Find the circumference to two decimal places.',r'$12.4\pi\approx38.96$ m',rn(2*pi*6.2,'38.96'))
P(r'A circle has circumference $46\pi$ in. Find the radius.',r'23 in',Q(46,2)==23)
P(r'The radius is 15 cm. Find the exact length of a $72^\circ$ arc.',r'$6\pi$ cm',arcL(72,15)==6)
P(r'The radius is 7 ft. Find the exact length of a $135^\circ$ arc.',r'$\dfrac{21\pi}{4}$ ft',arcL(135,7)==Q(21,4))
P(r'A $108^\circ$ arc has length $9\pi$ m. Find the radius.',r'15 m',arcL(108,15)==9)
P(r'An arc has length $7\pi$ cm in a circle of radius 12 cm. Find the angle.',r'$105^\circ$',arcL(105,12)==7)
M(r'The radius is 9 cm and the arc is $60^\circ$. Yusuf writes: \; $L=\frac{60}{360}\cdot\pi(9)^2$. \; What went wrong? Write the correct answer.',r'$\pi r^2$ is area. For a length, use $2\pi r$: $L=\frac16\cdot18\pi=3\pi$ cm',arcL(60,9)==3)
W(r'A bicycle wheel has diameter 66 cm. How many full turns does it make in 1 km? (1 km $=100{,}000$ cm)',r'$100{,}000\div66\pi\approx482.3$: 482 full turns',int(100000/(66*pi))==482 and rn(100000/(66*pi),'482.3'))
W(r'A running track has two straight sides of 85 m and a half circle of radius 36 m at each end. Find the distance around it, to two decimal places.',r'$170+72\pi\approx396.19$ m',rn(170+72*pi,'396.19'))
X(r'The radius is 14 in. Find the exact circumference.',r'$28\pi$ in',2*14==28)
X(r'The radius is 10 cm. Find the exact length of a $72^\circ$ arc.',r'$4\pi$ cm',arcL(72,10)==4)
X(r'A circle has circumference $18\pi$ m. Find the diameter.',r'18 m',Q(18,1)==18)

T('18-116',split=2)
R(r'Circle: $A=\pi r^2$. \; Sector: $A=\frac{n}{360}\cdot\pi r^2$. \; Ring: large circle minus small circle. \; Segment: sector minus triangle.')
F(r'A sector of radius 10 m has area $15\pi\text{ m}^2$. Find the central angle.',[
 (r'15\pi=\dfrac{n}{360}\cdot\blk\pi',r'$\pi(10)^2$'),
 (r'\dfrac{n}{360}=\dfrac{15}{100}=\dfrac{3}{\blk}',r'Divide by $100\pi$. Simplify.'),
 (r'n=360\cdot\dfrac{3}{20}=\blk^\circ',r'Multiply by 360.')],['100','20','54'])
secA(54,10)==15 or 1/0
P(r'The radius is 13 cm. Find the exact area of the circle.',r'$169\pi\text{ cm}^2$',13**2==169)
P(r'A circle has area $144\pi\text{ ft}^2$. Find the diameter.',r'24 ft',2*math.isqrt(144)==24)
P(Fg(r'Find the exact area of the sector.',sect(80,'9 cm')),r'$18\pi\text{ cm}^2$',secA(80,9)==18)
P(Fg(r'Find the exact area of the sector.',sect(300,'6 m')),r'$30\pi\text{ m}^2$',secA(300,6)==30)
P(Fg(r'Find the exact area of the shaded ring.',ring(7,4,'7 in','4 in')),r'$33\pi\text{ in}^2$',7**2-4**2==33)
P(Fg(r'Find the exact area of the shaded segment.',sect(90,'12 cm',seg=True)),r'$(36\pi-72)\text{ cm}^2$',secA(90,12)==36 and Q(12*12,2)==72)
P(r'The radius is 4 in. Find the exact area of a $135^\circ$ sector.',r'$6\pi\text{ in}^2$',secA(135,4)==6)
P(r'A $120^\circ$ sector has area $27\pi\text{ ft}^2$. Find the radius.',r'9 ft',secA(120,9)==27)
P(r'The diameter is 20 m. Find the area of the circle to two decimal places.',r'$100\pi\approx314.16\text{ m}^2$',rn(pi*10**2,'314.16'))
P(r'The radius is 6 cm. Find the exact area of the segment cut off by a $60^\circ$ arc. (The triangle is equilateral.)',r'$(6\pi-9\sqrt3)\text{ cm}^2$',secA(60,6)==6 and ok2(9*sqrt(3),.5*6*6*sin(rad(60))))
M(r'A ring has outer radius 8 m and inner radius 6 m. Lena writes: \; $A=\pi(8-6)^2=4\pi\text{ m}^2$. \; What went wrong? Write the correct answer.',r'Square each radius first. Then subtract: $64\pi-36\pi=28\pi\text{ m}^2$',8**2-6**2==28)
W(r'A lawn sprinkler sprays 15 m and turns through $120^\circ$. Find the area it waters, to two decimal places.',r'$75\pi\approx235.62\text{ m}^2$',secA(120,15)==75 and rn(75*pi,'235.62'))
W(r'One pizza is 12 in across. Two small pizzas are each 8 in across. They cost the same. Which gives more pizza?',r'the 12 in pizza: $36\pi$ is more than $2(16\pi)=32\pi$',6**2==36 and 2*4**2==32)
X(r'The radius is 5 in. Find the exact area of a $72^\circ$ sector.',r'$5\pi\text{ in}^2$',secA(72,5)==5)
X(r'A circle has diameter 18 cm. Find its exact area.',r'$81\pi\text{ cm}^2$',9**2==81)
X(r'A circle has area $49\pi\text{ m}^2$. Find the radius.',r'7 m',7**2==49)

def apo(n,s): return s/2/tan(pi/n)
T('18-117',split=2)
R(r'$A=\frac12aP$, where $a$ is the apothem and $P$ is the perimeter. \; Central angle: $\frac{360^\circ}{n}$. \; In a regular hexagon, the radius equals the side.')
F(r'Find the exact area of a regular hexagon with side 14 cm.',[
 (r'a^2+\blk^2=14^2',r'Half the side. The radius is 14.'),
 (r'a=\sqrt{147}=\blk\sqrt3',r'$196-49=147=49\cdot3$'),
 (r'P=6(14)=\blk',r'6 equal sides.'),
 (r'A=\tfrac12(7\sqrt3)(84)=\blk\sqrt3\text{ cm}^2',r'$A=\frac12aP$')],['7','7','84','294'])
(near(apo(6,14),7*sqrt(3)) and near(.5*apo(6,14)*84,294*sqrt(3))) or 1/0
P(r'Find the central angle of a regular polygon with 20 sides.',r'$18^\circ$',Q(360,20)==18)
P(r'A regular polygon has a $15^\circ$ central angle. How many sides does it have?',r'24',Q(360,15)==24)
P(Fg(r'Find the area of the regular pentagon.',rpoly(5,'6 cm','4.1 cm',1.6)),r'$61.5\text{ cm}^2$',near(.5*4.1*30,61.5) and rn(apo(5,6),'4.1'))
P(Fg(r'Find the area of the regular octagon.',rpoly(8,'5 m','6 m')),r'$120\text{ m}^2$',Q(6*40,2)==120 and rn(apo(8,5),'6'))
P(Fg(r'Find the exact area of the regular hexagon.',rpoly(6,'2 ft','$a$',rl='2 ft')),r'$a=\sqrt3$; $6\sqrt3\text{ ft}^2$',near(apo(6,2),sqrt(3)) and near(.5*apo(6,2)*12,6*sqrt(3)))
P(r'A regular decagon has area $30.8\text{ in}^2$ and perimeter 20 in. Find the apothem.',r'3.08 in',near(30.8*2/20,3.08) and rn(apo(10,2),'3.08'))
P(r'A regular octagon has area $77.28\text{ cm}^2$ and apothem 4.83 cm. Find the perimeter and the side.',r'32 cm; 4 cm',near(77.28*2/4.83,32) and rn(apo(8,4),'4.83'))
P(r'A regular hexagon has side 18 m. Find the exact apothem.',r'$9\sqrt3$ m',near(apo(6,18),9*sqrt(3)))
P(r'A square has apothem 7 cm. Find its perimeter and area.',r'56 cm; $196\text{ cm}^2$',4*14==56 and Q(7*56,2)==196==14**2)
P(r'An equilateral triangle has side 18 in. Find the exact apothem and area.',r'$3\sqrt3$ in; $81\sqrt3\text{ in}^2$',near(apo(3,18),3*sqrt(3)) and near(.5*apo(3,18)*54,81*sqrt(3)))
M(r'A regular hexagon has side 16 cm. Sofia writes: \; $A=\frac12(16)(96)=768\text{ cm}^2$. \; What went wrong? Write the correct answer.',r'16 is the radius, not the apothem. $a=8\sqrt3$, so $A=\frac12(8\sqrt3)(96)=384\sqrt3\text{ cm}^2$',near(apo(6,16),8*sqrt(3)) and near(.5*8*sqrt(3)*96,384*sqrt(3)))
W(r'A stop sign is a regular octagon. Its side is about 12.4 in and its apothem is 15 in. Find its area.',r'$P=99.2$; about $744\text{ in}^2$',near(.5*15*8*12.4,744) and rn(2*15*tan(pi/8),'12.4'))
W(r'A patio is a regular hexagon with side 3 m. Tile costs \$40 for each square meter. Find the area to two decimal places. How much does the tile cost, to the nearest dollar?',r'$\frac{27\sqrt3}{2}\approx23.38\text{ m}^2$; about \$935',rn(.5*apo(6,3)*18,'23.38') and round(40*23.38)==935==round(40*13.5*sqrt(3)))
X(r'Find the central angle of a regular octagon.',r'$45^\circ$',Q(360,8)==45)
X(r'A regular polygon has apothem 6 m and perimeter 42 m. Find the area.',r'$126\text{ m}^2$',Q(6*42,2)==126)
X(r'A regular hexagon has side 20 cm. Find the exact apothem.',r'$10\sqrt3$ cm',near(apo(6,20),10*sqrt(3)))

T('18-118',split=2)
R(r'$P=\dfrac{\text{part you want}}{\text{whole}}$. \; On a line or in time, compare lengths. In a region, compare areas.')
F(r'A patio is 12 ft by 9 ft. A round table with radius 3 ft stands on it. A raindrop falls at random on the patio. Find the exact probability that it hits the table.',[
 (r'\text{part}=\pi(3)^2=\blk\pi',r'Area of the circle.'),
 (r'\text{whole}=(12)(9)=\blk',r'Area of the patio.'),
 (r'P=\dfrac{9\pi}{108}=\dfrac{\pi}{\blk}\approx\blk',r'Simplify. Round to two decimal places.')],['9','108','12','0.26'])
(Q(108,9)==12 and rn(pi/12,'0.26')) or 1/0
P(Fg(r'A point is chosen at random on the segment. Find the probability that it is between 5 and 14.',nline([0,5,14,24],(5,14),.18)),r'$\dfrac38$',Q(14-5,24)==Q(3,8))
P(Fg(r'A point is chosen at random on $\overline{AD}$. Find the probability that it is on $\overline{BC}$.',nline([0,7,16,20],(7,16),.24,'ABCD')),r'$\dfrac{9}{20}$',Q(9,7+9+4)==Q(9,20))
P(Fg(r'A point is chosen at random in the large rectangle. Find the probability that it is in the shaded one.',Tk(r'\draw[semithick] (0,0) rectangle (2.6,2.34);\draw[semithick,fill=black!18] (.6,.9) rectangle (1.9,1.68);\node at (1.25,1.29) {$5\times3$};\node[below,inner sep=2.5pt] at (1.3,0) {10 ft};\node[right,inner sep=2.5pt] at (2.6,1.17) {9 ft};')),r'$\dfrac16$',Q(15,90)==Q(1,6))
P(Fg(r'A point is chosen at random in the square. Find the exact probability that it is in the circle.',Tk(r'\draw[semithick] (0,0) rectangle (2.4,2.4);\draw[semithick,fill=black!18] (1.2,1.2) circle[radius=.6];\draw[semithick] (1.2,1.2)--(1.8,1.2);\node[above,inner sep=1.5pt] at (1.46,1.2) {\footnotesize2 m};\node[below,inner sep=2.5pt] at (1.2,0) {8 m};\node[right,inner sep=2.5pt] at (2.4,1.2) {8 m};')),r'$\dfrac{\pi}{16}$',Q(2**2,8*8)==Q(1,16))
P(r'A bus comes every 25 minutes. Find the probability that you wait 10 minutes or less.',r'$\dfrac25$',Q(10,25)==Q(2,5))
P(r'A train comes every 16 minutes. Find the probability that you wait more than 14 minutes.',r'$\dfrac18$',Q(16-14,16)==Q(1,8))
P(r'A target has radius 15 cm. Its center circle has radius 5 cm. Find the probability that a random hit is in the center circle.',r'$\dfrac19$',Q(5**2,15**2)==Q(1,9))
P(r'A target has radius 5 in. Its center circle has radius 3 in. Find the probability that a random hit is \emph{outside} the center circle.',r'$\dfrac{16}{25}$',1-Q(9,25)==Q(16,25))
P(r'A regular octagon is cut into 8 equal triangles. Three are shaded. Find the probability that a random point is shaded.',r'$\dfrac38$',Q(3,8)==Q(3,8))
P(r'A square is drawn inside a circle of radius 1. Its corners are on the circle. Find the exact probability that a random point in the circle is in the square.',r'square $\frac12(2)(2)=2$, circle $\pi$; $\dfrac2\pi$',Q(2*2,2)==2)
M(r'A segment has a shaded part of 8 cm. The rest is 12 cm. Diego writes: \; $P(\text{shaded})=\frac{8}{12}=\frac23$. \; What went wrong? Write the correct answer.',r'The whole is $8+12=20$, not 12. $P=\frac{8}{20}=\frac25$',Q(8,8+12)==Q(2,5))
W(r'A radio station plays 9 minutes of ads in every hour. You turn it on at a random time. Find the probability that you hear music.',r'$\dfrac{51}{60}=\dfrac{17}{20}$',Q(60-9,60)==Q(17,20))
W(r'A field is 50 m by 40 m. It has a round pond with radius 10 m. A seed lands at random in the field. Find the probability that it does \emph{not} land in the pond, to two decimal places.',r'$1-\dfrac{100\pi}{2{,}000}\approx0.84$',rn(1-100*pi/2000,'0.84'))
X(r'A point is chosen on a 30 cm segment. Find $P$(it is on a given 12 cm part).',r'$\dfrac25$',Q(12,30)==Q(2,5))
X(r'A bus comes every 12 minutes. Find $P$(you wait 3 minutes or less).',r'$\dfrac14$',Q(3,12)==Q(1,4))
X(r'A circle of radius 1 m is in a 4 m by 5 m room. Find $P$(a random point is in it).',r'$\dfrac{\pi}{20}$',4*5==20)
