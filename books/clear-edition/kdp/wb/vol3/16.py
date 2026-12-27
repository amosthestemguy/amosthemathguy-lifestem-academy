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

D=r'^\circ'; cw=r' counterclockwise'
def bm(*r): return r'\begin{bmatrix}'+r'\\'.join('&'.join(str(v) for v in w) for w in r)+r'\end{bmatrix}'
def mul(A,B): return [[sum(a*b for a,b in zip(r,c)) for c in zip(*B)] for r in A]
def add(A,B,k=1): return [[a+k*b for a,b in zip(r,q)] for r,q in zip(A,B)]
def det(A): return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def tr(p,v): return (p[0]+v[0],p[1]+v[1])
def rx(p): return (p[0],-p[1])
def ry(p): return (-p[0],p[1])
def rd(p): return (p[1],p[0])
def rn_(p): return (-p[1],-p[0])
def rv(p,h): return (2*h-p[0],p[1])      # in x=h
def rh(p,k): return (p[0],2*k-p[1])      # in y=k
def rot(p,q,c=(0,0)):                    # q quarter turns counterclockwise about c
    a,b=p[0]-c[0],p[1]-c[1]
    for _ in range(q%4): a,b=-b,a
    return (a+c[0],b+c[1])
def dil(p,k,c=(0,0)): return (c[0]+k*(p[0]-c[0]),c[1]+k*(p[1]-c[1]))
def tri(pts,n=6,u=.38,**k): return cgrid(-n,n,-n,n,u,'ABC',dict(zip('ABC',pts)),**k)
def two(p,q,n=6,u=.38,vd={}): return cgrid(-n,n,-n,n,u,'ABC',{**dict(zip('ABC',p)),**dict(zip(["A'","B'","C'"],q))},vd,poly2=["A'","B'","C'"])

T('16-098',split=2)
R(r'Translate by $\langle a,b\rangle$: \; $(x,y)\to(x+a,\;y+b)$. \; Vector from $P$ to $Q$: \textbf{end minus start}. \; The magnitude (length) of $\langle a,b\rangle$ is $\sqrt{a^2+b^2}$.')
F(r'A translation maps $(2,6)$ to $(7,3)$. Write the rule. Then find the image of $(-4,1)$.',[
 (r'\langle 7-2,\;3-6\rangle=\langle\blk,\ \blk\rangle',r'End minus start.'),
 (r'(x,y)\to(x+\blk,\;y-\blk)',r'Write the rule.'),
 (r'(-4,1)\to(\blk,\ \blk)',r'Use the rule.')],['5','$-3$','5','3','1','$-2$'])
tr((-4,1),(7-2,3-6))==(1,-2) or 1/0
P(r'Translate $(3,7)$ by $\langle 2,-4\rangle$.',r'$(5,3)$',tr((3,7),(2,-4))==(5,3))
P(r'Find the image of $(-5,2)$ under $(x,y)\to(x-2,\;y+6)$.',r'$(-7,8)$',tr((-5,2),(-2,6))==(-7,8))
_t=[(1,1),(4,1),(4,3)]
P(Fg(r"Translate $\triangle ABC$ by $\langle-5,2\rangle$. Draw the image and label it $A'B'C'$.",tri(_t)),r"$A'(-4,3)$, $B'(-1,3)$, $C'(-1,5)$",[tr(p,(-5,2)) for p in _t]==[(-4,3),(-1,3),(-1,5)])
_t=[(-5,1),(-2,2),(-4,4)]; _i=[(1,-4),(4,-3),(2,-1)]
P(Fg(r"Find the vector that moves $\triangle ABC$ to $\triangle A'B'C'$.",two(_t,_i)),r'$\langle 6,-5\rangle$',[tr(p,(6,-5)) for p in _t]==_i)
P(r'Find the vector from $P(1,3)$ to $Q(6,10)$.',r'$\langle 5,7\rangle$',(6-1,10-3)==(5,7))
P(r'Find the vector from $P(4,-1)$ to $Q(-3,-6)$.',r'$\langle -7,-5\rangle$',(-3-4,-6+1)==(-7,-5))
P(r'A translation maps $(5,2)$ to $(1,8)$. Find the image of $(3,-3)$.',r'$(-1,3)$',tr((3,-3),(1-5,8-2))==(-1,3))
P(r"A translation by $\langle 6,-3\rangle$ gives the image $A'(2,5)$. Find $A$.",r'$(-4,8)$',tr((-4,8),(6,-3))==(2,5))
P(r'Find the magnitude of $\langle -8,15\rangle$.',r'17',8**2+15**2==17**2)
P(r'Translate by $\langle 3,-7\rangle$, then by $\langle 4,2\rangle$. Write the single translation.',r'$\langle 7,-5\rangle$',tr((3,-7),(4,2))==(7,-5))
M(r'Translate $(6,-2)$ by $\langle -3,-5\rangle$. Mateo writes: \; $\bigl(6-(-3),\;-2-(-5)\bigr)=(9,3)$. \; What went wrong? Write the correct answer.',r'Add the vector; do not subtract it. $(6+(-3),\;-2+(-5))=(3,-7)$',tr((6,-2),(-3,-5))==(3,-7))
W(r'A drone flies along the vector $\langle-20,21\rangle$, in meters. How far is it from its start?',r'29 m',20**2+21**2==29**2)
W(r'A game character is at $(120,80)$ on the screen. It moves 45 left and 30 up. Write the vector and the new position.',r'$\langle-45,30\rangle$; $(75,110)$',tr((120,80),(-45,30))==(75,110))
X(r'Translate $(-4,5)$ by $\langle 6,-2\rangle$.',r'$(2,3)$',tr((-4,5),(6,-2))==(2,3))
X(r'Find the vector from $(3,8)$ to $(-1,2)$.',r'$\langle -4,-6\rangle$',(-1-3,2-8)==(-4,-6))
X(r'Find the magnitude of $\langle 8,-15\rangle$.',r'17',8**2+15**2==17**2)

