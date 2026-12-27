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

D=r'^\circ'
def ok2(v,u): return near(float(v),float(u))
def on(t,r=1,c=(0,0)): return (c[0]+r*cos(rad(t)),c[1]+r*sin(rad(t)))
def tang(r,d,w=4.8,h=2.3,rl='',tl='',dl=''):          # center O, tangent PT, OP = d
    a=deg(acos(r/d)); return fig('',{'O':(0,0),'P':(d,0),'T':on(a,r)},w,h,seg=['OT','TP','OP'],circ=(0,0,r),vert='OPT',vd={'O':200,'P':0,'T':a},right=['OTP'],dots='O',mid={k:v for k,v in {'OT':(rl,1,.55),'TP':(tl,1,.5),'OP':(dl,-1,.62)}.items() if v[0]})
def two(r,d,al='',bl='',w=4.8,h=2.6,**k):              # two tangents from P
    a=deg(acos(r/d)); return fig('',{'O':(0,0),'P':(d,0),'A':on(a,r),'B':on(-a,r)},w,h,circ=(0,0,r),vert='APB',vd={'P':0,'A':a,'B':-a},mid={k_:v for k_,v in {'AP':(al,1,.5),'BP':(bl,-1,.5)}.items() if v[0]},**({'seg':['AP','BP']}|k))
def crd(d,h,w=3.3,hh=3,rl='',dl='',cl=''):           # a chord, half length h, at distance d below the center
    r=math.hypot(d,h); return fig('',{'O':(0,0),'M':(0,-d),'A':(-h,-d),'B':(h,-d)},w,hh,seg=['AB','OM','OB'],circ=(0,0,r),vert='OAB',vd={'O':100},right=['OMB'],dots='O',mid={k:v for k,v in {'OB':(rl,1,.5),'OM':(dl,-1,.5),'AM':(cl,1,.55)}.items() if v[0]})
def isc(P_,seg,w=3.4,h=2.9,**k):                       # points on a circle: {'A':direction}
    return fig('',{c:(on(t) if t is not None else (0,0)) for c,t in P_.items()},w,h,seg=seg,circ=(0,0,1),vert=''.join(P_),**k)
def power(p1,p2,th,lab,mid,w=4.6,h=2.9):               # the circle through points at p1 on one line and p2 on another (angle th between them)
    c1=sum(p1)/2; c2=sum(p2)/2; cx,cy=c1,(c2-c1*cos(rad(th)))/sin(rad(th)); r=math.hypot(p1[0]-cx,cy)
    pts={'P':(0,0),lab[0]:(p1[0],0),lab[1]:(p1[1],0),lab[2]:on(th,p2[0]),lab[3]:on(th,p2[1])}
    for c in lab: assert near(math.hypot(pts[c][0]-cx,pts[c][1]-cy),r,1e-6)
    ins=p1[0]<0; m={}
    if ins: m={'P'+lab[0]:(mid[0],-1,.5),'P'+lab[1]:(mid[1],-1,.5),'P'+lab[2]:(mid[2],-1,.5),'P'+lab[3]:(mid[3],1,.5)}
    else: m={'P'+lab[0]:(mid[0],-1,.5),lab[0]+lab[1]:(mid[1],1,.6),'P'+lab[2]:(mid[2],1,.5)}|({lab[2]+lab[3]:(mid[3],-1,.5)} if lab[2]!=lab[3] else {})
    sg=[lab[0]+lab[1],lab[2]+lab[3]] if ins else ['P'+lab[1],'P'+lab[3]]
    return fig('',pts,w,h,seg=sg,circ=(cx,cy,r),mid=m,vert='' if ins else 'P',vd={'P':200})

T('17-105',split=2)
R(r'A tangent is perpendicular to the radius at the point where it touches. So $r^2+t^2=d^2$, and $d$ (point to center) is the hypotenuse. \; Two tangent segments from the same point are congruent.')
F(r'$PT$ is tangent to circle $O$. The radius is 7. $P$ is 18 units from the nearest point of the circle. Find $PT$.',[
 (r'OP=7+18=\blk',r'Radius plus the distance to the circle.'),
 (r'7^2+t^2=\blk^2',r'$OP$ is the hypotenuse.'),
 (r't^2=625-49=\blk',r'Subtract.'),
 (r'PT=\blk',r'Square root.')],['25','25','576','24'])
