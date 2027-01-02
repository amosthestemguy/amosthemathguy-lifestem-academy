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

def rt(b,a,lb='',la='',lc='',w=4.2,h=2.1,vert='',ang={}):   # right angle at C, A at the left
    return fig('ACB',{'A':(0,0),'C':(b,0),'B':(b,a)},w,h,{k:v for k,v in {'AC':lb,'CB':la,'AB':lc}.items() if v},vert,['ACB'],ang)
def al(p,q,lab={},mid={},w=5.2,h=2.2,vert=''):               # altitude CD to the hypotenuse AB
    H=sqrt(p*q); return fig('ABC',{'A':(0,0),'B':(p+q,0),'C':(p,H),'D':(p,0)},w,h,lab,vert,['ACB','BDC'],seg=['CD'],mid=mid,vd={'D':-90})
ds=lambda d: sin(rad(d)); dc=lambda d: cos(rad(d)); dt=lambda d: tan(rad(d))
D=r'^\circ'
def ok2(v,u): return near(float(v),float(u))

T('14-085',split=3)
R(r'In a right triangle, $a^2+b^2=c^2$. \; $c$ is always the hypotenuse, the side opposite the right angle. \; To find $c$, \textbf{add} the squares. To find a leg, \textbf{subtract}.')
F(r'The hypotenuse is 20 and one leg is 16. Find the other leg.',[
 (r'a^2+16^2=\blk^2',r'The hypotenuse goes in for $c$.'),
 (r'a^2=400-\blk=\blk',r'Square both numbers. Subtract.'),
 (r'a=\sqrt{\blk}=\blk',r'Take the positive square root.')],['20','256','144','144','12'])
P(Fg(r'Find $c$.',rt(21,20,'$21$','$20$','$c$')),r'29',20**2+21**2==29**2)
P(Fg(r'Find $c$. Give the exact value.',rt(6,3,'$6$','$3$','$c$')),r'$3\sqrt5$',ok2(3*sqrt(5),sqrt(3**2+6**2)))
P(Fg(r'Find $b$.',rt(35,12,'$b$','$12$','$37$')),r'35',12**2+35**2==37**2)
P(Fg(r'Find $a$. Give the exact value.',rt(6,sqrt(28),'$6$','$a$','$8$')),r'$2\sqrt7$',ok2(2*sqrt(7),sqrt(8**2-6**2)))
P(r'Use a triple. The legs are 24 and 32. Find the hypotenuse.',r'40 (3-4-5, times 8)',(24,32,40)==(3*8,4*8,5*8) and 24**2+32**2==40**2)
P(r'Use a triple. The hypotenuse is 52 and one leg is 20. Find the other leg.',r'48 (5-12-13, times 4)',52**2-20**2==48**2)
P(r'A rectangle is 6 by 10. Find the exact length of its diagonal.',r'$2\sqrt{34}$',ok2(2*sqrt(34),math.hypot(6,10)))
P(Fr(r'Find the height $h$ and the area.',fig('ABC',{'A':(-7,0),'B':(7,0),'C':(0,24),'D':(0,0)},3.4,2.6,{'AC':'$25$','BC':'$25$'},'',['BDC'],seg=['CD'],mid={'CD':('$h$',1,.55),'AD':('$7$',-1,.5),'DB':('$7$',-1,.5)}),.45),r'$h=24$; area 168 square units',7**2+24**2==25**2 and Q(14*24,2)==168)
P(r'An isosceles triangle has base 18 and legs 15. Find its height and its area.',r'height 12; area 108 square units',9**2+12**2==15**2 and 18*12/2==108)
P(r'The legs of a right triangle are $x$ and $x+3$. The hypotenuse is 15. Find both legs.',r'9 and 12',[v for v in solve(x**2+(x+3)**2-15**2,x) if v>0]==[9])
M(r'The legs of a right triangle are 4 and 7. Ravi writes: \; $c=\sqrt{4^2+7^2}=4+7=11$. \; What went wrong? Write the correct answer.',r'The square root of a sum is not the sum of the square roots. Add the squares first: $c=\sqrt{16+49}=\sqrt{65}\approx 8.1$',rn(sqrt(4**2+7**2),'8.1') and 4**2+7**2==65)
W(r'The size of a TV is the length of its diagonal. A screen is 48 in.\ wide and 27 in.\ tall. What size is the TV, to the nearest inch?',r'55 in. ($\sqrt{3033}\approx55.1$)',rn(math.hypot(48,27),'55') and 48**2+27**2==3033 and rn(sqrt(3033),'55.1'))
W(r'A 10 ft ladder leans on a wall. Its foot is 2.5 ft from the wall. How high does it reach, to the nearest tenth of a foot?',r'9.7 ft',rn(sqrt(10**2-2.5**2),'9.7'))
X(r'The legs of a right triangle are 12 and 35. Find the hypotenuse.',r'37',12**2+35**2==37**2)
X(r'A right triangle has hypotenuse 10 and leg 5. Find the other leg exactly.',r'$5\sqrt3$',ok2(5*sqrt(3),sqrt(10**2-5**2)))
X(r'A rectangle is 10 by 24. Find its diagonal.',r'26',10**2+24**2==26**2)

