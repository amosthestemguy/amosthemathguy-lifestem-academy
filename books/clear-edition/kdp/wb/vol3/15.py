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

def polyA(angs,L):   # corners of a polygon with these interior angles, in order; L = all side lengths but the last two
    d=0; dirs=[0]
    for a in angs[1:]: d+=180-a; dirs.append(d)
    p=[(0,0)]
    for l,t in zip(L,dirs): p.append((p[-1][0]+l*cos(rad(t)),p[-1][1]+l*sin(rad(t))))
    t1,t2=rad(dirs[-2]),rad(dirs[-1]); X,Y=-p[-1][0],-p[-1][1]; D_=cos(t1)*sin(t2)-cos(t2)*sin(t1); l=(X*sin(t2)-Y*cos(t2))/D_
    p.append((p[-1][0]+l*cos(t1),p[-1][1]+l*sin(t1))); return dict(zip('ABCDEFGH',p))
def pg(a,b,t): return {'A':(0,0),'B':(a,0),'C':(a+b*cos(rad(t)),b*sin(rad(t))),'D':(b*cos(rad(t)),b*sin(rad(t)))}
def withE(p,k=.5): p=dict(p); p['E']=(p['A'][0]+k*(p['C'][0]-p['A'][0]),p['A'][1]+k*(p['C'][1]-p['A'][1])); return p
D=r'^\circ'
def ok2(v,u): return near(float(v),float(u))
def dv(p,q): return (Q(q[0])-p[0],Q(q[1])-p[1])
def par2(u,v): return u[0]*v[1]-u[1]*v[0]==0
def nm(a,b,c,d):   # the most specific name of a quadrilateral, from its corners
    s=[dv(a,b),dv(b,c),dv(c,d),dv(d,a)]; q=[u[0]**2+u[1]**2 for u in s]; p1,p2=par2(s[0],s[2]),par2(s[1],s[3]); dot=s[0][0]*s[1][0]+s[0][1]*s[1][1]
    if p1 and p2: return {(1,1):'square',(1,0):'rhombus',(0,1):'rectangle',(0,0):'parallelogram'}[(int(q[0]==q[1]),int(dot==0))]
    if p1 or p2: return 'isosceles trapezoid' if (q[1]==q[3] if p1 else q[0]==q[2]) else 'trapezoid'
    return 'kite' if (q[0]==q[1] and q[2]==q[3]) or (q[1]==q[2] and q[3]==q[0]) else 'quadrilateral'
def isP(a,b,c,d): return a[0]+c[0]==b[0]+d[0] and a[1]+c[1]==b[1]+d[1]

T('15-092',split=3)
R(r'$n$ sides: \; sum of interior angles $=(n-2)\cdot180^\circ$. \; Sum of exterior angles $=360^\circ$. \; Interior $+$ exterior $=180^\circ$. \; \textbf{Regular:} each exterior angle $=\dfrac{360^\circ}{n}$.')
F(r'Each interior angle of a regular polygon is $165^\circ$. Find the number of sides and the sum of the interior angles.',[
 (r'180^\circ-165^\circ=\blk^\circ',r'Find the exterior angle first.'),
 (r'n=\dfrac{360^\circ}{\blk^\circ}=\blk',r'Divide 360 by one exterior angle.'),
 (r'(24-2)\cdot180^\circ=\blk\cdot180^\circ=\blk^\circ',r'Sum of the interior angles.')],['15','15','24','22','3960'])