P(Fg(r'$PT$ is tangent. Find $t$.',tang(15,39,rl='$15$',tl='$t$',dl='$39$')),r'36',15**2+36**2==39**2)
P(Fg(r'$PT$ is tangent. Find $d$.',tang(8,10,rl='$8$',tl='$6$',dl='$d$',h=2.5)),r'10',8**2+6**2==10**2)
P(Fg(r'$PA$ and $PB$ are tangent. Find $x$ and $PA$.',two(15,math.hypot(15,29),'$5x-6$','$2x+15$',h=2.4)),r'$x=7$; $PA=29$',solve(5*x-6-2*x-15,x)==[7] and 5*7-6==29)
_in=(lambda s,a,b,c:sqrt(a*b*c/s))(5+7+9,5,7,9)
def _incircle(a,b,c,la,lb,lc,w=4.4,h=3):   # tangent lengths a, b, c from A, B, C
    AB,BC,CA=a+b,b+c,c+a; Cx=(AB**2+CA**2-BC**2)/(2*AB); Cy=sqrt(CA**2-Cx**2); r=sqrt(a*b*c/(a+b+c)); A,B,C=(0,0),(AB,0),(Cx,Cy)
    t=lambda p,q,k:(p[0]+k*(q[0]-p[0])/math.dist(p,q),p[1]+k*(q[1]-p[1])/math.dist(p,q))
    return fig('',{'A':A,'B':B,'C':C,'X':t(A,B,a),'Y':t(B,C,b),'Z':t(C,A,c)},w,h,seg=['AB','BC','CA'],circ=(a,r,r),vert='ABCXYZ',vd={'X':-90,'Y':math.degrees(math.atan2(AB-Cx,Cy)) ,'Z':180-math.degrees(math.atan2(Cx,Cy))},dots='XYZ',mid={'AX':(la,-1,.5),'BY':(lb,-1,.5),'CZ':(lc,-1,.5)})
P(Fg(r'The circle touches all three sides. Find the three sides and the perimeter.',_incircle(5,7,9,'$5$','$7$','$9$')),r'$AB=12$, $BC=16$, $CA=14$; perimeter 42',(5+7,7+9,9+5)==(12,16,14) and 2*(5+7+9)==42)
P(r'$PT$ is tangent. $PT=30$ and $OP=34$. Find $r$.',r'16',34**2-30**2==16**2)
P(r'$PT$ is tangent. $r=5$ and $OP=15$. Find the exact length of $PT$.',r'$10\sqrt2$',ok2(10*sqrt(2),sqrt(15**2-5**2)))
P(r'$r=9$, $QT=12$ and $OQ=16$. Is $QT$ tangent?',r'no ($225\neq256$)',9**2+12**2==225 and 16**2==256)
P(r'$r=18$, $QT=24$ and $OQ=30$. Is $QT$ tangent?',r'yes ($900=900$)',18**2+24**2==900==30**2)
P(r'$PA$ and $PB$ are tangent. $m\angle P=42^\circ$. Find $m\angle AOB$.',r'$138^\circ$',360-90-90-42==138)
P(r'A circle touches the three sides of $\triangle ABC$. The perimeter is 40. The tangent lengths from $A$ and $B$ are 6 and 5. Find the tangent length from $C$.',r'9',Q(40,2)-6-5==9)
M(r'The radius is 8. $P$ is 9 units from the nearest point of the circle. Kofi writes: \; $8^2+t^2=9^2$. \; What went wrong? Find $PT$.',r'$OP$ goes to the center: $8+9=17$. $8^2+t^2=17^2$, so $PT=15$.',(8+9)**2-8**2==15**2)
W(r'The space station is about 400 km above Earth. Earth has radius about 6,370 km. How far away is the horizon, to the nearest ten kilometers?',r'$\sqrt{6770^2-6370^2}\approx2{,}290$ km',round(sqrt(6770**2-6370**2),-1)==2290)
W(r'A tight string starts 25 cm from the center of a wheel. It touches the wheel 24 cm from its start. What is the radius of the wheel?',r'7 cm',25**2-24**2==7**2)
X(r'$PT$ is tangent to circle $O$. $r=11$ and $OP=61$. Find $PT$.',r'60',61**2-11**2==60**2)
X(r'$PA$ and $PB$ are tangent. $PA=2x+5$, $PB=4x-9$. Find $x$.',r'$x=7$',solve(2*x+5-4*x+9,x)==[7])
X(r'$PA$ and $PB$ are tangent to circle $O$. $m\angle AOB=125^\circ$. Find $m\angle P$.',r'$55^\circ$',180-125==55)

T('17-106',split=2)
R(r'A minor arc equals its central angle. \; Major arc $=360^\circ-$ minor arc. \; All the arcs of a circle add to $360^\circ$. \; A diameter makes two arcs of $180^\circ$.')
F(r'Three arcs of a circle are in the ratio $4:5:9$. Find each arc.',[
 (r'4x+5x+9x=360',r'The arcs add to $360^\circ$.'),
 (r'\blk x=360,\quad x=\blk',r'Combine. Then divide.'),
 (r'4(20)=\blk,\quad 5(20)=\blk,\quad 9(20)=\blk',r'Check: the three arcs add to 360.')],['18','20','80','100','180'])