def cls(*s):
    a,b,c=sorted(s)
    if a+b<=c: return 'none'
    d=a*a+b*b-c*c; return 'right' if near(d,0) else 'acute' if d>0 else 'obtuse'
T('14-086',split=3)
R(r'Let $c$ be the \textbf{longest} side. First check: the two shorter sides must add to more than $c$. Then compare: \; $a^2+b^2=c^2$: \textbf{right}. \; $a^2+b^2>c^2$: \textbf{acute}. \; $a^2+b^2<c^2$: \textbf{obtuse}.')
F(r'Classify the triangle with sides 6, 9 and 11.',[
 (r'6+9=\blk>11',r'The lengths make a triangle.'),
 (r'6^2+9^2=36+81=\blk',r'Square the two shorter sides. Add.'),
 (r'11^2=\blk',r'Square the longest side.'),
 (r'\blk<121 \;\longrightarrow\; \blkl',r'Compare. Write acute, right or obtuse.')],['15','117','121','117','obtuse'])
P(r'Is it a right triangle? \; 10, 24, 26',r'yes ($676=676$)',10**2+24**2==676==26**2)
P(r'Is it a right triangle? \; 8, 9, 13',r'no ($145\neq169$)',8**2+9**2==145 and 13**2==169)
P(r'Is it a right triangle? \; 5, $\sqrt{11}$, 6',r'yes ($36=36$)',5**2+11==6**2)
P(r'Is it a right triangle? \; 37, 12, 35',r'yes ($1369=1369$)',12**2+35**2==1369==37**2)
P(r'Classify the triangle: \; 7, 9, 11',r'acute ($130>121$)',cls(7,9,11)=='acute' and 7**2+9**2==130)
P(r'Classify the triangle: \; 4, 7, 9',r'obtuse ($65<81$)',cls(4,7,9)=='obtuse' and 4**2+7**2==65)
P(r'Classify the triangle: \; 4, 6, 11',r'not a triangle ($4+6<11$)',cls(4,6,11)=='none')
P(r'A triangle has sides 5, 12 and $x$. The longest side is $x$, a whole number. For which $x$ is the triangle obtuse?',r'14, 15, 16',[k for k in range(13,40) if cls(5,12,k)=='obtuse']==[14,15,16])
P(r'The sides 5, 7 and $x$ make a right triangle. Find every value of $x$.',r'$x=\sqrt{74}$ or $x=2\sqrt6$',cls(5,7,sqrt(74))=='right' and cls(5,7,2*sqrt(6))=='right' and 2*sqrt(6)<7)
P(Fr(r'Is $\triangle ABC$ a right triangle? If yes, where is the right angle?',cgrid(0,8,0,7,.4,'ABC',{'A':(1,1),'B':(7,3),'C':(6,6)}),.42),r'yes ($40+10=50$); at $B$',6**2+2**2==40 and 1+3**2==10 and 5**2+5**2==50 and 40+10==50)
M(r'The sides are 7, 10 and 5. Lin writes: \; $7^2+10^2=149$ and $5^2=25$. $149>25$, so the triangle is acute. \; What went wrong? Write the correct answer.',r'$c$ must be the longest side, 10. $5^2+7^2=74<100$, so the triangle is obtuse.',cls(7,10,5)=='obtuse' and 25+49==74)
W(r'A builder marks 90 cm along one wall and 120 cm along the other. The marks are 148 cm apart. Is the corner square? If not, is the angle more or less than $90^\circ$?',r'No: $90^2+120^2=22{,}500$ and $148^2=21{,}904$. The angle is less than $90^\circ$.',90**2+120**2==22500 and 148**2==21904)
W(r'Euclid proved this converse in his \emph{Elements}, Book I, Proposition 48. Use it to decide: do the sides 28, 45 and 53 make a right angle?',r'yes ($784+2025=2809=53^2$)',28**2==784 and 45**2==2025 and 784+2025==53**2==2809)
X(r'Classify the triangle with sides 6, 7 and 10.',r'obtuse ($85<100$)',cls(6,7,10)=='obtuse' and 36+49==85)
X(r'Is a triangle with sides 16, 30 and 34 a right triangle?',r'yes ($1156=1156$)',16**2+30**2==1156==34**2)
X(r'Classify the triangle with sides 9, 10 and 12.',r'acute ($181>144$)',cls(9,10,12)=='acute' and 81+100==181)