T('16-099',split=3)
R(r'\textbf{Add or subtract:} use the numbers in the same position. \; \textbf{Multiply:} row times column. Multiply the pairs, then add. \; $\det\begin{bmatrix}a&b\\c&d\end{bmatrix}=ad-bc$.')
_A,_B=[[2,1],[3,-4]],[[5,0],[-1,6]]
F(r'Multiply: \; $'+bm(*_A)+bm(*_B)+'$',[
 (r'2(5)+1(-1)=\blk',r'Row 1, column 1: top left.'),
 (r'2(0)+1(\blk)=\blk',r'Row 1, column 2: top right.'),
 (r'3(5)+(-4)(\blk)=\blk',r'Row 2, column 1: bottom left.'),
 (r'3(0)+(-4)(6)=\blk',r'Row 2, column 2: bottom right.')],['9','6','6','$-1$','19','$-24$'])
mul(_A,_B)==[[9,6],[19,-24]] or 1/0
def mp(A,op,B,ans): 
    r=add(A,B) if op=='+' else add(A,B,-1) if op=='-' else mul(A,B); P({'+':'Add: ','-':'Subtract: ','':'Multiply: '}[op]+'$'+bm(*A)+op+bm(*B)+'$','$'+bm(*ans)+'$',r==ans)