(360/18==20) or 1/0
P(Fg(r'Find minor arc $AB$ and the major arc.',isc({'O':None,'A':10,'B':74},['OA','OB'],ang={'AOB':'$64'+D+'$'},vd={'O':220},dots='O',h=2.7)),r'$64^\circ$; $296^\circ$',360-64==296)
P(Fg(r'Find the missing arc.',isc({'A':90,'B':205,'C':310},[],dots='ABC',arc={147:'$115'+D+'$',257:'$105'+D+'$',20:'$x$'},h=2.7)),r'$140^\circ$',360-115-105==140)
P(Fg(r'$AC$ is a diameter. Find $m\angle BOC$ and arc $BC$.',isc({'O':None,'A':180,'C':0,'B':123},['AC','OB'],ang={'AOB':'$57'+D+'$'},vd={'O':-90},dots='O',h=2.7)),r'$123^\circ$; $123^\circ$',180-57==123)
P(Fg(r'Two diameters meet at a $37^\circ$ angle. Find all four arcs.',isc({'A':0,'B':37,'C':180,'D':217,'O':None},['AC','BD'],ang={'AOB':'$37'+D+'$'},vd={'O':110},r=.6,h=2.7)),r'$37^\circ$, $143^\circ$, $37^\circ$, $143^\circ$',180-37==143 and 2*(37+143)==360)
P(r'A major arc is $247^\circ$. Find the central angle of the minor arc.',r'$113^\circ$',360-247==113)
P(r'Arc $AB=83^\circ$ and arc $BC=38^\circ$. $B$ is between $A$ and $C$. Find arc $ABC$.',r'$121^\circ$',83+38==121)
P(r'Four arcs make a circle. Three of them are $90^\circ$, $45^\circ$ and $130^\circ$. Find the fourth.',r'$95^\circ$',360-90-45-130==95)
P(r'Three arcs of a circle are in the ratio $1:3:5$. Find each arc.',r'$40^\circ$, $120^\circ$, $200^\circ$',[Q(360,9)*k for k in (1,3,5)]==[40,120,200])
P(r'The arcs of a circle are $(2x)^\circ$, $(x+30)^\circ$ and $(3x+60)^\circ$. Find $x$ and each arc.',r'$x=45$; $90^\circ$, $75^\circ$, $195^\circ$',solve(6*x+90-360,x)==[45] and (2*45,45+30,3*45+60)==(90,75,195))
P(r'$AC$ is a diameter. $m\angle AOB=(3x+12)^\circ$ and $m\angle BOC=(5x-8)^\circ$. Find both angles.',r'$78^\circ$ and $102^\circ$',solve(8*x+4-180,x)==[22] and (3*22+12,5*22-8)==(78,102))
M(r'Arc $AB=150^\circ$ and arc $BC=130^\circ$. $B$ is between $A$ and $C$. Anna writes: \; minor arc $AC=150^\circ+130^\circ=280^\circ$. \; What went wrong? Write the correct answer.',r'$280^\circ$ is more than half the circle, so it is the major arc $ABC$. Minor arc $AC=360^\circ-280^\circ=80^\circ$',360-150-130==80)
W(r"A clock shows 8 o'clock. Find the minor arc between the two hands.",r'$4(30^\circ)=120^\circ$',(12-8)*Q(360,12)==120)
W(r'In a circle graph, 35 percent of the students walk to school. Find the central angle of that part.',r'$0.35(360^\circ)=126^\circ$',Q(35,100)*360==126)
X(r'Minor arc $AB=98^\circ$. Find the major arc.',r'$262^\circ$',360-98==262)
X(r'Three arcs make a circle: $110^\circ$, $95^\circ$ and $x^\circ$. Find $x$.',r'155',360-110-95==155)
X(r'A circle is cut into 9 equal arcs. Find each arc.',r'$40^\circ$',360/9==40)

T('17-107',split=2)
R(r'The perpendicular from the center cuts a chord in half: \; $d^2+(\text{half chord})^2=r^2$. \; Chords the same distance from the center are congruent. The longer chord is closer to the center.')
F(r'The radius is 26. A chord is 10 units from the center. Find the chord.',[
 (r'10^2+h^2=\blk^2',r'$h$ is half the chord. The radius is the hypotenuse.'),
 (r'h^2=676-\blk=\blk',r'Subtract.'),
 (r'h=\blk',r'Square root.'),
 (r'2h=\blk',r'Double it: the whole chord.')],['26','100','576','24','48'])