(360/(180-165)==24 and 22*180==3960) or 1/0
P(r'Find the sum of the interior angles of a polygon with 11 sides.',r'$1620^\circ$',(11-2)*180==1620)
P(r'The interior angles of a polygon add to $2520^\circ$. How many sides does it have?',r'16',solve((n_-2)*180-2520,n_)==[16])
P(Fg(r'Find $x$.',fig('ABCD',polyA([78,112,96,74],[3.2,2.2]),3.6,2.3,ang={'BAD':'$78'+D+'$','ABC':'$112'+D+'$','BCD':'$96'+D+'$','CDA':'$x'+D+'$'},r=.32)),r'74',360-78-112-96==74)
P(Fg(r'Find $x$.',fig('ABCDE',polyA([105,118,98,125,94],[2.6,2,2.4]),3.6,2.7,ang={'EAB':'$105'+D+'$','ABC':'$118'+D+'$','BCD':'$98'+D+'$','CDE':'$125'+D+'$','DEA':'$x'+D+'$'},r=.28)),r'94',3*180-105-118-98-125==94)
P(r'The angles of a hexagon are $x$, $x$, $x+10$, $x+10$, $x+20$ and $x+20$ degrees. Find $x$ and the largest angle.',r'$x=110$; $130^\circ$',solve(x+x+2*(x+10)+2*(x+20)-(6-2)*180,x)==[110] and 110+20==130)
P(r'Four exterior angles of a pentagon are $65^\circ$, $75^\circ$, $80^\circ$ and $62^\circ$. Find the fifth.',r'$78^\circ$',360-65-75-80-62==78)
P(r'Find each interior angle of a regular polygon with 20 sides.',r'$162^\circ$',Q((20-2)*180,20)==162)
P(r'Find each exterior angle of a regular polygon with 24 sides.',r'$15^\circ$',Q(360,24)==15)
P(r'Each exterior angle of a regular polygon is $12^\circ$. Find the number of sides and each interior angle.',r'30 sides; $168^\circ$',Q(360,12)==30 and 180-12==168)
P(r'Each interior angle of a regular polygon is 3 times its exterior angle. How many sides does it have?',r'8',solve(3*x+x-180,x)==[45] and Q(360,45)==8)
M(r'Find each interior angle of a regular polygon with 9 sides. Yuki writes: \; $360^\circ\div9=40^\circ$. \; What went wrong? Write the correct answer.',r'$40^\circ$ is the \emph{exterior} angle. The interior angle is $180^\circ-40^\circ=140^\circ$.',180-Q(360,9)==140==Q(7*180,9))
W(r'Tiles meet at a point with no gap when their angles add to $360^\circ$. Can regular hexagons do this? Can regular pentagons? Show why.',r'Hexagons: yes, $3\cdot120^\circ=360^\circ$. Pentagons: no, each angle is $108^\circ$ and $360\div108$ is not a whole number.',Q(4*180,6)*3==360 and Q(3*180,5)==108 and 360%108!=0)
W(r'The Pentagon in Virginia has the shape of a regular pentagon. You walk once around it. How many degrees do you turn at each corner?',r'$360^\circ\div5=72^\circ$',Q(360,5)==72)
X(r'Find the sum of the interior angles of a polygon with 14 sides.',r'$2160^\circ$',12*180==2160)
X(r'Each interior angle of a regular polygon is $150^\circ$. How many sides?',r'12',Q(360,180-150)==12)
X(r'Find each exterior angle of a regular polygon with 18 sides.',r'$20^\circ$',Q(360,18)==20)

T("15-093",split=2)
R(r'In a parallelogram: \; opposite sides are equal. \; Opposite angles are equal. \; Consecutive angles add to $180^\circ$. \; The diagonals cut each other in half.')
F(Fr(r'Find $x$, $m\angle A$ and $m\angle B$.',fig('ABCD',pg(4.4,2.2,112),5.2,2.1,vert='ABCD',ang={'BAD':r'$(4x+12)'+D+'$','ABC':r'$(2x+18)'+D+'$'},r=.4),.4),[
 (r'(4x+12)+(2x+18)=\blk',r'Consecutive angles add to $180^\circ$.'),
 (r'6x+30=180',r'Combine like terms.'),
 (r'x=\blk',r'Subtract 30. Divide by 6.'),
 (r'm\angle A=4(\blk)+12=\blk^\circ',r'Substitute.'),
 (r'm\angle B=2(25)+18=\blk^\circ',r'Check: the two angles add to $180^\circ$.')],['180','25','25','112','68'])