mp([[4,-3],[1,6]],'+',[[-2,5],[7,-6]],[[2,2],[8,0]])
mp([[8,2],[-4,3]],'-',[[3,6],[-1,5]],[[5,-4],[-3,-2]])
P('$4'+bm([1,-2],[3,0])+'$','$'+bm([4,-8],[12,0])+'$',[[4*v for v in r] for r in [[1,-2],[3,0]]]==[[4,-8],[12,0]])
P(r'Use matrix addition to translate $A(2,1)$, $B(5,-2)$, $C(-1,4)$ by $\langle-3,2\rangle$.','$'+bm([-1,2,-4],[3,0,6])+r"$: $A'(-1,3)$, $B'(2,0)$, $C'(-4,6)$",add([[2,5,-1],[1,-2,4]],[[-3]*3,[2]*3])==[[-1,2,-4],[3,0,6]])
P(r'Can you multiply a $3\times2$ matrix by a $2\times4$ matrix? If yes, give the dimensions of the answer.',r'yes, because $2=2$; $3\times4$',(lambda r:(len(r),len(r[0])))(mul([[1]*2]*3,[[1]*4]*2))==(3,4))
mp([[2,0],[1,3]],'',[[4,1],[2,-3]],[[8,2],[10,-8]])
mp([[3,-1],[2,4]],'',[[1,5],[0,2]],[[3,13],[2,18]])
mp([[0,1],[1,0]],'',[[2],[9]],[[9],[2]])
P(r'Find the determinant: \; $\det'+bm([7,4],[3,2])+'$',r'2',det([[7,4],[3,2]])==2)
P(r'Find $\det'+bm([8,4],[6,3])+'$. Does the matrix have an inverse?',r'0; no',det([[8,4],[6,3]])==0)
M(r'Aisha writes: \; $\det'+bm([5,-2],[3,4])+r'=5(4)-2(3)=14$. \; What went wrong? Write the correct answer.',r'The number is $-2$, not 2: $5(4)-(-2)(3)=20+6=26$',det([[5,-2],[3,4]])==26)
W(r'A stand sells shirts for \$15 and caps for \$9. A team buys 4 shirts and 6 caps. Find the cost: \; $'+bm([4,6])+bm([15],[9])+'$',r'\$114',mul([[4,6]],[[15],[9]])==[[114]])
W(r'A clinic has $'+bm([40,25,60])+r'$ small, medium and large masks. It uses $'+bm([12,9,31])+r'$. Write the matrix of masks left.','$'+bm([28,16,29])+'$',add([[40,25,60]],[[12,9,31]],-1)==[[28,16,29]])
X(r'Add: $'+bm([2,5],[1,0])+'+'+bm([3,-4],[6,2])+'$','$'+bm([5,1],[7,2])+'$',add([[2,5],[1,0]],[[3,-4],[6,2]])==[[5,1],[7,2]])
X(r'Find $\det'+bm([5,3],[2,4])+'$.',r'14',det([[5,3],[2,4]])==14)
X(r'Multiply: $'+bm([1,2],[0,3])+bm([4],[1])+'$','$'+bm([6],[3])+'$',mul([[1,2],[0,3]],[[4],[1]])==[[6],[3]])

T('16-100',split=3)
R(r'$x$-axis: $(x,-y)$. \; $y$-axis: $(-x,y)$. \; $y=x$: $(y,x)$. \; $y=-x$: $(-y,-x)$. \; For a line $x=h$ or $y=k$: count the distance to the line, then go the same distance past it.')
F(r'Reflect $P(7,2)$ in the line $x=3$.',[
 (r'7-3=\blk',r'$P$ is this far to the right of the line.'),
 (r'3-\blk=\blk',r'Go the same distance to the left of the line.'),
 (r"P'(\blk,\ \blk)",r'$y$ stays the same.')],['4','4','$-1$','$-1$','2'])