10**2+24**2==26**2 or 1/0
P(Fg(r'Find the radius $r$.',crd(16,12,rl='$r$',dl='$16$',cl='$12$')),r'20',16**2+12**2==20**2)
P(r'A chord of length 40 is 21 units from the center. Find the radius.',r'29',21**2+20**2==29**2)
P(Fg(r'Find the distance $d$.',crd(12,9,rl='$15$',dl='$d$',cl='$9$')),r'12',15**2-9**2==12**2)
P(r'The radius is 34. A chord is 60 units long. How far is it from the center?',r'16',34**2-30**2==16**2)
P(r'The radius is 17. A chord is 8 units from the center. Find the chord.',r'30',2*math.isqrt(17**2-8**2)==30)
P(r'The radius is 7. A chord is 3 units from the center. Find the exact length of the chord.',r'$4\sqrt{10}$',ok2(4*sqrt(10),2*sqrt(7**2-3**2)))
P(r'$AB$ and $CD$ are the same distance from the center. $AB=7x-4$ and $CD=3x+16$. Find $x$ and $AB$.',r'$x=5$; $AB=31$',solve(7*x-4-3*x-16,x)==[5] and 7*5-4==31)
P(r'$AB=CD$. Their distances from the center are $4y-5$ and $2y+7$. Find $y$ and the distance.',r'$y=6$; 19',solve(4*y-5-2*y-7,y)==[6] and 4*6-5==19)
P(r'A diameter is perpendicular to chord $AB$ at $M$. $AM=2x+1$ and $MB=x+6$. Find $x$ and $AB$.',r'$x=5$; $AB=22$',solve(2*x+1-x-6,x)==[5] and 2*(2*5+1)==22)
P(r'The radius is 25. One chord is 30 and another is 48. Which is closer to the center? By how much?',r'chord 48, by 13 units',math.isqrt(25**2-15**2)-math.isqrt(25**2-24**2)==13)
M(r'The radius is 20. A chord is 12 units from the center. Rosa writes: \; $h^2=20^2-12^2=256$, so the chord is 16. \; What went wrong? Write the correct answer.',r'16 is half the chord. The chord is $2(16)=32$.',2*math.isqrt(20**2-12**2)==32)
W(Fr(r'A pipe has radius 25 cm. The water in it is less than half full, and its surface is 40 cm wide. How far is the surface below the center? How deep is the water?',crd(15,20,2.1,2.1,rl='$25$',cl='$20$'),.6),r'$\sqrt{25^2-20^2}=15$ cm; $25-15=10$ cm deep',25**2-20**2==15**2 and 25-15==10)
W(r'A round window has radius 37 cm. A straight bar goes across it, 12 cm above the center. How long is the bar?',r'70 cm',2*math.isqrt(37**2-12**2)==70 and 35**2+12**2==37**2)
X(r'The radius is 30. A chord is 18 units from the center. Find the chord.',r'48',2*math.isqrt(30**2-18**2)==48)
X(r'A chord of length 14 is 24 units from the center. Find the radius.',r'25',24**2+7**2==25**2)
X(r'The radius of a circle is 11 cm. What is its longest chord?',r'22 cm',2*11==22)

def quad(a,b,arcAB=70):   # an inscribed quadrilateral with angle A = a and angle B = b
    BD=2*a; AC=2*b; BC=BD-0; # arc BCD = 2a, arc CDA = 2b
    DA=360-BD-arcAB; CD=AC-DA; BC=BD-CD; assert min(DA,CD,BC)>0
    A=225; B=A+arcAB; C=B+BC; D_=C+CD; return {'A':A,'B':B,'C':C,'D':D_}
T('17-108',split=2)
R(r'An inscribed angle is \textbf{half} its arc. The arc is 2 times the angle. \; Same arc, equal inscribed angles. \; An angle in a semicircle is $90^\circ$. \; Opposite angles of an inscribed quadrilateral add to $180^\circ$.')
F(r'$ABCD$ is inscribed in a circle. $m\angle A=(5x+4)^\circ$ and $m\angle C=(3x+16)^\circ$. Find both angles.',[
 (r'(5x+4)+(3x+16)=\blk',r'$A$ and $C$ are opposite.'),
 (r'8x+20=180,\quad x=\blk',r'Subtract 20. Divide by 8.'),
 (r'm\angle A=5(20)+4=\blk^\circ',r'Substitute.'),
 (r'm\angle C=3(20)+16=\blk^\circ',r'Check: the angles add to $180^\circ$.')],['180','20','104','76'])