(solve(6*x+30-180,x)==[25] and 4*25+12==112 and 2*25+18==68) or 1/0
P(r'One angle of a parallelogram is $73^\circ$. Find the other three angles.',r'$73^\circ$, $107^\circ$, $107^\circ$',180-73==107)
P(Fg(r'Find $m\angle A$, $m\angle C$ and $m\angle D$.',fig('ABCD',pg(4,2.2,62),4.6,1.8,vert='ABCD',ang={'ABC':'$118'+D+'$'},r=.35)),r'$m\angle A=62^\circ$, $m\angle C=62^\circ$, $m\angle D=118^\circ$',180-118==62)
P(r'In parallelogram $ABCD$, $m\angle A=(5x-20)^\circ$ and $m\angle C=(3x+30)^\circ$. Find $x$ and $m\angle A$.',r'$x=25$; $105^\circ$',solve(5*x-20-3*x-30,x)==[25] and 5*25-20==105)
P(Fg(r'Find $x$ and $AB$.',fig('ABCD',pg(4,2,70),4.6,1.7,{'AB':'$4x-3$','CD':'$2x+9$'},vert='ABCD')),r'$x=6$; $AB=21$',solve(4*x-3-2*x-9,x)==[6] and 4*6-3==21)
P(r'The perimeter of a parallelogram is 48 cm. One side is twice the side next to it. Find both sides.',r'8 cm and 16 cm',solve(2*(x+2*x)-48,x)==[8])
P(r'The diagonals of parallelogram $ABCD$ meet at $E$. $BE=13$. Find $BD$.',r'26',2*13==26)
P(r'The diagonals of parallelogram $ABCD$ meet at $E$. $AE=5x-6$ and $EC=2x+9$. Find $x$ and $AC$.',r'$x=5$; $AC=38$',solve(5*x-6-2*x-9,x)==[5] and 2*(5*5-6)==38)
P(r'Parallelogram $ABCD$ has $A(-1,2)$, $B(4,3)$ and $C(6,7)$. Find $D$.',r'$(1,6)$',isP((-1,2),(4,3),(6,7),(1,6)))
P(r'Parallelogram $ABCD$ has $A(-4,1)$ and $C(6,-5)$. Where do the diagonals meet?',r'$(1,-2)$',(Q(-4+6,2),Q(1-5,2))==(1,-2))
P(Fr(r'$A(1,1)$, $B(5,2)$ and $C(2,4)$ are three vertices of a parallelogram. Find \textbf{every} possible fourth vertex.',cgrid(-3,7,-2,6,.3,'',{'A':(1,1),'B':(5,2),'C':(2,4)},{'A':-20,'B':0,'C':90}),.42),r'$(-2,3)$, $(6,5)$, $(4,-1)$',isP((1,1),(5,2),(2,4),(-2,3)) and isP((1,1),(5,2),(6,5),(2,4)) and isP((1,1),(4,-1),(5,2),(2,4)))
M(r'In parallelogram $ABCD$, $AB=2x+5$, $BC=3x-1$ and $CD=5x-7$. Amir writes: \; $2x+5=3x-1$, so $x=6$. \; What went wrong? Write the correct answer.',r'$\overline{AB}$ and $\overline{BC}$ are next to each other. Opposite sides are equal: $2x+5=5x-7$, so $x=4$.',solve(2*x+5-5*x+7,x)==[4])
W(r'Four bars of a desk lamp make a parallelogram $ABCD$. When $m\angle A=70^\circ$, what is $m\angle B$? You move the lamp and $\angle A$ becomes $95^\circ$. What is $m\angle B$ now?',r'$110^\circ$; then $85^\circ$',180-70==110 and 180-95==85)
W(r'A parking space is a parallelogram. Two sides are 18 ft and 10 ft, and one angle is $60^\circ$. Find the length of paint around it and the other three angles.',r'56 ft; $60^\circ$, $120^\circ$, $120^\circ$',2*(18+10)==56 and 180-60==120)
X(r'One angle of a parallelogram is $41^\circ$. Find the other three.',r'$41^\circ$, $139^\circ$, $139^\circ$',180-41==139)
X(r'$ABCD$ is a parallelogram. $AB=3x$ and $CD=x+14$. Find $x$.',r'$x=7$',solve(3*x-x-14,x)==[7])
X(r'Parallelogram $ABCD$: $A(0,2)$, $C(8,6)$. Where do the diagonals meet?',r'$(4,4)$',(Q(8,2),Q(8,2))==(4,4))

T('15-094',split=3)
R(r'It is a parallelogram if \textbf{any one} is true: \; \textbf{1.} both pairs of opposite sides parallel; \; \textbf{2.} both pairs of opposite sides equal; \; \textbf{3.} one pair of sides parallel \emph{and} equal; \; \textbf{4.} both pairs of opposite angles equal; \; \textbf{5.} diagonals cut each other in half.')
F(r'Do $A(0,0)$, $B(6,2)$, $C(8,6)$, $D(2,4)$ form a parallelogram? Use midpoints.',[
 (r'AC:\ \left(\tfrac{0+8}{2},\tfrac{0+6}{2}\right)=(\blk,\ \blk)',r'Midpoint of one diagonal.'),
 (r'BD:\ \left(\tfrac{6+2}{2},\tfrac{2+4}{2}\right)=(\blk,\ \blk)',r'Midpoint of the other.'),
 (r'\blkl',r'Same midpoint, so the diagonals cut each other in half. Write yes or no.')],['4','3','4','3','yes'])