T('14-087',split=2)
R(r'The altitude goes from the right angle to the hypotenuse. \; $\text{altitude}^2=\text{piece}\times\text{piece}$. \; $\text{leg}^2=\text{touching piece}\times\text{whole hypotenuse}$. \; $\text{altitude}=\dfrac{\text{leg}\times\text{leg}}{\text{hypotenuse}}$.')
F(Fr(r'The pieces of the hypotenuse are 3 and 9. Find the altitude $h$ and the leg $x$ that touches 3.',al(3,9,{'AC':'$x$'},{'AD':('$3$',-1,.5),'DB':('$9$',-1,.5),'CD':('$h$',1,.5)},4.8,2),.55),[
 (r'h^2=3\cdot\blk=\blk',r'Piece $\times$ piece.'),
 (r'h=3\sqrt3',r'$27=9\cdot3$'),
 (r'\text{whole}=3+9=\blk',r'Add the pieces.'),
 (r'x^2=3\cdot\blk=36,\quad x=\blk',r'Touching piece $\times$ whole hypotenuse.')],['9','27','12','12','6'])
P(r'Find the geometric mean of 7 and 63.',r'21',7*63==21**2)
P(r'Find the geometric mean of 6 and 21.',r'$3\sqrt{14}$',ok2(3*sqrt(14),sqrt(6*21)))
P(Fg(r'Find $h$.',al(4,25,{},{'AD':('$4$',-1,.5),'DB':('$25$',-1,.5),'CD':('$h$',1,.5)})),r'10',4*25==10**2)
P(Fg(r'Find $x$.',al(3,12,{},{'AD':('$3$',-1,.5),'DB':('$x$',-1,.5),'CD':('$6$',1,.5)})),r'12',Q(6**2,3)==12)
P(r'The altitude to the hypotenuse is 14. One piece of the hypotenuse is 7. Find the whole hypotenuse.',r'35',Q(14**2,7)+7==35)
P(Fr(r'The whole hypotenuse is 45. Find $x$.',al(5,40,{'AC':'$x$'},{'AD':('$5$',-1,.5)},4.2,2.1),.36),r'15',5*45==15**2)
P(r'A leg is 10. The piece of the hypotenuse that touches it is 4. Find the whole hypotenuse.',r'25',Q(10**2,4)==25)
P(r'The pieces of the hypotenuse are 2 and 6. Find both legs.',r'4 and $4\sqrt3$',2*8==4**2 and ok2(4*sqrt(3),sqrt(6*8)))
P(r'The legs are 20 and 21. Find the altitude to the hypotenuse, to the nearest tenth.',r'$\frac{420}{29}\approx14.5$',20*21==420 and 20**2+21**2==29**2 and rn(Q(420,29),'14.5'))
P(r'The legs are 18 and 24. Find the two pieces of the hypotenuse and the altitude.',r'pieces 10.8 and 19.2; altitude 14.4',18**2+24**2==30**2 and near(18**2/30,10.8) and near(24**2/30,19.2) and near(18*24/30,14.4))
M(r'The pieces of the hypotenuse are 4 and 5. For the leg $x$ that touches 4, Sofia writes: \; $x^2=4\cdot5=20$. \; What went wrong? Write the correct answer.',r'Piece $\times$ piece gives the altitude. For a leg, use the whole hypotenuse: $x^2=4\cdot9=36$, so $x=6$.',4*(4+5)==6**2)
W(Fr(r'Mei holds a square corner at the top of a 2 m pole. One edge points to the far side of a stream. The other edge points to the ground 0.5 m behind the pole. How wide is the stream, $w$?',al(.5,8,{},{'AD':('$0.5$',-1,.5),'DB':('$w$',-1,.5),'CD':('$2$',1,.45)},7.2,2),.48),r'$2^2=0.5w$; $w=8$ m',near(2**2/.5,8))
X(r'Find the geometric mean of 3 and 48.',r'12',3*48==12**2)
X(r'The pieces of the hypotenuse are 7 and 28. Find the altitude.',r'14',7*28==14**2)
X(r'Legs 9 and 40. Find the altitude to the hypotenuse, to the nearest tenth.',r'8.8',9**2+40**2==41**2 and rn(360/41,'8.8'))