(solve(8*x+20-180,x)==[20] and 104+76==180) or 1/0
P(Fg(r'Find $m\angle ABC$.',isc({'A':221,'C':319,'B':100},['AB','BC'],ang={'ABC':'$?$'},arc={270:'$98'+D+'$'})),r'$49^\circ$',Q(98,2)==49)
P(Fg(r'Find arc $AC$.',isc({'A':10,'C':84,'B':215},['AB','BC'],ang={'ABC':'$37'+D+'$'},arc={47:'$?$'},r=.6)),r'$74^\circ$',2*37==74)
P(Fg(r'$AB$ is a diameter. Find $m\angle C$ and $m\angle B$.',isc({'O':None,'A':180,'B':0,'C':66},['AB','BC','AC'],ang={'BAC':'$33'+D+'$'},vd={'O':-90},dots='O',r=.6)),r'$90^\circ$; $57^\circ$',Q(180,2)==90 and 180-90-33==57)
P(Fg(r'$ABCD$ is inscribed. Find $m\angle C$ and $m\angle D$.',isc(quad(82,110),['AB','BC','CD','DA'],ang={'DAB':'$82'+D+'$','ABC':'$110'+D+'$'},r=.3)),r'$98^\circ$; $70^\circ$',180-82==98 and 180-110==70)
P(r'A central angle and an inscribed angle intercept the same arc. The central angle is $126^\circ$. Find the inscribed angle.',r'$63^\circ$',Q(126,2)==63)
P(r'Inscribed angles $\angle ACB$ and $\angle ADB$ intercept the same arc $AB$. $m\angle ACB=41^\circ$. Find $m\angle ADB$ and arc $AB$.',r'$41^\circ$; $82^\circ$',2*41==82)
P(r'Inscribed $\angle ABC=(3x+2)^\circ$ intercepts an arc of $(7x-9)^\circ$. Find $x$ and the angle.',r'$x=13$; $41^\circ$',solve(2*(3*x+2)-7*x+9,x)==[13] and 3*13+2==41)
P(r'$AB$ is a diameter and $C$ is on the circle. $AC=10$ and $BC=24$. Find the radius.',r'13',10**2+24**2==(2*13)**2)
P(r'$AB$ is a diameter and $C$ is on the circle. $m\angle A=(4x)^\circ$ and $m\angle B=(x+15)^\circ$. Find both angles.',r'$60^\circ$ and $30^\circ$',solve(5*x+15-90,x)==[15] and (4*15,15+15)==(60,30))
P(r'The angles of $ABCD$, in order, are $102^\circ$, $65^\circ$, $88^\circ$ and $105^\circ$. Can it be inscribed in a circle?',r'no; $102^\circ+88^\circ=190^\circ$, not $180^\circ$',102+88==190 and 102+65+88+105==360)
M(r'$ABCD$ is inscribed in a circle. $m\angle A=75^\circ$. Tariq writes: \; ``Opposite angles are equal, so $m\angle C=75^\circ$.\textquotedblright{} \; What went wrong? Write the correct answer.',r'Opposite angles are equal in a parallelogram. In an inscribed quadrilateral they add to $180^\circ$: $m\angle C=105^\circ$',180-75==105)
W(r'A theater has a row of seats on a circle. The two ends of the stage are on the same circle. From one seat, the stage fills a $28^\circ$ angle. What angle does it fill from the other seats? What is the arc of the stage?',r'$28^\circ$ (same arc); $56^\circ$',2*28==56)
W(r'A beam with a rectangular end is cut from a round log of radius 25 cm. The four corners touch the circle. The beam is 14 cm thick. How wide is it?',r'The diagonal is a diameter, 50 cm. $\sqrt{50^2-14^2}=48$ cm',(2*25)**2-14**2==48**2)
X(r'An inscribed angle intercepts an $88^\circ$ arc. Find the angle.',r'$44^\circ$',Q(88,2)==44)
X(r'$ABCD$ is inscribed in a circle. $m\angle A=67^\circ$. Find $m\angle C$.',r'$113^\circ$',180-67==113)
X(r'$AB$ is a diameter and $C$ is on the circle. $m\angle A=25^\circ$. Find $m\angle B$.',r'$65^\circ$',90-25==65)

def cross(p,q,r_,s_):   # where chord pq meets chord rs (directions on the unit circle)
    a,b,c,d=on(p),on(q),on(r_),on(s_); u=(b[0]-a[0],b[1]-a[1]); v=(d[0]-c[0],d[1]-c[1]); k=((c[0]-a[0])*v[1]-(c[1]-a[1])*v[0])/(u[0]*v[1]-u[1]*v[0]); return (a[0]+k*u[0],a[1]+k*u[1])