isP((0,0),(6,2),(8,6),(2,4)) or 1/0
P(r'$AB=9$, $BC=14$, $CD=9$, $DA=14$. Is $ABCD$ a parallelogram? Why?',r'yes; both pairs of opposite sides are equal','hand: words, Reason 2')
P(r'The angles of $ABCD$, in order, are $75^\circ$, $105^\circ$, $105^\circ$, $75^\circ$. Is it a parallelogram? Why?',r'no; $\angle A=75^\circ$ and its opposite $\angle C=105^\circ$ are not equal',[75,105,105,75][0]!=[75,105,105,75][2])
P(r'$\overline{AB}\parallel\overline{DC}$, $AB=11$ and $DC=11$. Is $ABCD$ a parallelogram? Why?',r'yes; one pair of sides is parallel and equal','hand: words, Reason 3')
P(Fg(r'Find $x$ and $y$ that make a parallelogram.',fig('ABCD',pg(4,2.1,68),4,1.8,{'AB':'$3x-2$','CD':'$x+8$','BC':'$4y-3$','DA':'$2y+5$'})),r'$x=5$, $y=4$',solve(3*x-2-x-8,x)==[5] and solve(4*y-3-2*y-5,y)==[4])
P(Fg(r'Find $x$ and $y$ that make a parallelogram.',fig('ABCD',withE(pg(5,3.4,78)),6,2.9,seg=['AC','BD'],mid={'AE':('$2x+1$',-1,.62),'EC':('$3x-4$',1,.38),'BE':('$5y$',-1,.5),'ED':('$2y+9$',1,.5)})),r'$x=5$, $y=3$',solve(2*x+1-3*x+4,x)==[5] and solve(5*y-2*y-9,y)==[3])
P(Fg(r'Find $x$ and $y$ that make a parallelogram.',fig('ABCD',pg(4,2.2,100),4.6,2.1,vert='ABCD',ang={'BAD':'$(4x)'+D+'$','ABC':'$y'+D+'$','BCD':'$(2x+50)'+D+'$'},r=.35)),r'$x=25$, $y=80$',solve(4*x-2*x-50,x)==[25] and 180-4*25==80)
P(r'Show that $A(1,1)$, $B(5,3)$, $C(6,7)$, $D(2,5)$ form a parallelogram. Use slope and distance.',r'$\overline{AB}$ and $\overline{DC}$: slope $\frac12$, length $2\sqrt5$; one pair is parallel and equal',Q(3-1,5-1)==Q(7-5,6-2)==Q(1,2) and 4**2+2**2==20==(2**2*5))
P(r'Do $(-2,0)$, $(3,1)$, $(5,6)$, $(0,4)$ form a parallelogram? Use midpoints.',r'no; the midpoints are $(1.5,3)$ and $(1.5,2.5)$',not isP((-2,0),(3,1),(5,6),(0,4)) and (Q(3,2),3,Q(3,2),Q(5,2))==(Q(-2+5,2),Q(0+6,2),Q(3+0,2),Q(1+4,2)))
P(r'\textbf{Given:} $\overline{AB}\cong\overline{CD}$ and $\overline{BC}\cong\overline{DA}$. \textbf{Prove:} $\angle B\cong\angle D$. (Use the diagonal $\overline{AC}$.)\par\smallskip\hspace*{1.9em}'+fig('ABCD',pg(4,1.9,65),3.4,1.4,vert='ABCD',seg=['AC'],tick={'AB':1,'CD':1,'BC':2,'DA':2}),r'$\overline{AC}\cong\overline{AC}$ (shared side); $\triangle ABC\cong\triangle CDA$ (SSS); $\angle B\cong\angle D$ (CPCTC)','hand: proof')
P(r'The diagonals of $ABCD$ meet at $E$. $AE=8$, $EC=8$ and $BD=10$. What must $BE$ be to make a parallelogram? Why?',r'5; the diagonals must cut each other in half',Q(10,2)==5)
M(r'$\overline{AB}\parallel\overline{DC}$, $AB=9$ and $AD=9$. Nadia writes: ``Yes, a parallelogram. One pair is parallel and equal.\textquotedblright{} \; What went wrong? Write the correct answer.',r"The \emph{same} pair must be parallel and equal. $\overline{AB}\parallel\overline{DC}$, but the length of $\overline{DC}$ is not known. Not enough information.",'hand: words; a trapezoid with AB=AD=9, DC=5 fits the facts')
W(r'The two legs of a folding table cross at their midpoints. Their four ends are the corners of a quadrilateral. Why is the top always parallel to the floor?',r'The diagonals cut each other in half, so it is a parallelogram, and opposite sides are parallel.','hand: words, Reason 5')
W(r'Four posts of a field are at $(0,0)$, $(30,10)$, $(50,50)$ and $(20,40)$, in meters. Is the field a parallelogram? Show why.',r'yes; both diagonals have midpoint $(25,25)$',isP((0,0),(30,10),(50,50),(20,40)) and Q(50,2)==25)
X(r'$AB=6$, $BC=10$, $CD=6$, $DA=10$. Is $ABCD$ a parallelogram? Why?',r'yes; both pairs of opposite sides are equal','hand: Reason 2')
X(r'Opposite sides are $5x-7$ and $2x+8$. Find $x$ that makes a parallelogram.',r'$x=5$',solve(5*x-7-2*x-8,x)==[5])
X(r'Do $(0,0)$, $(5,2)$, $(7,6)$, $(2,4)$ form a parallelogram?',r'yes; both midpoints are $(3.5,3)$',isP((0,0),(5,2),(7,6),(2,4)))