T('14-088',split=3)
R(r'\textbf{$45^\circ$-$45^\circ$-$90^\circ$:} \; hypotenuse $=$ leg $\cdot\sqrt2$. \qquad \textbf{$30^\circ$-$60^\circ$-$90^\circ$:} \; hypotenuse $=2\cdot$ short leg; \; long leg $=$ short leg $\cdot\sqrt3$. \; The short leg is opposite $30^\circ$. Find it first.')
F(r'The long leg of a $30^\circ$-$60^\circ$-$90^\circ$ triangle is 21. Find the short leg $x$ and the hypotenuse $z$.',[
 (r'x\sqrt3=\blk',r'Short leg $\cdot\sqrt3$ = long leg.'),
 (r'x=\dfrac{21}{\sqrt3}=\dfrac{21\sqrt3}{\blk}=\blk\sqrt3',r'Multiply top and bottom by $\sqrt3$.'),
 (r'z=2\cdot7\sqrt3=\blk\sqrt3',r'Double the short leg.')],['21','3','7','14'])
P(Fg(r'Find $y$.',rt(8,8,'$8$','','$y$',ang={'CAB':'$45'+D+'$'})),r'$8\sqrt2$',ok2(8*sqrt(2),math.hypot(8,8)))
P(Fg(r'Find $x$.',rt(1,1,'$x$','','$14$',ang={'CAB':'$45'+D+'$'})),r'$7\sqrt2$',ok2(7*sqrt(2),14/sqrt(2)))
P(r'The leg of a $45^\circ$-$45^\circ$-$90^\circ$ triangle is $5\sqrt2$. Find the hypotenuse.',r'10',near(5*sqrt(2)*sqrt(2),10))
P(Fg(r'Find $y$ and $z$.',rt(sqrt(3),1,'$y$','$9$','$z$',ang={'CAB':'$30'+D+'$'})),r'$y=9\sqrt3$, $z=18$',ok2(9*sqrt(3),9/dt(30)) and near(18,9/ds(30)))
P(r'$30^\circ$-$60^\circ$-$90^\circ$, hypotenuse 22. Find both legs.',r'11 and $11\sqrt3$',near(22*ds(30),11) and ok2(11*sqrt(3),22*dc(30)))
P(r'$30^\circ$-$60^\circ$-$90^\circ$, long leg $4\sqrt3$. Find the other two sides.',r'short leg 4, hypotenuse 8',near(4*sqrt(3)*dt(30),4) and near(4*sqrt(3)/dc(30),8))
P(r'$30^\circ$-$60^\circ$-$90^\circ$, long leg 18. Find the other two sides.',r'short leg $6\sqrt3$, hypotenuse $12\sqrt3$',ok2(6*sqrt(3),18*dt(30)) and ok2(12*sqrt(3),18/dc(30)))
P(r'A square has diagonal 10. Find its side and its area.',r'side $5\sqrt2$; area 50 square units',ok2(5*sqrt(2),10/sqrt(2)) and 10*10/2==50)
P(r'An equilateral triangle has side 8. Find its height and its area.',r'height $4\sqrt3$; area $16\sqrt3$ square units',ok2(4*sqrt(3),sqrt(8**2-4**2)) and ok2(16*sqrt(3),8*sqrt(48)/2))
P(r'An equilateral triangle has height 12. Find its side.',r'$8\sqrt3$',ok2(8*sqrt(3),12/ds(60)))
M(r'The long leg of a $30^\circ$-$60^\circ$-$90^\circ$ triangle is 10. Omar writes: \; short leg $=10\div2=5$. \; What went wrong? Write the correct answer.',r'The short leg is half of the \emph{hypotenuse}, not half of the long leg. Short leg $=\dfrac{10}{\sqrt3}=\dfrac{10\sqrt3}{3}$',ok2(10*sqrt(3)/3,10*dt(30)))
W(r'A baseball diamond is a square with sides of 90 ft. How far is it from home plate straight to second base? Give the exact value and the nearest foot.',r'$90\sqrt2\approx127$ ft',ok2(90*sqrt(2),math.hypot(90,90)) and rn(90*sqrt(2),'127'))
W(r'A loading ramp makes a $30^\circ$ angle with the ground. Its top is 4 ft high. How long is the ramp? How much ground does it cover, to the nearest tenth?',r'ramp 8 ft; ground $4\sqrt3\approx6.9$ ft',near(4/ds(30),8) and rn(4/dt(30),'6.9') and ok2(4*sqrt(3),4/dt(30)))
X(r'A $45^\circ$-$45^\circ$-$90^\circ$ triangle has leg 6. Find the hypotenuse.',r'$6\sqrt2$',ok2(6*sqrt(2),math.hypot(6,6)))
X(r'A $30^\circ$-$60^\circ$-$90^\circ$ triangle has hypotenuse 24. Find both legs.',r'12 and $12\sqrt3$',near(24*ds(30),12) and ok2(12*sqrt(3),24*dc(30)))
X(r'Find the exact diagonal of a square with side 12.',r'$12\sqrt2$',ok2(12*sqrt(2),math.hypot(12,12)))