rv((7,2),3)==(-1,2) or 1/0
P(r'Reflect $(3,8)$ in the $x$-axis.',r'$(3,-8)$',rx((3,8))==(3,-8))
P(r'Reflect $(-6,4)$ in the $y$-axis.',r'$(6,4)$',ry((-6,4))==(6,4))
P(r'Reflect $(9,-2)$ in the line $y=x$.',r'$(-2,9)$',rd((9,-2))==(-2,9))
P(r'Reflect $(4,-7)$ in the line $y=-x$.',r'$(7,-4)$',rn_((4,-7))==(7,-4))
_t=[(1,1),(5,2),(2,5)]
P(Fg(r'Reflect $\triangle ABC$ in the $y$-axis. Draw the image and give its vertices.',tri(_t)),r"$A'(-1,1)$, $B'(-5,2)$, $C'(-2,5)$",[ry(p) for p in _t]==[(-1,1),(-5,2),(-2,5)])
_t=[(1,-4),(4,-2),(5,-5)]
P(Fg(r'Reflect $\triangle ABC$ in the line $y=x$. Draw the image and give its vertices.',tri(_t,extra=r'\draw[dashed,semithick] (-6,-6)--(6,6) node[right,inner sep=1pt]{\scriptsize$y=x$};')),r"$A'(-4,1)$, $B'(-2,4)$, $C'(-5,5)$",[rd(p) for p in _t]==[(-4,1),(-2,4),(-5,5)])
P(r'Reflect $(8,-1)$ in the line $x=5$.',r'$(2,-1)$',rv((8,-1),5)==(2,-1))
P(r'Reflect $(-3,2)$ in the line $y=-2$.',r'$(-3,-6)$',rh((-3,2),-2)==(-3,-6))
P(r'The image of $(4,10)$ is $(4,-2)$. Find the line of reflection.',r'$y=4$',rh((4,10),4)==(4,-2))
P(r'The image of $(-9,6)$ is $(1,6)$. Find the line of reflection.',r'$x=-4$',rv((-9,6),-4)==(1,6))
M(r'Reflect $(5,-1)$ in the $x$-axis. Leo writes: \; $(-5,-1)$. \; What went wrong? Write the correct answer.',r'Leo reflected in the $y$-axis. In the $x$-axis, keep $x$ and change the sign of $y$: $(5,1)$',rx((5,-1))==(5,1) and ry((5,-1))==(-5,-1))
W(r'Half of a logo has corners $(-1,2)$, $(-4,3)$ and $(-3,6)$. The other half is its mirror image in the $y$-axis. Find the other corners.',r'$(1,2)$, $(4,3)$, $(3,6)$',[ry(p) for p in [(-1,2),(-4,3),(-3,6)]]==[(1,2),(4,3),(3,6)])
W(r"Light goes from $A(0,4)$ to a mirror on the $x$-axis, then to $B(9,2)$. Reflect $B$ in the mirror. The line $AB'$ crosses the $x$-axis where the light hits. Find that point.",r"$B'(9,-2)$; slope $-\frac23$; $(6,0)$",rx((9,2))==(9,-2) and Q(-2-4,9)==Q(-2,3) and solve(4-Rational(2,3)*x,x)==[6])
X(r'Reflect $(7,-4)$ in the $y$-axis.',r'$(-7,-4)$',ry((7,-4))==(-7,-4))
X(r'Reflect $(2,-9)$ in the line $y=x$.',r'$(-9,2)$',rd((2,-9))==(-9,2))
X(r'Reflect $(1,6)$ in the line $y=2$.',r'$(1,-2)$',rh((1,6),2)==(1,-2))

T('16-101',split=3)
R(r'About the origin, counterclockwise: \; $90^\circ$: $(x,y)\to(-y,x)$. \; $180^\circ$: $(x,y)\to(-x,-y)$. \; $270^\circ$: $(x,y)\to(y,-x)$. \; $90^\circ$ clockwise is $270^\circ$ counterclockwise.')
F(r'Rotate $P(6,3)$ by $90^\circ$ counterclockwise about $C(2,1)$.',[
 (r'(6-2,\;3-1)=(\blk,\ \blk)',r'Subtract the center.'),
 (r'(4,2)\to(\blk,\ \blk)',r'Rotate with the $90^\circ$ rule.'),
 (r"(-2+2,\;4+1)=(\blk,\ \blk)",r"Add the center back. This is $P'$.")],['4','2','$-2$','4','0','5'])