def rh(d1,d2): return {'A':(-d1/2,0),'B':(0,-d2/2),'C':(d1/2,0),'D':(0,d2/2),'E':(0,0)}
T('15-095',split=2)
R(r'The diagonals always cut each other in half. \; \textbf{Rhombus:} 4 equal sides; diagonals perpendicular; they cut the angles in half; $A=\frac12d_1d_2$. \; \textbf{Rectangle:} 4 right angles; diagonals equal. \; \textbf{Square:} all of these; $d=s\sqrt2$.')
F(Fr(r'A rhombus has side 25 and one diagonal 14. Find the other diagonal and the area.',fig('ABCD',rh(48,14),6,1.8,{'DA':'$25$'},seg=['AC','BD'],mid={'ED':('$7$',-1,.45),'AE':('$h$',-1,.5)},right=['CED']),.44),[
 (r'14\div2=\blk',r'Half of the known diagonal.'),
 (r'7^2+h^2=\blk^2',r'The side is the hypotenuse.'),
 (r'h^2=625-49=576,\quad h=\blk',r'Half of the other diagonal.'),
 (r'd=2(24)=\blk',r'The whole diagonal.'),
 (r'A=\tfrac12(14)(48)=\blk',r'$A=\frac12d_1d_2$, in square units.')],['7','25','24','48','336'])