def angle(p,v,q): return deg(math.acos(sum((p[i]-v[i])*(q[i]-v[i]) for i in(0,1))/math.dist(p,v)/math.dist(q,v)))
def cf(P_,seg,w=3.4,h=2.9,**k): return fig('',{c:(on(t) if not isinstance(t,tuple) else t) for c,t in P_.items()},w,h,seg=seg,circ=(0,0,1),**k)
T('17-109',split=2)
R(r'Look at the vertex. \; \textbf{On} the circle: $\frac12(\text{arc})$. \; \textbf{Inside:} $\frac12(\text{arc}+\text{arc})$. \; \textbf{Outside:} $\frac12(\text{large arc}-\text{small arc})$.')
F(r'Two chords cross at a $64^\circ$ angle. One arc is $70^\circ$. Find the opposite arc $x$ and the other angle.',[
 (r'\tfrac12(70+x)=\blk',r'Inside: add the arcs, then take half.'),
 (r'70+x=\blk',r'Multiply by 2.'),
 (r'x=\blk^\circ',r'Subtract 70.'),
 (r'180^\circ-64^\circ=\blk^\circ',r'The angle next to it.')],['64','128','58','116'])
Q(70+58,2)==64 or 1/0
_T=on(270); 
assert near(angle((1,-1),_T,on(270+124)),62)
P(Fg(r'Find the angle between the tangent and the chord.',cf({'T':270,'B':270+124,'L':(-1.2,-1),'M':(1.4,-1)},['LM','TB'],vert='TB',ang={'MTB':'$?$'},arc={332:'$124'+D+'$'})),r'$62^\circ$',Q(124,2)==62)
_V=cross(0,190,90,236); assert near(angle(on(0),_V,on(90)),68)
P(Fg(r'Find the angle.',cf({'A':0,'B':190,'C':90,'E':236,'V':_V},['AB','CE'],ang={'AVC':'$?$'},arc={45:'$90'+D+'$',213:'$46'+D+'$'})),r'$68^\circ$',Q(90+46,2)==68)
_V=cross(120,22,240,338); assert near(angle(on(120),_V,on(240)),38)
P(Fg(r'Two secants meet at $P$. Find $m\angle P$.',cf({'A':120,'B':22,'C':240,'E':338,'P':_V},['AP','CP'],w=5,h=2.6,vert='P',vd={'P':0},ang={'APC':'$?$'},arc={180:'$120'+D+'$',0:'-$44'+D+'$'},r=.6)),r'$38^\circ$',Q(120-44,2)==38)
_V=(1/cos(rad(62)),0); assert near(angle(on(62),_V,on(-62)),56)
P(Fg(r'Two tangents meet at $P$. Find $m\angle P$.',cf({'A':62,'B':-62,'P':_V},['AP','BP'],w=5,h=2.6,vert='P',vd={'P':0},ang={'APB':'$?$'},arc={0:'-$124'+D+'$'},dots='AB')),r'$56^\circ$',Q(360-124-124,2)==56)
P(r'A tangent and a chord make an $81^\circ$ angle. Find the intercepted arc.',r'$162^\circ$',2*81==162)
P(r'Two chords cross. One pair of opposite arcs is $51^\circ$ and $75^\circ$. Find both angles formed.',r'$63^\circ$ and $117^\circ$',Q(51+75,2)==63 and 180-63==117)
P(r'Two chords cross at a $70^\circ$ angle. The arcs are $(3x)^\circ$ and $(x+20)^\circ$. Find both arcs.',r'$90^\circ$ and $50^\circ$',solve((3*x+x+20)/2-70,x)==[30] and (3*30,30+20)==(90,50))
P(r'A tangent and a secant meet outside a circle. The arcs are $160^\circ$ and $62^\circ$. Find the angle.',r'$49^\circ$',Q(160-62,2)==49)
P(r'Two secants make a $30^\circ$ angle outside a circle. The small arc is $35^\circ$. Find the large arc.',r'$95^\circ$',solve((x-35)/2-30,x)==[95])
P(r'Two tangents meet at a $48^\circ$ angle. Find the small arc.',r'$132^\circ$',solve((360-x-x)/2-48,x)==[132])
M(r'Two chords cross inside a circle. The arcs are $110^\circ$ and $50^\circ$. Elif writes: \; $\frac12(110^\circ-50^\circ)=30^\circ$. \; What went wrong? Write the correct answer.',r'Subtract only when the vertex is \emph{outside}. Inside, add: $\frac12(110^\circ+50^\circ)=80^\circ$',Q(110+50,2)==80)
W(r'From a satellite high above the Earth, two lines that touch the Earth meet at a $17^\circ$ angle. How many degrees of arc can the satellite see?',r'$180^\circ-17^\circ=163^\circ$',solve((360-x-x)/2-17,x)==[163])
W(r'Two straight paths cross inside a round park. Two opposite arcs between them are $75^\circ$ and $65^\circ$. At what angle do the paths cross?',r'$70^\circ$',Q(75+65,2)==70)
X(r'A tangent and a chord intercept a $96^\circ$ arc. Find the angle.',r'$48^\circ$',Q(96,2)==48)
X(r'Two chords cross. The opposite arcs are $72^\circ$ and $58^\circ$. Find the angle.',r'$65^\circ$',Q(72+58,2)==65)
X(r'Two secants meet outside a circle. The arcs are $140^\circ$ and $60^\circ$. Find the angle.',r'$40^\circ$',Q(140-60,2)==40)