rot((6,3),1,(2,1))==(0,5) or 1/0
P(r'Rotate $(5,2)$ by $90^\circ$ counterclockwise about the origin.',r'$(-2,5)$',rot((5,2),1)==(-2,5))
P(r'Rotate $(-3,4)$ by $180^\circ$ about the origin.',r'$(3,-4)$',rot((-3,4),2)==(3,-4))
P(r'Rotate $(2,-6)$ by $270^\circ$ counterclockwise about the origin.',r'$(-6,-2)$',rot((2,-6),3)==(-6,-2))
P(r'Rotate $(7,1)$ by $90^\circ$ \textbf{clockwise} about the origin.',r'$(1,-7)$',rot((7,1),3)==(1,-7))
_t=[(1,2),(5,1),(4,4)]
P(Fg(r'Rotate $\triangle ABC$ by $90^\circ$ counterclockwise about the origin. Draw the image and give its vertices.',tri(_t,u=.36)),r"$A'(-2,1)$, $B'(-1,5)$, $C'(-4,4)$",[rot(p,1) for p in _t]==[(-2,1),(-1,5),(-4,4)])
_t=[(-5,2),(-2,1),(-3,5)]
P(Fg(r'Rotate $\triangle ABC$ by $180^\circ$ about the origin. Draw the image and give its vertices.',tri(_t,u=.36)),r"$A'(5,-2)$, $B'(2,-1)$, $C'(3,-5)$",[rot(p,2) for p in _t]==[(5,-2),(2,-1),(3,-5)])
P(r'Use the matrix $'+bm([0,1],[-1,0])+r'$ on the point $(3,-4)$. What rotation is it?',r'$(-4,-3)$; $270^\circ$ counterclockwise ($90^\circ$ clockwise)',mul([[0,1],[-1,0]],[[3],[-4]])==[[-4],[-3]] and rot((3,-4),3)==(-4,-3))
P(r'What rotation about the origin maps $(5,-2)$ to $(2,5)$?',r'$90^\circ$ counterclockwise',rot((5,-2),1)==(2,5))
P(r'Rotate $(5,3)$ by $180^\circ$ about $(2,4)$.',r'$(-1,5)$',rot((5,3),2,(2,4))==(-1,5))
P(r'Rotate $(6,2)$ by $90^\circ$ counterclockwise about $(3,-1)$.',r'$(0,2)$',rot((6,2),1,(3,-1))==(0,2))
M(r'Rotate $(4,-3)$ by $90^\circ$ counterclockwise. Nia writes: \; ``Switch, then make the first number negative: $(-3,4)$.\textquotedblright{} \; What went wrong? Write the correct answer.',r'$-y$ means the \emph{opposite} of $y$. $y=-3$, so $-y=3$. The image is $(3,4)$.',rot((4,-3),1)==(3,4))
W(r'The center of a clock is $(0,0)$. The tip of the minute hand is at $(0,6)$. Where is it 15 minutes later? Where is it 45 minutes after the start?',r'$(6,0)$; $(-6,0)$',rot((0,6),3)==(6,0) and rot((0,6),1)==(-6,0))
W(r'You turn a photo $90^\circ$ clockwise about its center, $(0,0)$. One corner is at $(8,3)$. Where does this corner go?',r'$(3,-8)$',rot((8,3),3)==(3,-8))
X(r'Rotate $(3,8)$ by $90^\circ$ counterclockwise about the origin.',r'$(-8,3)$',rot((3,8),1)==(-8,3))
X(r'Rotate $(-5,-2)$ by $180^\circ$ about the origin.',r'$(5,2)$',rot((-5,-2),2)==(5,2))
X(r'Rotate $(4,7)$ by $90^\circ$ clockwise about the origin.',r'$(7,-4)$',rot((4,7),3)==(7,-4))

T('16-102',split=2)
R(r'Do the steps in order. Use the result of step 1 in step 2. \; Two reflections in \textbf{parallel} lines: a translation, 2 times the distance between the lines. \; Two reflections in \textbf{intersecting} lines: a rotation, 2 times the angle between the lines.')
F(r'Translate $P(3,-5)$ by $\langle-1,8\rangle$. Then rotate by $180^\circ$ about the origin. Then try the other order.',[
 (r'(3-1,\;-5+8)=(\blk,\ \blk)',r'Step 1: translate.'),
 (r'(2,3)\to(\blk,\ \blk)',r'Step 2: rotate the new point.'),
 (r'(3,-5)\to(-3,5)\to(\blk,\ \blk)',r'Other order: rotate, then translate. The answer is different.')],['2','3','$-2$','$-3$','$-4$','13'])