(7**2+24**2==25**2 and 14*48/2==336) or 1/0
P(r'A rhombus has diagonals 18 and 24. Find its side and its area.',r'side 15; area 216 square units',9**2+12**2==15**2 and 18*24/2==216)
P(r'A rhombus has side 10 and one diagonal 12. Find the other diagonal.',r'16',2*math.isqrt(10**2-6**2)==16)
P(Fg(r'In rhombus $ABCD$, $m\angle ABC=126^\circ$. Find $m\angle ABE$, $m\angle BAE$ and $m\angle BCD$.',fig('ABCD',rh(2*sin(rad(63)),2*cos(rad(63))),4.4,2.1,vert='ABCDE',seg=['AC','BD'],vd={'E':45})),r'$63^\circ$, $27^\circ$, $54^\circ$',Q(126,2)==63 and 90-63==27 and 180-126==54)
P(r'In rectangle $ABCD$, $AC=7x-5$ and $BD=4x+10$. Find $x$ and $AC$.',r'$x=5$; $AC=30$',solve(7*x-5-4*x-10,x)==[5] and 7*5-5==30)
P(r'A rectangle is 20 by 21. Its diagonals meet at $E$. Find $AE$.',r'14.5',20**2+21**2==29**2 and 29/2==14.5)
P(Fg(r'In rectangle $ABCD$, find $m\angle CAD$ and $m\angle ACB$.',fig('ABCD',{'A':(0,0),'B':(cos(rad(37)),0),'C':(cos(rad(37)),sin(rad(37))),'D':(0,sin(rad(37)))},3,1.8,vert='ABCD',seg=['AC'],ang={'BAC':'$37'+D+'$'},right=['ABC'])),r'$53^\circ$ and $53^\circ$',90-37==53)
P(r'A square has side 7. Find its diagonal and its area.',r'$7\sqrt2$; 49 square units',ok2(7*sqrt(2),math.hypot(7,7)) and 7**2==49)
P(r'A square has diagonal 16. Find its area and its side.',r'128 square units; $8\sqrt2$',16*16/2==128 and ok2(8*sqrt(2),sqrt(128)))
P(r'The diagonals of a square $ABCD$ meet at $E$. $AE=4x-3$ and $BE=2x+5$. Find $x$ and $AC$.',r'$x=4$; $AC=26$',solve(4*x-3-2*x-5,x)==[4] and 2*(4*4-3)==26)
P(Fr(r'Draw $A(0,0)$, $B(4,1)$, $C(3,5)$, $D(-1,4)$. Name the figure. Use the sides and the diagonals.',cgrid(-2,6,0,6,.36),.4),r'square (sides $\sqrt{17}$; both diagonals $\sqrt{34}$)',nm((0,0),(4,1),(3,5),(-1,4))=='square' and 4**2+1==17 and 3**2+5**2==34==5**2+3**2)
M(r'A rectangle is 10 by 4. Ivan writes: ``The diagonal cuts the right angle in half, so it makes a $45^\circ$ angle with the long side.\textquotedblright{} \; What went wrong? Write the correct angle to the nearest tenth.',r'Only a rhombus or a square has diagonals that cut the angles in half. $\tan^{-1}\!\left(\frac{4}{10}\right)\approx21.8^\circ$',rn(deg(atan(4/10)),'21.8'))
W(r'Sara builds a picture frame, 24 in.\ by 32 in. To check the corners, Sara measures the two diagonals. What should each diagonal be?',r'40 in.\ each',24**2+32**2==40**2)
W(r'A yellow warning sign is a square with 30 in.\ sides. It stands on one corner. How tall is it, to the nearest tenth?',r'$30\sqrt2\approx42.4$ in.',rn(math.hypot(30,30),'42.4'))
X(r'A rhombus has diagonals 14 and 48. Find its side.',r'25',7**2+24**2==25**2)
X(r'In rectangle $ABCD$, $AC=3x+1$ and $BD=5x-9$. Find $x$.',r'$x=5$',solve(3*x+1-5*x+9,x)==[5])
X(r'A square has diagonal 8. Find its area.',r'32 square units',8*8/2==32)

def tz(b1,b2,h,off=None): o=(b1-b2)/2 if off is None else off; return {'A':(0,0),'B':(b1,0),'C':(o+b2,h),'D':(o,h),'M':(o/2,h/2),'N':((b1+o+b2)/2,h/2)}
T('15-096',split=2)
R(r'\textbf{Trapezoid:} midsegment $m=\frac12(b_1+b_2)$; \; $A=\frac12h(b_1+b_2)$; \; angles along a leg add to $180^\circ$. \; \textbf{Isosceles trapezoid:} base angles equal; diagonals equal. \; \textbf{Kite:} one pair of opposite angles equal; $A=\frac12d_1d_2$.')
F(Fr(r'The midsegment of a trapezoid is 17. The bases are $x$ and $x+10$. Find both bases.',fig('ABCD',tz(22,12,8,3),4.6,1.7,{'AB':'$x+10$','CD':'$x$'},seg=['MN'],mid={'MN':('$17$',1,.5)}),.5),[
 (r'17=\tfrac12\bigl(x+(x+10)\bigr)',r'Midsegment = average of the bases.'),
 (r'\blk=2x+10',r'Multiply by 2.'),
 (r'x=\blk',r'Subtract 10. Divide by 2.'),
 (r'\text{Bases }\blk\text{ and }\blk',r'Check: $\frac12$ of their sum is 17.')],['34','12','12','22'])