T('17-110',split=2)
R(r'\textbf{Two chords:} part $\times$ part $=$ part $\times$ part. \; \textbf{Two secants:} whole $\times$ outside $=$ whole $\times$ outside. \; \textbf{Tangent and secant:} $(\text{tangent})^2=$ whole $\times$ outside. \; Whole $=$ outside $+$ inside.')
F(r'Two secants start at $P$. One has outside part 5 and inside part 11. The other has outside part 4 and inside part $x$. Find $x$.',[
 (r'5(\blk)=4(4+x)',r'Outside $\times$ whole. The whole is $5+11$.'),
 (r'\blk=16+4x',r'Multiply out.'),
 (r'\blk=4x',r'Subtract 16.'),
 (r'x=\blk',r'Divide by 4.')],['16','80','64','16'])
solve(5*16-4*(4+x),x)==[16] or 1/0
P(Fg(r'Find $x$.',power((-5,12),(-6,10),75,'ABCD',['$5$','$12$','$6$','$x$'])),r'10',Q(5*12,6)==10)
P(Fg(r'Find $x$.',power((-7,8),(-4,14),70,'ABCD',['$7$','$x$','$4$','$14$'])),r'8',Q(4*14,7)==8)
P(Fg(r'Find $x$.',power((6,18),(9,12),38,'ABCD',['$6$','$12$','$9$','$x$'],5,2.9)),r'3',Q(6*18,9)-9==3)
P(Fg(r'$PT$ is tangent. Find $t$.',power((9,16),(12,12),48,'ABTT',['$9$','$7$','$t$',''],5,2.9)),r'12',9*(9+7)==12**2)
P(r'Two chords cross. The parts are $x$ and $x$ on one, 3 and 27 on the other. Find $x$.',r'9',3*27==9**2)
P(r'Two secants start at $P$. One has outside 4 and inside 11. The other has outside 5 and inside $x$. Find $x$.',r'7',Q(4*15,5)-5==7)
P(r'Two secants start at $P$. The outside parts are 4 and 6. The whole lengths are 21 and $w$. Find $w$.',r'14',Q(4*21,6)==14)
P(r'A tangent is 14. The outside part of a secant from the same point is 7. Find the inside part.',r'21',Q(14**2,7)-7==21)
P(r'A tangent is 20. The outside part of a secant from the same point is 16. Find the whole secant and the inside part.',r'25; 9',Q(20**2,16)==25 and 25-16==9)
P(r'The outside part of a secant is 4 and the inside part is 6. Find the exact length of the tangent from the same point.',r'$2\sqrt{10}$',ok2(2*sqrt(10),sqrt(4*10)))
M(r'A tangent is $x$. The secant from the same point has outside part 4 and inside part 5. Bao writes: \; $x^2=4\cdot5=20$. \; What went wrong? Write the correct answer.',r'Use the whole secant, not the inside part: $x^2=4(4+5)=36$, so $x=6$.',4*(4+5)==6**2)
W(r'The arch of a bridge is part of a circle. It is 40 m wide at the bottom and 8 m high in the middle. Find the diameter of the circle.',r'$20\cdot20=8x$, $x=50$; diameter $8+50=58$ m',Q(20*20,8)+8==58)
W(r'A piece of an old round bowl has a straight edge of 16 cm. The piece is 4 cm tall in the middle. How wide was the bowl?',r'$8\cdot8=4x$, $x=16$; diameter $4+16=20$ cm',Q(8*8,4)+4==20)
X(r'Two chords cross. Parts: 4 and 9 on one, 6 and $x$ on the other. Find $x$.',r'6',Q(4*9,6)==6)
X(r'A secant has outside part 2 and inside part 16. Find the tangent from the same point.',r'6',2*18==6**2)
X(r'Two secants from $P$: outside 3 and 4, whole 16 and $w$. Find $w$.',r'12',Q(3*16,4)==12)