T('14-089',split=3)
R(r'$\tan A=\dfrac{\text{opposite}}{\text{adjacent}}$. \; Know the angle: use $\tan$ to find a leg. \; Know both legs: use $\tan^{-1}$ to find the angle. \; Set the calculator to \textbf{degrees}.')
F(r'The angle is $41^\circ$ and the opposite leg is 18. Find the adjacent leg $x$ to the nearest tenth.',[
 (r'\tan 41^\circ=\dfrac{\blk}{x}',r'Opposite over adjacent.'),
 (r'x\cdot\tan41^\circ=\blk',r'Multiply both sides by $x$.'),
 (r'x=\dfrac{18}{\tan41^\circ}\approx\blk',r'Divide by $\tan41^\circ$. Round at the end.')],['18','18','20.7'])
rn(18/dt(41),'20.7') or 1/0
P(Fg(r'Find $\tan A$ and $\tan B$.',rt(40,9,'$40$','$9$','$41$',w=5,vert='ABC')),r'$\tan A=\frac{9}{40}$, $\tan B=\frac{40}{9}$',9**2+40**2==41**2)
P(r'The opposite leg is 12 and the hypotenuse is 20. Find $\tan\theta$.',r'$\frac34$',Q(12,math.isqrt(20**2-12**2))==Q(3,4))
P(Fg(r'Find $x$ to the nearest tenth.',rt(14,14*dt(36),'$14$','$x$',ang={'CAB':'$36'+D+'$'})),r'10.2',rn(14*dt(36),'10.2'))
P(r'The angle is $58^\circ$ and the adjacent leg is 9. Find the opposite leg to the nearest tenth.',r'14.4',rn(9*dt(58),'14.4'))
P(Fg(r'Find $x$ to the nearest tenth.',rt(17/dt(48),17,'$x$','$17$',h=2.4,ang={'CAB':'$48'+D+'$'})),r'15.3',rn(17/dt(48),'15.3'))
P(r'The angle is $25^\circ$ and the opposite leg is 10. Find the adjacent leg to the nearest tenth.',r'21.4',rn(10/dt(25),'21.4'))
P(Fg(r'Find $m\angle A$ to the nearest tenth.',rt(11,6,'$11$','$6$',h=1.8,vert='A')),r'$28.6^\circ$',rn(deg(atan(6/11)),'28.6'))
P(r'The opposite leg is 15 and the adjacent leg is 8. Find the angle to the nearest tenth.',r'$61.9^\circ$',rn(deg(atan(15/8)),'61.9'))
P(r'A path rises 3 m over a run of 20 m. Find its angle to the nearest tenth.',r'$8.5^\circ$',rn(deg(atan(3/20)),'8.5'))
P(r'From the top of a 60 m cliff, the angle of depression to a boat is $25^\circ$. How far is the boat from the bottom of the cliff, to the nearest tenth?',r'128.7 m',rn(60/dt(25),'128.7'))
M(r'The angle is $50^\circ$ and the adjacent leg is 12. For the opposite leg $x$, Kwame writes: \; $x=\dfrac{12}{\tan50^\circ}\approx10.1$. \; What went wrong? Write the correct answer.',r'$\tan50^\circ=\frac{x}{12}$, so multiply by 12, not divide: $x=12\tan50^\circ\approx14.3$',rn(12*dt(50),'14.3') and rn(12/dt(50),'10.1'))
W(r'Priya stands 40 m from a building, with eyes 1.6 m above the ground. The angle of elevation to the top is $48^\circ$. How tall is the building, to the nearest tenth?',r'46.0 m ($40\tan48^\circ+1.6$)',rn(40*dt(48)+1.6,'46.0'))
W(r'Luis is 6 ft tall. The shadow of Luis is 10 ft long. Find the angle of elevation of the sun to the nearest tenth.',r'$31.0^\circ$',rn(deg(atan(6/10)),'31.0'))
X(r'Opposite leg 9, adjacent leg 15. Find $\tan\theta$.',r'$\frac35$',Q(9,15)==Q(3,5))
X(r'The angle is $35^\circ$, the adjacent leg is 20. Find the opposite leg (nearest tenth).',r'14.0',rn(20*dt(35),'14.0'))
X(r'Opposite leg 4, adjacent leg 7. Find the angle to the nearest tenth.',r'$29.7^\circ$',rn(deg(atan(4/7)),'29.7'))