solve((2*x+10)/2-17,x)==[12] or 1/0
P(r'The bases of a trapezoid are 9 and 23. Find the midsegment.',r'16',Q(9+23,2)==16)
P(r'The midsegment is 11 and one base is 6. Find the other base.',r'16',2*11-6==16)
P(Fg(r'Find $x$ and both bases.',fig('ABCD',tz(21,9,8,4),4.6,1.8,{'AB':'$2x+3$','CD':'$x$'},seg=['MN'],mid={'MN':('$15$',1,.5)})),r'$x=9$; bases 9 and 21',solve((x+2*x+3)/2-15,x)==[9] and 2*9+3==21)
P(Fg(r'Find the area.',fig('ABCD',{**tz(20,12,6,3),'H':(3,0)},4.6,1.8,{'AB':'$20$','CD':'$12$'},dash=['DH'],mid={'HD':('$6$',-1,.5)},right=['BHD'])),r'96 square units',Q(6*(12+20),2)==96)
P(r'One base angle of an isosceles trapezoid is $71^\circ$. Find the other three angles.',r'$71^\circ$, $109^\circ$, $109^\circ$',180-71==109)
P(r'Two angles along a leg of a trapezoid are $(3x+5)^\circ$ and $(2x+15)^\circ$. Find $x$ and both angles.',r'$x=32$; $101^\circ$ and $79^\circ$',solve(5*x+20-180,x)==[32] and 3*32+5==101 and 2*32+15==79)
P(r'The diagonals of an isosceles trapezoid are $6x-8$ and $4x+6$. Find $x$ and their length.',r'$x=7$; 34',solve(6*x-8-4*x-6,x)==[7] and 6*7-8==34)
P(r'An isosceles trapezoid has bases 10 and 28 and legs 15. Find its height and its area.',r'height 12; area 228 square units',Q(28-10,2)==9 and 15**2-9**2==12**2 and 12*(10+28)/2==228)
P(r'A kite has diagonals 9 and 16. Find its area.',r'72 square units',Q(9*16,2)==72)
P(Fr(r'Find the sides $x$ and $y$ of the kite.',fig('ABCD',{'A':(0,0),'B':(6,-8),'C':(21,0),'D':(6,8),'E':(6,0)},4.2,3,{'DA':'$x$','CD':'$y$'},seg=['AC','BD'],mid={'AE':('$6$',-1,.5),'EC':('$15$',-1,.5),'ED':('$8$',-1,.45),'BE':('$8$',-1,.45)},right=['CED']),.35),r'$x=10$, $y=17$',6**2+8**2==10**2 and 15**2+8**2==17**2)
M(r'In kite $ABCD$, $AB=AD$ and $CB=CD$. $m\angle A=110^\circ$ and $m\angle C=40^\circ$. Jin writes: \; $m\angle B=180^\circ-110^\circ=70^\circ$. \; What went wrong? Write the correct answer.',r'A kite has no parallel sides, so the angles next to each other need not add to $180^\circ$. $360^\circ-150^\circ=210^\circ$, and $210^\circ\div2=105^\circ$.',Q(360-110-40,2)==105)
W(r'The end of a water channel is a trapezoid. It is 3 m wide at the top, 1.2 m wide at the bottom, and 0.8 m deep. Find the area of the end.',r'1.68 m$^2$',near(.5*.8*(3+1.2),1.68))
W(r'Elena makes a kite with two sticks that cross at right angles. The sticks are 60 cm and 90 cm long. How much cloth covers the kite?',r'2,700 cm$^2$',60*90/2==2700)
X(r'The bases of a trapezoid are 7 and 19. Find the midsegment.',r'13',Q(7+19,2)==13)
X(r'A kite has diagonals 12 and 15. Find its area.',r'90 square units',12*15/2==90)
X(r'One base angle of an isosceles trapezoid is $66^\circ$. Find the other three.',r'$66^\circ$, $114^\circ$, $114^\circ$',180-66==114)

T('15-097',split=3)
R(r'Use the clues one at a time. Give the most specific name. \; Diagonals cut each other in half: \textbf{parallelogram}. Also equal: \textbf{rectangle}. Also perpendicular: \textbf{rhombus}. All three: \textbf{square}. \; Exactly one pair of parallel sides: \textbf{trapezoid}.')
F(r'Name the figure: $A(0,0)$, $B(6,3)$, $C(4,7)$, $D(-2,4)$.',[
 (r'\text{slopes }AB,\,DC:\ \tfrac12,\ \tfrac12;\quad BC,\,AD:\ -2,\ \blk',r'Two pairs of parallel sides.'),
 (r'\tfrac12\cdot(-2)=\blk',r'Perpendicular: 4 right angles.'),
 (r'AB=\sqrt{\blk},\quad BC=\sqrt{\blk}',r'Not equal: not a square.'),
 (r'\blkl',r'The most specific name.')],['$-2$','$-1$','45','20','rectangle'])