(rot(tr((3,-5),(-1,8)),2)==(-2,-3) and tr(rot((3,-5),2),(-1,8))==(-4,13)) or 1/0
P(r'Translate $(4,-1)$ by $\langle-6,3\rangle$. Then reflect in the $y$-axis.',r'$(2,2)$',ry(tr((4,-1),(-6,3)))==(2,2))
P(r'Reflect $(5,-3)$ in the $x$-axis. Then translate by $\langle1,4\rangle$.',r'$(6,7)$',tr(rx((5,-3)),(1,4))==(6,7))
P(r'Rotate $(2,6)$ by $90^\circ$ counterclockwise about the origin. Then reflect in the $x$-axis.',r'$(-6,-2)$',rx(rot((2,6),1))==(-6,-2))
_t=[(-5,1),(-2,1),(-2,4)]
P(Fg(r"Glide reflection: translate $\triangle ABC$ by $\langle6,0\rangle$, then reflect in the $x$-axis. Draw the last image.",cgrid(-6,6,-5,5,.38,'ABC',dict(zip('ABC',_t)))),r"$A''(1,-1)$, $B''(4,-1)$, $C''(4,-4)$",[rx(tr(p,(6,0))) for p in _t]==[(1,-1),(4,-1),(4,-4)])
P(r'Reflect $(1,5)$ in $x=2$, then in $x=5$. What single transformation is this?',r'$(7,5)$; translation by $\langle6,0\rangle$',rv(rv((1,5),2),5)==(7,5) and 2*(5-2)==6)
P(r'Reflect $(3,-2)$ in $y=1$, then in $y=-3$. What single transformation is this?',r'$(3,-10)$; translation by $\langle0,-8\rangle$',rh(rh((3,-2),1),-3)==(3,-10) and 2*(-3-1)==-8)
P(r'Reflect $(-4,9)$ in the $x$-axis, then in the $y$-axis. What single transformation is this?',r'$(4,-9)$; $180^\circ$ rotation about the origin',ry(rx((-4,9)))==(4,-9)==rot((-4,9),2))
P(r'Two parallel lines are 14 cm apart. A figure is reflected in one, then in the other. How far does each point move?',r'28 cm',2*14==28)
P(r'Two lines meet at a $48^\circ$ angle. A figure is reflected in one, then in the other. Describe the single transformation.',r'$96^\circ$ rotation about the point where the lines meet',2*48==96)
P(r'Rotate a figure by $120^\circ$, then by $150^\circ$ about the same center. What single rotation is this?',r'$270^\circ$',120+150==270)
M(r'Reflect $(2,5)$ in the $x$-axis. Then translate by $\langle0,3\rangle$. Chen writes: \; $(2,5)\to(2,8)\to(2,-8)$. \; What went wrong? Write the correct answer.',r'Chen did the steps in the wrong order. $(2,5)\to(2,-5)\to(2,-2)$',tr(rx((2,5)),(0,3))==(2,-2) and rx(tr((2,5),(0,3)))==(2,-8))
W(r'Footprints make a glide reflection. The first is at $(0,1)$. Each new one is a translation by $\langle2,0\rangle$ and a reflection in the $x$-axis. Find the next three footprints.',r'$(2,-1)$, $(4,1)$, $(6,-1)$',(lambda g:[g((0,1)),g(g((0,1))),g(g(g((0,1))))])(lambda p:rx(tr(p,(2,0))))==[(2,-1),(4,1),(6,-1)])
W(r'Two mirrors in a kaleidoscope meet at a $45^\circ$ angle. A bead is reflected in one mirror, then in the other. What single rotation gives the same image?',r'a $90^\circ$ rotation about the point where the mirrors meet',2*45==90)
X(r'Reflect $(3,4)$ in the $x$-axis. Then translate by $\langle-5,1\rangle$.',r'$(-2,-3)$',tr(rx((3,4)),(-5,1))==(-2,-3))
X(r'You reflect a point in two parallel lines 7 cm apart. How far does it move?',r'14 cm',2*7==14)
X(r'You reflect a figure in two lines that meet at $20^\circ$. What rotation is it?',r'$40^\circ$',2*20==40)

def reg(n,R_=1.2,st=90): return {c:(R_*cos(rad(st+360*i/n)),R_*sin(rad(st+360*i/n))) for i,c in enumerate('ABCDEFGHIJKL'[:n])}
def shp(p,w=2.6,h=2,**k): return fig('ABCDEFGHIJKLMNOPQRST'[:len(p)],dict(zip('ABCDEFGHIJKLMNOPQRST',p)),w,h,**k)
def sym(p):   # (number of lines, order) found by testing the corners of a closed figure
    n=len(p); cx=sum(q[0] for q in p)/n; cy=sum(q[1] for q in p)/n; q0=[(a-cx,b-cy) for a,b in p]
    same=lambda u: all(any(near(a,c,1e-6) and near(b,d,1e-6) for c,d in q0) for a,b in u)
    order=sum(same([(a*cos(t)-b*sin(t),a*sin(t)+b*cos(t)) for a,b in q0]) for t in (2*pi*k/360 for k in range(360)))
    lines=sum(same([(a*cos(t)+b*sin(t),a*sin(t)-b*cos(t)) for a,b in q0]) for t in (2*pi*k/360 for k in range(360)))
    return (lines,order)