T('14-090',split=3)
R(r'\textbf{SOH-CAH-TOA:} \; $\sin A=\dfrac{\text{opp}}{\text{hyp}}$, \; $\cos A=\dfrac{\text{adj}}{\text{hyp}}$, \; $\tan A=\dfrac{\text{opp}}{\text{adj}}$. \; Pick the ratio with the side you know and the side you want. \; $\sin\theta=\cos(90^\circ-\theta)$.')
F(r'The angle is $38^\circ$ and the opposite leg is 14. Find the hypotenuse $x$ to the nearest tenth.',[
 (r'\sin38^\circ=\dfrac{\blk}{x}',r'Opposite and hypotenuse: use sine.'),
 (r'x\cdot\sin38^\circ=\blk',r'Multiply both sides by $x$.'),
 (r'x=\dfrac{14}{\sin38^\circ}\approx\blk',r'Divide by $\sin38^\circ$.')],['14','14','22.7'])
rn(14/ds(38),'22.7') or 1/0
P(Fg(r'Find $\sin A$, $\cos A$ and $\tan A$.',rt(35,12,'$35$','$12$','$37$',w=4.8,vert='ABC')),r'$\sin A=\frac{12}{37}$, $\cos A=\frac{35}{37}$, $\tan A=\frac{12}{35}$',12**2+35**2==37**2)
P(r'$\cos A=\frac{20}{29}$. Find $\sin A$.',r'$\frac{21}{29}$',29**2-20**2==21**2)
P(Fg(r'Find $x$ to the nearest tenth.',rt(dc(32),ds(32),'','$x$','$25$',ang={'CAB':'$32'+D+'$'})),r'13.2',rn(25*ds(32),'13.2'))
P(Fg(r'Find $x$ to the nearest tenth.',rt(dc(55),ds(55),'$x$','','$18$',h=2.4,ang={'CAB':'$55'+D+'$'})),r'10.3',rn(18*dc(55),'10.3'))
P(r'Find the exact value of $\sin60^\circ$.',r'$\frac{\sqrt3}{2}$',near(ds(60),sqrt(3)/2))
P(r'The angle is $62^\circ$ and the adjacent leg is 7. Find the hypotenuse to the nearest tenth.',r'14.9',rn(7/dc(62),'14.9'))
P(r'The opposite leg is 9 and the hypotenuse is 16. Find the angle to the nearest tenth.',r'$34.2^\circ$',rn(deg(asin(9/16)),'34.2'))
P(r'The adjacent leg is 6 and the hypotenuse is 13. Find the angle to the nearest tenth.',r'$62.5^\circ$',rn(deg(acos(6/13)),'62.5'))
P(r'Write $\sin22^\circ$ as a cosine.',r'$\cos68^\circ$',near(ds(22),dc(68)))
P(r'$\cos(3x)^\circ=\sin36^\circ$ and $(3x)^\circ$ is acute. Find $x$.',r'$x=18$',solve(3*x+36-90,x)==[18] and near(dc(54),ds(36)))
M(r'The legs are 6 and 8. Angle $A$ is opposite 6. Hana writes: \; $\sin A=\dfrac68=\dfrac34$. \; What went wrong? Write the correct answer.',r'8 is the adjacent leg, so $\frac68$ is $\tan A$. The hypotenuse is 10: $\sin A=\frac{6}{10}=\frac35$',6**2+8**2==10**2 and Q(6,10)==Q(3,5))
W(r'A ski run is 800 m long and drops at $17^\circ$ below the horizontal. How far down does it go, to the nearest meter?',r'$800\sin17^\circ\approx234$ m',rn(800*ds(17),'234'))
W(r'A ladder is safe at an angle of about $75^\circ$ with the ground. How far from the wall should the foot of a 16 ft ladder be, to the nearest tenth?',r'$16\cos75^\circ\approx4.1$ ft',rn(16*dc(75),'4.1'))
X(r'Opposite leg 20, hypotenuse 52. Find $\sin\theta$ in lowest terms.',r'$\frac{5}{13}$',Q(20,52)==Q(5,13))
X(r'The angle is $50^\circ$, the hypotenuse is 12. Find the adjacent leg (nearest tenth).',r'7.7',rn(12*dc(50),'7.7'))
X(r'$\sin x=\cos15^\circ$ and $x$ is acute. Find $x$.',r'$75^\circ$',near(ds(75),dc(15)))