(nm((0,0),(6,3),(4,7),(-2,4))=='rectangle' and 36+9==45 and 4+16==20) or 1/0
P(r'True or false: every square is a parallelogram.',r'true','hand: opposite sides of a square are parallel')
P(r'True or false: every kite is a rhombus.',r'false; a kite with sides 5, 5, 8, 8 is not a rhombus',nm((0,0),(3,-4),(9,0),(3,4))=='kite')
P(r'True or false: every rhombus is a rectangle.',r'false; its angles can be $60^\circ$ and $120^\circ$',nm((0,0),(5,0),(8,4),(3,4))=='rhombus')
P(r'True or false: the diagonals of every square are perpendicular.',r'true; a square is a rhombus','hand: property of a rhombus')
P(r'Name it: the diagonals cut each other in half. They are perpendicular but not equal.',r'rhombus',nm((-2,0),(0,-1),(2,0),(0,1))=='rhombus')
P(r'Name it: four right angles, $AB=9$ and $BC=4$.',r'rectangle',nm((0,0),(9,0),(9,4),(0,4))=='rectangle')
P(Fr(r'Name it. $PM=MR=5$, $QM=3$, $MS=8$.',fig('PQRS',{'P':(-5,0),'Q':(0,3),'R':(5,0),'S':(0,-8),'M':(0,0)},3,2.9,vert='PQRS',seg=['PR','QS'],right=['RMQ'],mid={'PM':('$5$',-1,.6),'MR':('$5$',-1,.4),'MQ':('$3$',1,.45),'MS':('$8$',-1,.5)}),.4),r'kite',nm((-5,0),(0,3),(5,0),(0,-8))=='kite')
P(r'Name it: exactly one pair of sides is parallel, and the diagonals are equal.',r'isosceles trapezoid',nm((0,0),(6,0),(4,3),(2,3))=='isosceles trapezoid' and math.hypot(4,3)==math.hypot(4,3) and (4-0)**2+3**2==(6-2)**2+3**2)
P(Fr(r'Name the figure.',cgrid(0,8,0,7,.36,'ABCD',{'A':(1,1),'B':(5,3),'C':(7,7),'D':(3,5)}),.32),r'rhombus (sides $\sqrt{20}$; diagonals $\sqrt{72}$ and $\sqrt8$)',nm((1,1),(5,3),(7,7),(3,5))=='rhombus' and 6**2+6**2==72 and 2**2+2**2==8)
P(Fr(r'Name the figure.',cgrid(0,7,0,6,.4,'ABCD',{'A':(0,0),'B':(6,2),'C':(5,5),'D':(2,4)},{'A':225}),.32),r'trapezoid (legs $\sqrt{10}$ and $\sqrt{20}$, not isosceles)',nm((0,0),(6,2),(5,5),(2,4))=='trapezoid' and 1+9==10 and 4+16==20)
M(r'Zoe writes: ``All four sides are 6 cm, so the figure must be a square.\textquotedblright{} \; What went wrong? Write the correct answer.',r'A square also needs right angles (or equal diagonals). Four equal sides make a \textbf{rhombus}.',nm((0,0),(5,0),(8,4),(3,4))=='rhombus')
W(r'A window frame has opposite sides of 90 cm and 120 cm. Both diagonals are 150 cm. What is the most specific name for the frame? How do you know?',r'rectangle; opposite sides are equal and the diagonals are equal',90**2+120**2==150**2)
W(r'A car jack has four equal arms. As it goes up, the angles change. What is its shape? When is it a square?',r'a rhombus; a square when its angles are $90^\circ$ (its diagonals are equal)','hand: definition of a rhombus')
X(r'True or false: every kite is a parallelogram.',r'false',nm((0,0),(3,-4),(9,0),(3,4))=='kite')
X(r'Name it: a rhombus with equal diagonals.',r'square',nm((-1,0),(0,-1),(1,0),(0,1))=='square')
X(r'Name it: a parallelogram with perpendicular, unequal diagonals.',r'rhombus',nm((-2,0),(0,-1),(2,0),(0,1))=='rhombus')