def cen(D_,E_,F_): h,k=-Q(D_,2),-Q(E_,2); return (h,k,h*h+k*k-F_)   # x^2+y^2+Dx+Ey+F=0
T('17-111',split=3)
R(r'$(x-h)^2+(y-k)^2=r^2$: \; center $(h,k)$, radius $r$. The right side is $r^2$. The signs in the parentheses change. \; The tangent at a point is perpendicular to the radius.')
F(r'Find the center and radius of $x^2+y^2+6x-10y+18=0$.',[
 (r'(x^2+6x)+(y^2-10y)=-18',r'Group. Move the number.'),
 (r'(x^2+6x+\blk)+(y^2-10y+\blk)=-18+34',r'Add the square of half of 6 and of half of $-10$.'),
 (r'(x+3)^2+(y-5)^2=\blk',r'Factor and add.'),
 (r'\text{center }(\blk,\ \blk),\quad r=\blk',r'Change the signs. Take the square root.')],['9','25','16','$-3$','5','4'])
cen(6,-10,18)==(-3,5,16) or 1/0
P(r'Write the equation: center $(0,0)$, radius 7.',r'$x^2+y^2=49$',7**2==49)
P(r'Write the equation: center $(-5,2)$, radius 8.',r'$(x+5)^2+(y-2)^2=64$',cen(10,-4,25+4-64)==(-5,2,64))
P(r'Write the equation: center $(2,1)$, passes through $(8,9)$.',r'$(x-2)^2+(y-1)^2=100$',(8-2)**2+(9-1)**2==100)
P(r'A diameter has endpoints $(-1,4)$ and $(7,-2)$. Write the equation of the circle.',r'$(x-3)^2+(y-1)^2=25$',(Q(-1+7,2),Q(4-2,2))==(3,1) and (7-3)**2+(-2-1)**2==25)
P(Fg(r'Write the equation of the circle.',cgrid(-4,6,-6,4,.44,'',{'~':(1,-1)},extra=r'\draw[thick] (1,-1) circle[radius=4];',vd={'~':0})),r'$(x-1)^2+(y+1)^2=16$',(5-1)**2+(-1+1)**2==16)
P(Fg(r'Graph $(x+2)^2+(y-1)^2=9$. Give the center and the radius.',cgrid(-6,4,-4,6,.44)),r'center $(-2,1)$, $r=3$; the graph goes through $(1,1)$, $(-5,1)$, $(-2,4)$, $(-2,-2)$',all((a+2)**2+(b-1)**2==9 for a,b in [(1,1),(-5,1),(-2,4),(-2,-2)]))
P(r'Find the center and radius: \; $(x-4)^2+y^2=18$',r'$(4,0)$; $r=3\sqrt2$',ok2(3*sqrt(2),sqrt(18)))
P(r'Find the center and radius: \; $x^2+y^2-4x+12y+15=0$',r'$(2,-6)$; $r=5$',cen(-4,12,15)==(2,-6,25))
P(r'Is $(4,-1)$ on, inside, or outside the circle $(x-1)^2+(y+3)^2=13$?',r'on ($9+4=13$)',(4-1)**2+(-1+3)**2==13)
P(r'Write the equation of the tangent to $x^2+y^2=13$ at $(2,3)$.',r'$y-3=-\frac23(x-2)$',2**2+3**2==13 and Q(3,2)*Q(-2,3)==-1)
M(r'The center is $(-4,1)$ and the radius is 6. Lucia writes: \; $(x-4)^2+(y+1)^2=6$. \; What went wrong? Write the correct answer.',r'The signs must change and the right side is $r^2$: $(x+4)^2+(y-1)^2=36$',cen(8,-2,16+1-36)==(-4,1,36))
W(r'A station at $(2,1)$ finds that an earthquake started 10 km away. One unit is 1 km. Could it start at $(8,9)$? Could it start at $(10,5)$?',r'$(8,9)$: yes, $36+64=100$. $(10,5)$: no, $64+16=80$.',(8-2)**2+(9-1)**2==100 and (10-2)**2+(5-1)**2==80)
W(r'A router at $(4,3)$ reaches 15 m. One unit is 1 m. Write the equation of the edge of its area. Does it reach a desk at $(13,14)$?',r'$(x-4)^2+(y-3)^2=225$; yes, $81+121=202<225$',(13-4)**2+(14-3)**2==202<15**2)
X(r'Find the center and radius: $(x-3)^2+(y+8)^2=25$.',r'$(3,-8)$; $r=5$',cen(-6,16,9+64-25)==(3,-8,25))
X(r'Write the equation of the circle with center $(0,6)$ and radius 2.',r'$x^2+(y-6)^2=4$',cen(0,-12,36-4)==(0,6,4))
X(r'Is $(7,1)$ on the circle $x^2+y^2=50$?',r'yes',7**2+1==50)