def sol(a=None,b=None,c=None,A=None):   # solve a right triangle
    if A is not None:
        c=c if c else a/ds(A) if a else b/dc(A)
        a=c*ds(A); b=c*dc(A)
    else:
        a=a if a else sqrt(c*c-b*b); b=b if b else sqrt(c*c-a*a); c=math.hypot(a,b); A=deg(atan(a/b))
    return dict(a=a,b=b,c=c,A=A,B=90-A)
def isol(d,**k): return all(rn(d[i],v) for i,v in k.items())
T('14-091',split=3)
R(r'$C$ is the right angle. $a$ is opposite $A$ and $b$ is opposite $B$. \; \textbf{Two sides known:} use $a^2+b^2=c^2$, then an inverse ratio. \; \textbf{One side and one angle known:} subtract from $90^\circ$, then use sin, cos or tan. \; Round decimals to the nearest tenth.')
F(r'Solve the triangle: $a=11$, $c=20$.',[
 (r'b^2=20^2-11^2=\blk,\quad b\approx\blk',r'A leg, so subtract.'),
 (r'\sin A=\dfrac{\blk}{20}',r'Opposite and hypotenuse: sine.'),
 (r'm\angle A\approx\blk^\circ',r'Use the $\sin^{-1}$ key.'),
 (r'm\angle B\approx90^\circ-33.4^\circ=\blk^\circ',r'The acute angles add to $90^\circ$.')],['279','16.7','11','33.4','56.6'])