_z=[(0,0),(3,0),(3,1),(5,1),(5,2),(2,2),(2,1),(0,1)]
_plus=[(-3,-.6),(-.6,-.6),(-.6,-1.6),(.6,-1.6),(.6,-.6),(3,-.6),(3,.6),(.6,.6),(.6,1.6),(-.6,1.6),(-.6,.6),(-3,.6)]
_pin=[v for k in range(4) for v in (rot((.5,.5),k),rot((.5,2),k))]
T('16-103',split=2)
R(r'A line of symmetry folds the figure so that the halves match. \; Order: how many times the figure matches itself in one full turn. \; \textbf{Regular polygon, $n$ sides:} $n$ lines, order $n$, smallest turn $\dfrac{360^\circ}{n}$.')
F(r'Describe the symmetry of a regular polygon with 9 sides.',[
 (r'\blk\text{ lines of symmetry}',r'One for each side.'),
 (r'\text{order }\blk',r'It matches this many times in one turn.'),
 (r'\dfrac{360^\circ}{\blk}=\blk^\circ',r'The smallest turn.')],['9','9','9','40'])
P(r'How many lines of symmetry does a regular polygon with 16 sides have? What is its smallest turn?',r'16 lines; $22.5^\circ$',360/16==22.5)
P(r'A regular polygon has a smallest turn of $30^\circ$. How many sides does it have?',r'12 sides',360/30==12)
P(Fg(r'Draw every line of symmetry of this regular pentagon. How many are there? What is its smallest turn?',shp(list(reg(5).values()),3,2.6)),r'5 lines (each goes through a corner and the middle of the opposite side); $72^\circ$',sym(list(reg(5).values()))==(5,5) and 360/5==72)
P(Fg(r'Draw every line of symmetry of this cross. Give the order of its rotational symmetry.',shp(_plus,3.8,2.6)),r'2 lines (across and up the middle); order 2, $180^\circ$',sym(_plus)==(2,2))
P(Fr(r'Describe the symmetry of this figure.',shp(_z,3,1.6),.4),r'0 lines; order 2, $180^\circ$',sym(_z)==(0,2))
P(Fr(r'Describe the symmetry of this figure.',shp(_pin,2.2,2.2),.4),r'0 lines; order 4, $90^\circ$',sym(_pin)==(0,4))
P(r'How many lines of symmetry does a rhombus have, if it is not a square? Name them.',r'2; the two diagonals',sym([(-3,0),(0,-1),(3,0),(0,1)])==(2,2))
P(Fr(r'Describe the symmetry of this isosceles triangle.',shp([(0,0),(2,0),(1,2.4)],2,1.9),.45),r'1 line (through the top corner); no rotational symmetry',sym([(0,0),(2,0),(1,2.4)])==(1,1))
P(r'Which have line symmetry: \; {\large\textsf{\textbf{C, J, U, R}}}?',r'C and U','hand: letter shapes')
P(r'Which have rotational symmetry: \; {\large\textsf{\textbf{N, V, O, K}}}?',r'N and O','hand: letter shapes')
M(Fr(r'Tomas draws a diagonal of this parallelogram. Tomas writes: ``The two triangles are congruent, so the diagonal is a line of symmetry.\textquotedblright{} \; What went wrong? Write the correct answer.',shp([(0,0),(4,0),(5.2,2),(1.2,2)],3.6,1.5,dash=['AC']),.58),r'The triangles are congruent, but folding on the diagonal does not match them. It has 0 lines of symmetry. It has order 2 ($180^\circ$).',sym([(0,0),(4,0),(5.2,2),(1.2,2)])==(0,2))
W(r'A car wheel has 5 equal spokes. What is the smallest turn that makes it look the same? Does a turn of $144^\circ$ match?',r'$72^\circ$; yes, $144^\circ=2(72^\circ)$',360/5==72 and 144==2*72)
W(r'A snowflake has the symmetry of a regular hexagon. How many lines of symmetry does it have? List every turn less than $360^\circ$ that matches.',r'6 lines; $60^\circ$, $120^\circ$, $180^\circ$, $240^\circ$, $300^\circ$',sym(list(reg(6).values()))==(6,6) and list(range(60,360,60))==[60,120,180,240,300])
X(r'How many lines of symmetry does a regular polygon with 15 sides have?',r'15',360/15==24)
X(r'Find the smallest turn of a regular polygon with 18 sides.',r'$20^\circ$',360/18==20)
X(r'How many lines of symmetry does a rectangle 4 by 9 have?',r'2',sym([(0,0),(9,0),(9,4),(0,4)])==(2,2))