(20**2-11**2==279 and isol(sol(a=11,c=20),b='16.7',A='33.4',B='56.6')) or 1/0
P(r'One acute angle of a right triangle is $48.5^\circ$. Find the other acute angle.',r'$41.5^\circ$',90-48.5==41.5)
P(Fg(r'Solve the triangle.',rt(6,8,'$6$','$8$','$c$',h=2.4,vert='ABC')),r'$c=10$, $m\angle A\approx53.1^\circ$, $m\angle B\approx36.9^\circ$',isol(sol(a=8,b=6),c='10',A='53.1',B='36.9'))
P(r'Solve: $a=20$, $b=21$.',r'$c=29$, $m\angle A\approx43.6^\circ$, $m\angle B\approx46.4^\circ$',20**2+21**2==29**2 and isol(sol(a=20,b=21),A='43.6',B='46.4'))
P(r'Solve: $a=14$, $c=50$.',r'$b=48$, $m\angle A\approx16.3^\circ$, $m\angle B\approx73.7^\circ$',50**2-14**2==48**2 and isol(sol(a=14,c=50),A='16.3',B='73.7'))
P(r'Solve: $b=7$, $c=11$.',r'$a=6\sqrt2\approx8.5$, $m\angle A\approx50.5^\circ$, $m\angle B\approx39.5^\circ$',ok2(6*sqrt(2),sqrt(11**2-7**2)) and isol(sol(b=7,c=11),a='8.5',A='50.5',B='39.5'))
P(Fg(r'Solve the triangle.',rt(dc(33),ds(33),'$b$','$a$','$24$',vert='ABC',ang={'CAB':'$33'+D+'$'})),r'$m\angle B=57^\circ$, $a\approx13.1$, $b\approx20.1$',isol(sol(c=24,A=33),B='57',a='13.1',b='20.1'))
P(r'Solve: $m\angle A=45^\circ$, $c=12$. Give exact values.',r'$m\angle B=45^\circ$, $a=b=6\sqrt2$',ok2(6*sqrt(2),12*ds(45)))
P(r'Solve: $m\angle A=58^\circ$, $a=15$.',r'$m\angle B=32^\circ$, $b\approx9.4$, $c\approx17.7$',isol(sol(a=15,A=58),B='32',b='9.4',c='17.7'))
P(r'Solve: $m\angle A=22^\circ$, $b=30$.',r'$m\angle B=68^\circ$, $a\approx12.1$, $c\approx32.4$',isol(sol(b=30,A=22),B='68',a='12.1',c='32.4'))
P(r'An isosceles triangle has sides 13, 13 and 10. Find its three angles. (Draw the height first.)',r'$67.4^\circ$, $67.4^\circ$, $45.2^\circ$',rn(deg(acos(5/13)),'67.4') and rn(180-2*deg(acos(5/13)),'45.2'))
M(r'$m\angle A=50^\circ$ and $a=6$. Diego writes: \; $c=6\sin50^\circ\approx4.6$. \; How can you tell this is wrong? Write the correct answer.',r'The hypotenuse must be longer than a leg, and $4.6<6$. $\sin50^\circ=\frac6c$, so $c=\dfrac{6}{\sin50^\circ}\approx7.8$',rn(6/ds(50),'7.8') and rn(6*ds(50),'4.6'))
W(r'Planes often come down to a runway at a $3^\circ$ angle. A plane is 3,000 ft high. How far is it from the runway, measured along the ground? Round to the nearest hundred feet.',r'$\dfrac{3000}{\tan3^\circ}\approx57{,}200$ ft',round(3000/dt(3),-2)==57200)
W(r'A 50 ft wire goes from the top of a 45 ft tower to the ground. Find its angle with the ground and its distance from the tower.',r'$64.2^\circ$; 21.8 ft',rn(deg(asin(45/50)),'64.2') and rn(sqrt(50**2-45**2),'21.8'))
X(r'$C$ is a right angle, $a=12$, $b=5$. Find $c$ and $m\angle A$ (nearest tenth).',r'$c=13$, $m\angle A\approx67.4^\circ$',isol(sol(a=12,b=5),c='13',A='67.4'))
X(r'$C$ is a right angle, $m\angle A=28^\circ$, $c=10$. Find $a$ and $b$ (nearest tenth).',r'$a\approx4.7$, $b\approx8.8$',isol(sol(c=10,A=28),a='4.7',b='8.8'))
X(r'$C$ is a right angle, $a=9$, $c=18$. Find $m\angle A$.',r'$30^\circ$',near(deg(asin(9/18)),30))