T('16-104',split=3)
R(r'Center at the origin: \; $(x,y)\to(kx,ky)$. \; Other center: subtract it, multiply by $k$, add it back. \; $k=\dfrac{\text{image length}}{\text{original length}}$. \; Lengths and perimeter: multiply by $k$. Area: multiply by $k^2$.')
F(r'Dilate $P(6,1)$ by $k=3$. The center is $C(2,3)$.',[
 (r'(6-2,\;1-3)=(\blk,\ \blk)',r'Subtract the center.'),
 (r'(3\cdot4,\;3\cdot(-2))=(\blk,\ \blk)',r'Multiply by 3.'),
 (r"(12+2,\;-6+3)=(\blk,\ \blk)",r"Add the center back. This is $P'$.")],['4','$-2$','12','$-6$','14','$-3$'])
dil((6,1),3,(2,3))==(14,-3) or 1/0
P(r'Dilate $(-3,2)$ by $k=4$. Center: origin.',r'$(-12,8)$',dil((-3,2),4)==(-12,8))
P(r'Dilate $(8,-12)$ by $k=\frac14$. Center: origin.',r'$(2,-3)$',dil((8,-12),Q(1,4))==(2,-3))
P(r'Dilate $(2,-5)$ by $k=-3$. Center: origin.',r'$(-6,15)$',dil((2,-5),-3)==(-6,15))
P(r'Dilate $(7,4)$ by $k=2$. Center: $(3,1)$.',r'$(11,7)$',dil((7,4),2,(3,1))==(11,7))
_t=[(-1,1),(2,1),(1,-2)]
P(Fg(r'Dilate $\triangle ABC$ by $k=2$. Center: origin. Draw the image and give its vertices.',tri(_t,5,.42)),r"$A'(-2,2)$, $B'(4,2)$, $C'(2,-4)$",[dil(p,2) for p in _t]==[(-2,2),(4,2),(2,-4)])
_t=[(4,2),(-4,4),(-2,-4)]; _i=[(2,1),(-2,2),(-1,-2)]
P(Fg(r"The center is the origin. Find the scale factor from $\triangle ABC$ to $\triangle A'B'C'$.",two(_t,_i,5,.42,{"A'":20,"B'":70,"C'":200})),r'$\frac12$',[dil(p,Q(1,2)) for p in _t]==_i)
P(r'Dilate $(-4,6)$ by $k=\frac12$. Center: $(2,-2)$.',r'$(-1,2)$',dil((-4,6),Q(1,2),(2,-2))==(-1,2))
P(r'A length of 24 becomes 18. Find $k$. Is it an enlargement or a reduction?',r'0.75; reduction',18/24==.75)
P(r'A rectangle is 3 by 6. It is dilated by $k=4$. Find the new perimeter and the new area.',r'72 units; 288 square units',2*(12+24)==72 and 12*24==288 and 3*6*4**2==288)
P(r'A figure has perimeter 15 cm and area 12 cm$^2$. It is dilated by $k=3$. Find the new perimeter and area.',r'45 cm; 108 cm$^2$',15*3==45 and 12*3**2==108)
M(r'Dilate $(3,5)$ by $k=2$. The center is $(1,2)$. Ruth writes: \; $(2\cdot3,\;2\cdot5)=(6,10)$. \; What went wrong? Write the correct answer.',r'Ruth used the origin as the center. Subtract $(1,2)$, multiply, add it back: $(2,3)\to(4,6)\to(5,8)$',dil((3,5),2,(1,2))==(5,8))
W(r'A photo slide is 24 mm high and 36 mm wide. On the wall its picture is 1.2 m high. Find $k$ and the width of the picture.',r'$k=50$; 1.8 m',1200/24==50 and 36*50==1800)
W(r'In a dark room, the pupil of an eye widens from 3 mm across to 6 mm across. Find $k$. How many times as much area lets in light?',r'$k=2$; 4 times',Q(6,3)==2 and 2**2==4)
X(r'Dilate $(5,-3)$ by $k=4$. Center: origin.',r'$(20,-12)$',dil((5,-3),4)==(20,-12))
X(r'A length of 10 becomes 4. Find the scale factor $k$.',r'0.4',4/10==.4)
X(r'A figure has area 7. It is dilated by $k=3$. Find the new area.',r'63 square units',7*3**2==63)
