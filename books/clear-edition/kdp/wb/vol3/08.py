from api import *
# ---- tools for vol3/08.py to 13.py. Points are complex numbers, lengths in units of u cm. Marks and labels are drawn from the computed places. ----
import re
from cmath import phase, rect
_api=dict(R=R,F=F,P=P,M=M,W=W,X=X)
_SH={'“':'``','”':"''",'’':"'",'°':r'^\circ ','△':r'\triangle ','∠':r'\angle ','≅':r'\cong ','∥':r'\parallel ','⊥':r'\perp ','→':r'\to ',r'\seg{':r'\overline{',r'\ray{':r'\overrightarrow{',r'\lin{':r'\overleftrightarrow{'}
def fx(s):
    for k,v in _SH.items(): s=s.replace(k,v)
    return s
def R(s): _api['R'](fx(s))
def F(q,steps,blanks): _api['F'](fx(q),[(fx(m),fx(n)) for m,n in steps],[fx(b) for b in blanks])
def P(q,a,c): _api['P'](fx(q),fx(a),c)
def M(q,a,c): _api['M'](fx(q),fx(a),c)
def W(q,a,c): _api['W'](fx(q),fx(a),c)
def X(q,a,c): _api['X'](fx(q),fx(a),c)
def s1(e,v=x): r=solve(e,v); return r[0] if len(r)==1 else r
def cis(d): return rect(1,math.radians(d))
def di(z): return math.degrees(phase(z))%360
def pt(z): z=complex(z); return '%.3f,%.3f'%(z.real+0.0,z.imag+0.0)
def an(V,A,B): d=(di(B-V)-di(A-V))%360; return min(d,360-d)          # size of angle AVB
def col(A,B,C): return abs(((B-A).conjugate()*(C-A)).imag)<1e-9     # on one line
def mid(A,B): return (A+B)/2
def foot(Z,A,B): d=B-A; return A+d*((Z-A)*d.conjugate()).real/abs(d)**2
def meet(A,B,C,D): d=B-A;e=D-C; k=lambda u,v:(u.conjugate()*v).imag; return A+d*k(C-A,e)/k(d,e)
def sss(AB,AC,BC): co=(AB**2+AC**2-BC**2)/(2*AB*AC); return 0j,complex(AB),AC*complex(co,math.sqrt(1-co*co))
def asa(AB,a,b): return 0j,complex(AB),AB*math.sin(math.radians(b))/math.sin(math.radians(a+b))*cis(a)
def area(*Z): return abs(sum((Z[i].conjugate()*Z[(i+1)%len(Z)]).imag for i in range(len(Z))))/2
def fig(*parts,u=1): return r'\begin{tikzpicture}[x=%.3fcm,y=%.3fcm,line width=.75pt,line join=round,font=\small,>={Stealth[length=5pt]}]'%(u,u)+''.join(parts)+r'\end{tikzpicture}'
def pic(*parts,u=1): return r'\par\vspace{4pt}{\centering '+(parts[0] if parts[0].startswith(r'\begin{tikz') else fig(*parts,u=u))+r'\par}'
def side(q,f,w=.56): return r'\begin{minipage}[c]{%.2f\linewidth}\raggedright %s\end{minipage}\hfill\begin{minipage}[c]{%.2f\linewidth}\centering %s\end{minipage}'%(w,q,.97-w,f)
def ln(*Z,st=''): return r'\draw[%s]'%st+'--'.join('(%s)'%pt(z) for z in Z)+';'
def poly(*Z,st=''): return r'\draw[%s]'%st+'--'.join('(%s)'%pt(z) for z in Z)+'--cycle;'
def lin(A,B,e=12): return ln(A,B,st='<->,shorten <=-%dpt,shorten >=-%dpt'%(e,e))
def ray(A,B,e=12): return ln(A,B,st='->,shorten >=-%dpt'%e)
def lb(z,t,d=90,r=2): return r'\path (%s) coordinate[label={[inner sep=1pt,label distance=%.1fpt]%.0f:{%s}}];'%(pt(z),r,d,t)
def at(z,t,o=''): return r'\node[inner sep=1pt,%s] at (%s) {%s};'%(o,pt(z),t)
def dot(z,t='',d=90): return r'\fill (%s) circle(1.6pt);'%pt(z)+(lb(z,'$%s$'%t,d,3) if t else '')
def sl(A,B,t,away=None,r=2):                                          # label on a side, away from the point given
    n=(B-A)*1j
    if away is not None and ((away-A)*n.conjugate()).real>0: n=-n
    return lb(mid(A,B),t,di(n),r)
def tk(A,B,n=1,s=.5):                                                 # tick marks
    d=di(B-A); o=''
    for i in range(n): c=(i-(n-1)/2)*2.4; o+=r'\draw[line width=.7pt] ([shift={(%.1f:%.1fpt)},shift={(%.1f:3pt)}]%s)--([shift={(%.1f:%.1fpt)},shift={(%.1f:-3pt)}]%s);'%(d,c,d+90,pt(A+(B-A)*s),d,c,d+90,pt(A+(B-A)*s))
    return o
def pm(A,B,n=1,s=.5): return ''.join(r'\draw[->,line width=.75pt] ([shift={(%.1f:%.1fpt)}]%s)--([shift={(%.1f:%.1fpt)}]%s);'%(di(B-A),-1+4*i,pt(A+(B-A)*s),di(B-A),3+4*i,pt(A+(B-A)*s)) for i in range(n))  # parallel marks
def ang(V,A,B,t='',r=.42,n=1,R=None):                                 # arcs and a label in angle AVB
    a=di(A-V);w=(di(B-V)-a)%360
    if w>180: a,w=di(B-V),360-w
    o=''.join(r'\draw[line width=.6pt] ([shift={(%.2f:%.2fcm)}]%s) arc[start angle=%.2f,delta angle=%.2f,radius=%.2fcm];'%(a,r+.075*i,pt(V),a,w,r+.075*i) for i in range(n))
    if t: q=R or max(r+.3+.075*(n-1),.27/math.sin(math.radians(w/2))); o+=r'\node[inner sep=0pt] at ([shift={(%.2f:%.2fcm)}]%s) {%s};'%(a+w/2,q,pt(V),t)
    return o
def ra(V,A,B,r=.22): a,b=di(A-V),di(B-V); return r'\draw[line width=.6pt] ([shift={(%.2f:%.2fcm)}]%s)--([shift={(%.2f:%.2fcm)},shift={(%.2f:%.2fcm)}]%s)--([shift={(%.2f:%.2fcm)}]%s);'%(a,r,pt(V),a,r,b,r,pt(V),b,r,pt(V))
def names(Z,s,r=2): c=sum(Z)/len(Z); return ''.join(lb(z,'$%s$'%k,di(z-c),r) for z,k in zip(Z,s))
def tri(Z,s='ABC',st=''): return poly(*Z,st=st)+names(Z,s)
def circ(C,r,st=''): return r'\draw[%s] (%s) circle(%.3f);'%(st,pt(C),r)
def nl(lo,hi,D,u=.5): return fig(ln(lo-.7,hi+.7,st='<->'),''.join(r'\draw[line width=.5pt] (%d,0) +(0,-2pt) -- +(0,2pt);\node[below,font=\scriptsize,inner sep=3pt] at (%d,0) {$%d$};'%(i,i,i) for i in range(lo,hi+1)),''.join(dot(k+0j,v,90) for k,v in D.items()),u=u)
def gr(x0,x1,y0,y1,*parts,u=.4):                                      # coordinate plane with parts on it
    o=r'\draw[black!28,line width=.35pt] (%d,%d) grid[step=1] (%d,%d);\draw[<->,line width=.6pt] (%.1f,0)--(%.1f,0) node[right,inner sep=1pt]{\scriptsize$x$};\draw[<->,line width=.6pt] (0,%.1f)--(0,%.1f) node[above,inner sep=1pt]{\scriptsize$y$};'%(x0,y0,x1,y1,x0-.6,x1+.6,y0-.6,y1+.6)
    o+=''.join(r'\node[below,font=\tiny,inner sep=1.5pt] at (%d,0){$%d$};'%(i,i) for i in range(x0,x1+1) if i%2==0 and i)+''.join(r'\node[left,font=\tiny,inner sep=1.5pt] at (0,%d){$%d$};'%(i,i) for i in range(y0,y1+1) if i%2==0 and i)
    return fig(o,*parts,u=u)
def blank(n=6,u=.32): return pic(gr(-n,n,-n,n,u=u))
def gd(z,t,d=45): return r'\fill (%s) circle(1.8pt);\path (%s) coordinate[label={[fill=white,inner sep=.8pt,font=\footnotesize,label distance=3pt]%d:$%s$}];'%(pt(z),pt(z),d,t)
def cross(th,L,u=1):                                                  # two lines; the angle on the right is th
    a=th/2; pos=[(0,.35+.42/math.sin(math.radians(max(a,24)))),(90,.32+.32/math.sin(math.radians(max(90-a,24)))),(180,.35+.42/math.sin(math.radians(max(a,24)))),(270,.32+.32/math.sin(math.radians(max(90-a,24))))]
    return fig(ln(-1.75*cis(a),1.75*cis(a),st='<->'),ln(-1.75*cis(-a),1.75*cis(-a),st='<->'),*[at(r*cis(d),t) for (d,r),t in zip(pos,L)],u=u)
def lp(th,r,l,sq=False): return fig(ln(-2.1,2.1,st='<->'),ln(0,1.8*cis(th),st='->'),dot(0j),ra(0,1+0j,cis(th)) if sq else '',at((1+.25*cos(math.radians(th/2)))*cis(th/2),r),at((1+.25*sin(math.radians(th/2)))*cis(90+th/2),l))
def split(w,d,right='',left='',s='ABCD',u=1,sq=False):                # ray BD inside angle ABC; angle DBC=d, angle ABC=w
    A,B,C,D=2.1*cis(w),0j,2.2+0j,2.3*cis(d)
    return fig(ray(B,A,10),ray(B,C,10),ray(B,D,10),dot(A,s[0],w+90),dot(B,s[1],250),dot(C,s[2],270),dot(D,s[3],d+90),ra(B,A,C,.2) if sq else '',ang(B,C,D,right,r=.42,R=1.2) if right else '',ang(B,D,A,left,r=.5,R=1.2) if left else '',u=u)
NUM={i:'$%d$'%i for i in range(1,9)}
def trans(th,L=NUM,tilt=0,nm='mnt',par=False,h=1.4):                  # two lines and a transversal, angle 2 = th
    c=1/math.tan(math.radians(th)); a=max(0,.42*c)+.08; b=max(0,-.42*c)+.08; V=[0j,complex(-h*c,-h)]
    l,r=max(1.9,1.8+.7*c),max(1.9,2.0-.7*c); l2,r2=max(1.9,1.8-.7*c),max(1.9,2.0+.7*c)
    o=ln(-l,r,st='<->')+lb(r,'$%s$'%nm[0],0)+ln(V[1]-l2*cis(tilt),V[1]+r2*cis(tilt),st='<->')+lb(V[1]+r2*cis(tilt),'$%s$'%nm[1],0)+ln(V[1]-.8*complex(c,1),.8*complex(c,1),st='<->')+lb(.8*complex(c,1),'$%s$'%nm[2],90)
    if par: o+=pm(complex(r-.6),complex(r))+pm(V[1]+r2-.6,V[1]+r2)
    for i,t in L.items():
        z=V[(i-1)//4]; k=(i-1)%4; q=[(-b,.05,'south east'),(a,.05,'south west'),(-a,-.05,'north east'),(b,-.05,'north west')][k]
        o+=at(z+complex(q[0],q[1]),t,'anchor=%s,inner sep=1.5pt'%q[2])
    return fig(o)
def proof(rows):                                                      # two columns; '_' = a line to write on
    w=lambda t,l: r'\rule[-2pt]{%s}{.4pt}'%l if t=='_' else t
    return r'\par\vspace{3pt}{\small\renewcommand{\arraystretch}{1.6}\begin{tabular}{@{}p{.5\linewidth}@{\hspace{6pt}}>{\raggedright\arraybackslash}p{.44\linewidth}@{}}\textbf{Statement}&\textbf{Reason}\\'+r'\\'.join('%d. %s&%s'%(i+1,w(m,'.4\\linewidth'),w(r,'\\linewidth')) for i,(m,r) in enumerate(rows))+r'\end{tabular}}'
LINES=r'\writelines{%d}'
#--END TOOLS--

T('08-044',split=2)
A,B,C,D=0j,1.5+.4j,3.6+.96j,2.3-.6j
R(r'Name a line with any two of its points, or with one small letter. Name a plane with three points not on one line. A ray starts at its first letter.')
f=fig(lin(0j,4+0j),dot(.3+0j,'A'),dot(1.6+0j,'B'),dot(3.6+0j,'C'))
F(side(r'Use the picture. Name the opposite rays with endpoint $B$. Then name three segments.',f),[
 (r'\ray{BA}\text{ and the ray }B\blk', r'Both start at $B$. They go opposite ways.'),
 (r'\seg{AB},\;\seg{BC},\text{ and the segment }A\blk', r'Pick two endpoints each time.'),
 (r'\text{line }AB=\text{line }BC=\text{line }\blk C', r'Any two points name the line.')], ['$C$','$C$','$A$'])
P(r'Name the line in three ways.'+pic(lin(A,C),lb(C,'$k$',15,14),dot(A,'R',105),dot(B,'S',105),dot(C,'T',105)), r'Any three of $\lin{RS}$, $\lin{ST}$, $\lin{RT}$, $k$ (letters in either order)', col(A,B,C))
P(r'Name three collinear points. Then name three points that are not collinear.'+pic(lin(A,C),dot(A,'E',105),dot(B,'F',105),dot(C,'G',105),dot(D,'H',0)), r'$E$, $F$, $G$ are collinear. $H$ and any two of the others are not.', col(A,B,C) and not col(A,B,D))
q=[0j,3.4+0j,4.4+1.5j,1+1.5j]
P(r'Name the plane in two ways.'+pic(poly(*q,st='fill=black!6'),dot(1.2+.5j,'W',0),dot(2.7+.35j,'X',0),dot(2.3+1.1j,'Y',0),at(3.85+1.27j,'$N$')), r'plane $WXY$, plane $N$', not col(1.2+.5j,2.7+.35j,2.3+1.1j))
P(r'How many different segments can you name with the points $J$, $K$, $L$, $M$? List them.'+pic(ln(0,4.2),*[dot(complex(z),k) for z,k in ((0,'J'),(1.1,'K'),(2.6,'L'),(4.2,'M'))]), r'6: $\seg{JK}$, $\seg{JL}$, $\seg{JM}$, $\seg{KL}$, $\seg{KM}$, $\seg{LM}$', comb(4,2)==6)
P(r'Use the picture in Problem 4. Is $\ray{KL}$ the same as $\ray{KM}$? Why?', r'Yes. Same endpoint $K$, same direction.', (2.6-1.1)*(4.2-1.1)>0)
P(r'Use the picture in Problem 4. Is $\ray{LM}$ the same as $\ray{ML}$? Why?', r'No. They have different endpoints.', 'hand: words')
P(r'Points $P$, $Q$, $R$ are on a line in that order. Draw them. Then name the opposite rays with endpoint $Q$.', r'$\ray{QP}$ and $\ray{QR}$', 'hand: drawing')
P(r'Draw three points that are not collinear. Draw every line through two of them. How many lines are there?', r'3 lines', comb(3,2)==3)
P(r'Walls $U$ and $V$ of a room meet. The walls are parts of planes. What shape is the intersection of the two planes?', r'a line', 'hand: a postulate')
P(r'Six points, no three collinear. How many lines go through two of them?', r'$5+4+3+2+1=15$', comb(6,2)==15==5+4+3+2+1)
M(r'A student looks at the picture and writes: “The ray is $\ray{HG}$.” What went wrong? Write the correct name.'+pic(ray(0j,3+0j,20),dot(0j,'G'),dot(2.2+0j,'H')), r'The endpoint must come first. The ray starts at $G$: $\ray{GH}$.', 'hand: words')
W(r"A camera stand has 3 legs. A table has 4 legs. On rough ground, which one never wobbles? Use the word \emph{plane} in your answer."+LINES%2, r'The stand. The ends of its 3 legs are three noncollinear points, so they lie in exactly one plane. A 4th point may not be in that plane.', 'hand: a postulate')
W(r'Eight towns, no three on one straight line. A company runs one straight cable between each two towns. How many cables is that?', r'$7+6+5+4+3+2+1=28$ cables', comb(8,2)==28)
X(r'How many endpoints does a segment have?', r'2', 'hand: a definition')
X(r'Which point is the endpoint of $\ray{TV}$?', r'$T$', 'hand: a definition')
X(r'Four points, no three collinear. How many lines join two of them?', r'6', comb(4,2)==6)

T('08-045',split=3)
R(r'Distance: subtract the coordinates and take the absolute value, $AB=|a-b|$. If $B$ is between $A$ and $C$, then $AB+BC=AC$. A midpoint makes two equal halves.')
f=fig(ln(0,4.6),dot(0j,'A'),dot(4.6*17/30+0j,'B'),dot(4.6+0j,'C'),lb(4.6*8.5/30,'$3x+2$',270),lb(4.6*23.5/30,'$2x+3$',270))
F(side(r'$B$ is between $A$ and $C$, and $AC=30$. Find $x$, $AB$, and $BC$.',f),[
 (r'(3x+2)+(2x+3)=\blk', r'Part $+$ part $=$ whole.'),
 (r'\blk\,x+5=30', r'Combine like terms.'),
 (r'x=\blk', r'Subtract 5. Divide by 5.'),
 (r'AB=3(5)+2=\blk,\quad BC=2(5)+3=\blk', r'Check: the parts add to 30.')], ['30','5','5','17','13'])
P(r'Find $AB$.'+pic(nl(-4,4,{-3:'A',2:'B'},.55)), r'5', abs(-3-2)==5)
P(r'Find $CD$.'+pic(nl(-9,0,{-8:'C',-2:'D'},.55)), r'6', abs(-8+2)==6)
P(r'Is $\seg{EF}\cong\seg{FG}$? Show both lengths.'+pic(nl(-6,6,{-5:'E',1:'F',6:'G'},.5)), r'No. $EF=6$ and $FG=5$', abs(-5-1)==6 and abs(1-6)==5)
P(r'$B$ is between $A$ and $C$. $AB=14$ and $BC=19$. Find $AC$.', r'33', 14+19==33)
P(r'$B$ is between $A$ and $C$. $AC=41$ and $BC=16$. Find $AB$.', r'25', 41-16==25)
v=s1((2*x+3)+(4*x-5)-34)
P(r'$AC=34$. Find $x$, $AB$, and $BC$.'+pic(ln(0,5),dot(0j,'A'),dot(5*15/34+0j,'B'),dot(5+0j,'C'),lb(5*7.5/34,'$2x+3$',270),lb(5*24.5/34,'$4x-5$',270)), r'$x=6$, $AB=15$, $BC=19$', v==6 and 2*v+3==15 and 4*v-5==19)
P(r'$M$ is the midpoint of $\seg{AB}$ and $AB=25$. Find $AM$.', r'12.5', Q(25,2)==12.5)
P(r'Find the coordinate of the midpoint of the segment from $-9$ to $3$. Mark it.'+pic(nl(-10,4,{-9:'A',3:'B'},.46)), r'$-3$', Q(-9+3,2)==-3)
v=s1(4*x-7-(2*x+5))
P(r'$M$ is the midpoint of $\seg{JK}$. Find $JK$.'+pic(ln(0,4.4),dot(0j,'J'),dot(2.2+0j,'M'),dot(4.4+0j,'K'),tk(0j,2.2+0j),tk(2.2+0j,4.4+0j),lb(1.1,'$4x-7$',270,6),lb(3.3,'$2x+5$',270,6)), r'$x=6$, $JK=34$', v==6 and 4*v-7==17 and 2*17==34)
P(r'$A$ is at $-6$. The midpoint $M$ of $\seg{AB}$ is at $1$. Find the coordinate of $B$.', r'8', Q(-6+8,2)==1)
M(r'$C$ is at $-7$ and $D$ is at $4$. A student writes $CD=|-7+4|=3$. What went wrong? Write the correct answer.', r'The student added the coordinates. Subtract: $CD=|-7-4|=11$.', abs(-7-4)==11 and abs(-7+4)==3)
W(r'A gas station is on a straight highway between two towns 78 miles apart. It is 2 times as far from the first town as from the second. How far is it from each town?', r'52 miles from the first, 26 miles from the second', s1(2*x+x-78)==26)
W(r'A 96-inch shelf needs a bracket at the midpoint of each half. How far is each bracket from the nearer end?', r'Each half is 48 in., so 24 in.', Q(96,4)==24)
X(r'$A$ is at $-6$ and $B$ is at $7$. Find $AB$.', r'13', abs(-6-7)==13)
X(r'$B$ is between $A$ and $C$. $AB=9$, $AC=22$. Find $BC$.', r'13', 22-9==13)
X(r'Find the coordinate of the midpoint of the segment from $-5$ to $9$.', r'2', Q(-5+9,2)==2)

def D2(p,q): return sp.sqrt((q[0]-p[0])**2+(q[1]-p[1])**2)
def MD(p,q): return (Q(p[0]+q[0],2),Q(p[1]+q[1],2))
T('08-046',split=3)
R(r'Midpoint: average the $x$\kern.5pt’s and average the $y$\kern.5pt’s. \; Distance: $d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}$. \; Other endpoint: double the midpoint, then subtract the endpoint you know.'.replace('’',"'"))
F(side(r'Find the midpoint and the length of $\seg{AB}$ for $A(-2,1)$ and $B(4,5)$.',gr(-3,5,-1,6,ln(-2+1j,4+5j),gd(-2+1j,'A',135),gd(4+5j,'B',45),u=.36)),[
 (r'x:\;\dfrac{-2+4}{2}=\blk\qquad y:\;\dfrac{1+5}{2}=\blk', r'Average the $x$\kern.5pt'+"'s. Average the $y$'s."),
 (r'd=\sqrt{(4-(-2))^2+(5-1)^2}=\sqrt{\blk+16}', r'Subtract. Then square each one.'),
 (r'd=\sqrt{\blk}=2\sqrt{\blk}', r'Take out the perfect square 4.')], ['1','3','36','52','13'])
P(r'Find the midpoint: $(3,8)$ and $(9,2)$', r'$(6,5)$', MD((3,8),(9,2))==(6,5))
P(r'Find the midpoint: $(-5,3)$ and $(1,-9)$', r'$(-2,-3)$', MD((-5,3),(1,-9))==(-2,-3))
P(r'Find the midpoint: $(-4,7)$ and $(3,2)$', r'$\left(-\frac12,\frac92\right)$', MD((-4,7),(3,2))==(Q(-1,2),Q(9,2)))
P(r'$M(3,1)$ is the midpoint of $\seg{AB}$. $A$ is $(-1,4)$. Find $B$.', r'$(7,-2)$', MD((-1,4),(7,-2))==(3,1))
P(r'$M(-1,2)$ is the midpoint of $\seg{CD}$. $D$ is $(5,-3)$. Find $C$.', r'$(-7,7)$', MD((5,-3),(-7,7))==(-1,2))
P(r'Find the distance: $(2,3)$ and $(7,15)$', r'13', D2((2,3),(7,15))==13)
P(r'Find the distance: $(-3,-1)$ and $(5,5)$', r'10', D2((-3,-1),(5,5))==10)
P(r'Find the distance: $(-2,4)$ and $(1,-2)$', r'$3\sqrt5$', D2((-2,4),(1,-2))==3*sp.sqrt(5))
P(r'Use the graph. Find the midpoint and the length of $\seg{RS}$.'+pic(gr(-5,4,-3,4,ln(-4-2j,2+3j),gd(-4-2j,'R',180),gd(2+3j,'S',45),u=.36)), r'midpoint $\left(-1,\frac12\right)$; length $\sqrt{61}$', MD((-4,-2),(2,3))==(-1,Q(1,2)) and D2((-4,-2),(2,3))==sp.sqrt(61))
P(r'Draw the triangle $A(-4,-1)$, $B(4,-1)$, $C(0,2)$. Find the three sides. Is it isosceles?'+blank(5), r'$AC=5$, $BC=5$, $AB=8$. Yes, two sides are equal.', D2((-4,-1),(0,2))==D2((4,-1),(0,2))==5 and D2((-4,-1),(4,-1))==8)
M(r'Find the distance between $(1,2)$ and $(4,6)$. A student writes $d=3+4=7$. What went wrong? Write the correct answer.', r'The student did not square and take the root. $d=\sqrt{3^2+4^2}=\sqrt{25}=5$', D2((1,2),(4,6))==5)
W(r'On a hospital map, 1 unit is 1 mile. A helicopter flies in a straight line from $(2,1)$ to $(17,9)$. How far does it fly?', r'17 miles', D2((2,1),(17,9))==17)
W(r'Two phone towers are at $(-6,4)$ and $(10,12)$ on a map. A repair truck parks at the midpoint. Where is the truck?', r'$(2,8)$', MD((-6,4),(10,12))==(2,8))
X(r'Find the midpoint of $(-1,6)$ and $(7,-2)$.', r'$(3,2)$', MD((-1,6),(7,-2))==(3,2))
X(r'Find the distance between $(0,3)$ and $(8,-3)$.', r'10', D2((0,3),(8,-3))==10)
X(r'$M(2,2)$ is the midpoint of $\seg{AB}$. $A$ is $(5,0)$. Find $B$.', r'$(-1,4)$', MD((5,0),(-1,4))==(2,2))

def cl(d): return 'acute' if d<90 else 'right' if d==90 else 'obtuse' if d<180 else 'straight'
T('08-047',split=3)
R(r'The vertex is the \textbf{middle} letter. Acute: less than $90°$. Obtuse: between $90°$ and $180°$. If $D$ is inside $∠ABC$, then $\ma{ABD}+\ma{DBC}=\ma{ABC}$. A bisector makes two equal halves.'.replace(r'\ma',r'm∠ '))
F(side(r'$m∠ABC=100°$. $m∠ABD=(3x+4)°$ and $m∠DBC=(2x+6)°$. Find both parts.',split(100,42)),[
 (r'(3x+4)+(2x+6)=\blk', r'Part $+$ part $=$ whole.'),
 (r'5x+\blk=100', r'Combine like terms.'),
 (r'x=\blk', r'Subtract. Then divide by 5.'),
 (r'm∠ABD=\blk°,\quad m∠DBC=\blk°', r'Put $x$ back. Check that they add to 100.')], ['100','10','18','58','42'])
P(r'Classify the angles: $17°$, \; $90°$, \; $156°$', r'acute, right, obtuse', [cl(d) for d in (17,90,156)]==['acute','right','obtuse'])
Z=0j
P(r'Name the angle in three ways. Then classify it.'+pic(ray(Z,2.4+0j),ray(Z,2*cis(125)),dot(Z,'K',250),dot(1.9+0j,'L',270),dot(1.5*cis(125),'J',35),ang(Z,1+0j,cis(125),'$125°$')), r'$∠JKL$, $∠LKJ$, $∠K$; obtuse', cl(an(Z,1+0j,cis(125)))=='obtuse')
P(r'Find $m∠ABC$.'+pic(split(71,29,'$29°$','$42°$')), r'$71°$', 29+42==71)
P(r'$m∠ABC=128°$. Find $m∠ABD$.'+pic(split(128,53,'$53°$','?')), r'$75°$', 128-53==75)
v=s1((4*x+5)+(3*x+1)-90)
P(r'$∠ABC$ is a right angle. Find both parts.'+pic(split(90,37,r'\scriptsize$(3x+1)°$',r'\scriptsize$(4x+5)°$',u=1.25).replace(':1.20cm',':1.55cm')), r'$x=12$; $53°$ and $37°$', v==12 and 4*v+5==53 and 3*v+1==37)
v=s1((2*x+15)+(5*x-10)-145)
P(r'$D$ is inside $∠ABC$. $m∠ABC=145°$, $m∠ABD=(2x+15)°$, $m∠DBC=(5x-10)°$. Find both parts.', r'$x=20$; $55°$ and $90°$', v==20 and 2*v+15==55 and 5*v-10==90)
P(r'$\ray{BD}$ bisects $∠ABC$ and $m∠ABC=97°$. Find $m∠ABD$.', r'$48.5°$', 97/2==48.5)
P(r'$\ray{KM}$ bisects $∠JKL$ and $m∠JKM=64°$. Find $m∠JKL$. Classify $∠JKL$.', r'$128°$; obtuse', cl(2*64)=='obtuse' and 2*64==128)
v=s1(6*x-7-(4*x+9))
P(r'$\ray{BD}$ bisects $∠ABC$. $m∠ABD=(6x-7)°$, $m∠DBC=(4x+9)°$. Find $m∠ABC$.', r'$x=8$; $82°$', v==8 and 2*(6*v-7)==82)
P(r'$∠ABC$ is a straight angle. $\ray{BE}$ makes $m∠EBC=46°$, and $\ray{BD}$ bisects $∠ABE$. Find $m∠ABD$.'+pic(ln(-2.2,2.2,st='<->'),ray(Z,1.9*cis(46),6),ray(Z,1.9*cis(113),6),dot(Z,'B',270),dot(-1.8+0j,'A',270),dot(1.8+0j,'C',270),dot(1.6*cis(46),'E',0),dot(1.6*cis(113),'D',180),ang(Z,1+0j,cis(46),'$46°$'),ang(Z,cis(46),cis(113),r=.32),ang(Z,cis(113),-1+0j,r=.32)), r'$m∠ABE=134°$, so $m∠ABD=67°$', (180-46)/2==67)
M(r'$\ray{BD}$ bisects $∠ABC$ and $m∠ABD=38°$. A student writes $m∠ABC=19°$. What went wrong? Write the correct answer.', r'$38°$ is one half, not the whole. $m∠ABC=2(38°)=76°$', 2*38==76 and 38/2==19)
W(r'A laptop screen is open to $115°$. A student pushes it back $20°$ more. What is the angle now? Is it acute or obtuse?', r'$135°$; obtuse', 115+20==135 and cl(135)=='obtuse')
W(r'A clock shows 4:00. Find the angle between the hands. Classify it.', r'$4\times 30°=120°$; obtuse', 4*Q(360,12)==120 and cl(120)=='obtuse')
X(r'Classify an angle of $93°$.', r'obtuse', cl(93)=='obtuse')
X(r'$\ray{BD}$ bisects $∠ABC$. $m∠ABC=54°$. Find $m∠ABD$.', r'$27°$', 54/2==27)
X(r'An angle has vertex $T$ and sides through $S$ and $U$. Name it with 3 letters.', r'$∠STU$ or $∠UTS$', 'hand: a definition')

T('08-048',split=3)
R(r'Complementary: add to $90°$. Supplementary or linear pair: add to $180°$. Vertical angles are \textbf{equal}.')
F(side(r'Find $x$ and all four angles.',cross(62,[r'\scriptsize$(4x-2)°$','',r'\scriptsize$(3x+14)°$',''],1.15)),[
 (r'4x-2=3x+\blk', r'Vertical angles are equal.'),
 (r'x=\blk', r'Subtract $3x$. Add 2.'),
 (r'4(16)-2=\blk°', r'Check: $3(16)+14$ gives the same number.'),
 (r'180°-62°=\blk°', r'Linear pair. The four angles: 62, 118, 62, 118.')], ['14','16','62','118'])
P(r'Find the complement and the supplement of $47°$.', r'$43°$ and $133°$', 90-47==43 and 180-47==133)
P(r'Find the complement of $(x+10)°$.', r'$(80-x)°$', expand(90-(x+10)-(80-x))==0)
P(r'Find $m∠1$.'+pic(lp(74,'$74°$','$1$')), r'$106°$', 180-74==106)
P(r'Find $m∠1$, $m∠2$, and $m∠3$.'+pic(cross(48,['$48°$','$1$','$2$','$3$'])), r'$m∠1=132°$, $m∠2=48°$, $m∠3=132°$', 180-48==132)
v=s1(2*x+(3*x+5)-90)
P(r'Two angles are complementary: $(2x)°$ and $(3x+5)°$. Find both.', r'$x=17$; $34°$ and $56°$', v==17 and 3*v+5==56)
v=s1((2*x+12)+(4*x-6)-180)
P(r'Find $x$ and both angles.'+pic(lp(70,r'\scriptsize$(2x+12)°$',r'\scriptsize$(4x-6)°$')), r'$x=29$; $70°$ and $110°$', v==29 and 2*v+12==70 and 4*v-6==110)
v=s1(5*x+8-(8*x-31))
P(r'Two vertical angles measure $(5x+8)°$ and $(8x-31)°$. Find $x$ and both measures.', r'$x=13$; both $73°$', v==13 and 5*v+8==73==8*v-31)
P(r'Two supplementary angles are in the ratio $4:5$. Find both.', r'$80°$ and $100°$', Q(180,9)*4==80 and Q(180,9)*5==100)
P(r'An angle is $24°$ more than its complement. Find the angle.', r'$57°$', s1(x-(90-x)-24)==57)
P(r'The supplement of an angle is five times its complement. Find the angle.', r'$67.5°$', s1(180-x-5*(90-x))==Q(135,2))
M(r'Two lines cross. One angle is $(3x)°$ and the angle next to it is $(x+20)°$. A student writes $3x=x+20$, so $x=10$. What went wrong? Write the correct value of $x$.'+pic(cross(60,[r'\footnotesize$(x+20)°$',r'\footnotesize$(3x)°$','',''])), r'The angles are a linear pair, not vertical. $3x+(x+20)=180$, so $x=40$.', s1(4*x+20-180)==40 and 3*40==120)
W(r'A wheelchair ramp makes a $4°$ angle with the ground. What angle does the ramp make with the ground on its other side (the linear pair)?', r'$176°$', 180-4==176)
W(r'A carpenter cuts two boards to make a $90°$ corner of a picture frame. One board is cut at $45°$. What is the other cut? What if the first cut is $38°$?', r'$45°$; $52°$', 90-45==45 and 90-38==52)
X(r'Find the supplement of $113°$.', r'$67°$', 180-113==67)
X(r'Vertical angles measure $(2x+9)°$ and $41°$. Find $x$.', r'$x=16$', s1(2*x+9-41)==16)
X(r'A linear pair measures $(3x)°$ and $(6x)°$. Find both angles.', r'$60°$ and $120°$', s1(9*x-180)==20)

def dg(n): return n*(n-3)//2
def reg(n,r=1,t=90): return [r*cis(t+360*i/n) for i in range(n)]
def ticked(Z): return ''.join(tk(Z[i],Z[(i+1)%len(Z)]) for i in range(len(Z)))
T('08-049',split=3)
R(r'Count the sides to name it. Concave: a corner points inward. Regular: all sides equal \textbf{and} all angles equal. A polygon with $n$ sides has $\frac{n(n-3)}{2}$ diagonals.')
F(side(r'Name this regular polygon. Each side is 5 cm. Find the perimeter and the number of diagonals.',fig(poly(*reg(6,1.05,0),st='fill=black!6'),ticked(reg(6,1.05,0)),sl(reg(6,1.05,0)[4],reg(6,1.05,0)[5],'5 cm',0j,3))),[
 (r'\text{\blkl}', r'It has 6 sides.'),
 (r'P=\blk\times 5=\blk\text{ cm}', r'Number of sides $\times$ side length'),
 (r'\dfrac{6(6-3)}{2}=\dfrac{\blk}{2}=\blk', r'Diagonals')], ['hexagon','6','30','18','9'])
P(r'Name the polygon. Is it convex or concave?'+pic(poly(0j,2.2+0j,2.2+1.5j,1.1+.6j,0+1.5j,st='fill=black!6')), r'pentagon; concave', len([0,1,2,3,4])==5 and an(1.1+.6j,2.2+1.5j,1.5j)<180)
P(r'Name the polygon. Is it convex or concave?'+pic(poly(0j,2+0j,2.7+.8j,2.3+1.6j,.6+1.7j,-.3+.9j,st='fill=black!6')), r'hexagon; convex', all((((b-a).conjugate()*(c-b)).imag>0) for a,b,c in (lambda Z:[(Z[i-2],Z[i-1],Z[i]) for i in range(6)])([0j,2+0j,2.7+.8j,2.3+1.6j,.6+1.7j,-.3+.9j])))
P(r'Is this figure a polygon? Why?'+pic(r'\draw (0,0)--(2.4,0)--(2.4,1) arc[start angle=0,end angle=180,x radius=1.2,y radius=.7]--cycle;'), r'No. One side is curved.', 'hand: a definition')
P(r'All sides are equal. The angles are $60°$ and $120°$. Is the figure regular? Why?'+pic(*(lambda Z:[poly(*Z,st='fill=black!6'),ticked(Z),ang(Z[0],Z[1],Z[3],r'\footnotesize$60°$',r=.3,R=.62),ang(Z[1],Z[2],Z[0],r'\footnotesize$120°$',r=.2,R=.5)])([0j,1.7+0j,1.7+1.7*cis(60),1.7*cis(60)])), r'No. The angles are not all equal.', 60!=120)
P(r'A regular nonagon has side 4 in. Find the perimeter.', r'36 in.', 9*4==36)
P(r'A regular pentagon has perimeter 62 cm. Find the side length.', r'12.4 cm', Q(62,5)==Q('12.4'))
v=s1(7*x-9-(4*x+6))
P(r'A regular octagon has sides $7x-9$ and $4x+6$. Find $x$ and the perimeter.', r'$x=5$; side 26; perimeter 208', v==5 and 7*v-9==26==4*v+6 and 8*26==208)
P(r'Draw all the diagonals of this heptagon. How many are there?'+pic(poly(*reg(7,1.25))), r'14', dg(7)==14)
P(r'How many diagonals does a polygon with 20 sides have?', r'170', dg(20)==170)
P(r'A polygon has 27 diagonals. How many sides does it have?', r'9', dg(9)==27)
M(r'A student says, “A rectangle has four equal angles, so every rectangle is regular.” What went wrong? Draw a rectangle that is not regular.', r'Regular needs equal sides too. For example, a 2 by 5 rectangle is not regular.', 2!=5)
W(r'Each cell of a honeycomb is a regular hexagon. One side of a cell is 3.1 mm. Find the perimeter of one cell.', r'18.6 mm', 6*Q('3.1')==Q('18.6'))
W(r'Eight teams are at a soccer tournament. Each team plays each other team once. Draw the teams as corners of an octagon. Count the sides and the diagonals. How many games are there?', r'$8+20=28$ games', 8+dg(8)==28==comb(8,2))
X(r'How many diagonals does a polygon with 11 sides have?', r'44', dg(11)==44)
X(r'A regular hexagon has perimeter 45 cm. Find the side length.', r'7.5 cm', Q(45,6)==7.5)
X(r'Name the polygon with 10 sides.', r'decagon', 'hand: a definition')

T('08-050',split=3)
R(r'Rectangle: $P=2\ell+2w$, $A=\ell w$. Triangle: $A=\frac12 bh$. Circle: $C=2\pi r$, $A=\pi r^2$. Perimeter uses cm. Area uses cm$^2$.')
F(side(r'Find the circumference and the area, exactly.',fig(circ(0j,1.1),ln(-1.1,1.1),dot(0j),lb(.1+0j,'22 cm',90,2))),[
 (r'r=22\div 2=\blk\text{ cm}', r'The radius is half of the diameter.'),
 (r'C=2\pi(\blk)=\blk\,\pi\text{ cm}', r'$C=2\pi r$'),
 (r'A=\pi(11)^2=\blk\,\pi\text{ cm}^2', r'Square the radius first.')], ['11','11','22','121'])
P(r'A rectangle is 14 ft by 6.5 ft. Find $P$ and $A$.', r'$P=41$ ft; $A=91$ ft$^2$', 2*14+2*6.5==41 and 14*6.5==91)
Z=(0j,4+0j,1.4+1.8j)
P(r'Find the area of the triangle.'+pic(poly(*Z),ln(Z[2],foot(Z[2],Z[0],Z[1]),st='densely dashed'),ra(1.4+0j,Z[2],Z[1]),lb(2+0j,'20 m',270),lb(1.4+.8j,'9 m',0),), r'90 m$^2$', Q(1,2)*20*9==90 and near(1.8/4,9/20))
Z=(0j,3.0+0j,1.25j)
P(r'Find the area and the perimeter.'+pic(poly(*Z),ra(*Z),sl(Z[0],Z[1],'12 in.',Z[2]),sl(Z[0],Z[2],'5 in.',Z[1]),sl(Z[1],Z[2],'13 in.',Z[0])), r'$A=30$ in.$^2$; $P=30$ in.', 5*12/2==30 and 5**2+12**2==13**2 and 5+12+13==30)
P(r'A circle has radius 8 m. Find $C$ and $A$, exactly and to two decimals.', r'$C=16\pi\approx 50.27$ m; $A=64\pi\approx 201.06$ m$^2$', round(16*pi,2)==50.27 and round(64*pi,2)==201.06)
P(r'A circle has circumference $26\pi$ cm. Find the radius and the area.', r'$r=13$ cm; $A=169\pi$ cm$^2$', 2*13==26 and 13**2==169)
P(r'A circle has area $144\pi$ ft$^2$. Find the circumference.', r'$24\pi$ ft', 2*math.isqrt(144)==24)
P(r'A triangle has area 63 cm$^2$ and height 9 cm. Find the base.', r'14 cm', Q(1,2)*14*9==63)
v=s1(2*(x+5)+2*x-38)
P(r'A rectangle has perimeter 38 m. The length is 5 m more than the width. Find the area.', r'12 m by 7 m; 84 m$^2$', v==7 and v*(v+5)==84)
P(r'Draw the triangle $(-4,-2)$, $(2,-2)$, $(2,3)$. Find the area and the perimeter.'+blank(5), r'$A=15$ square units; $P=11+\sqrt{61}$ units', area(-4-2j,2-2j,2+3j)==15 and D2((-4,-2),(2,3))==sp.sqrt(61))
P(r'Find the shaded area, exactly and to two decimals.'+pic(r'\fill[black!18] (0,0) rectangle (3.6,1.8);\fill[white] (1.8,.9) circle(.9);\draw (0,0) rectangle (3.6,1.8);\draw (1.8,.9) circle(.9);',lb(1.8+0j,'12 cm',270),lb(3.6+.9j,'6 cm',0)), r'$72-9\pi\approx 43.73$ cm$^2$', round(72-9*pi,2)==43.73)
M(r'A circle has diameter 10 cm. A student writes $A=\pi(10)^2=100\pi$ cm$^2$. What went wrong? Write the correct answer.', r'The student used the diameter. $r=5$ cm, so $A=25\pi$ cm$^2$.', Q(10,2)**2==25)
W(r'A bicycle wheel has diameter 26 in. How far does the bicycle move in 100 turns of the wheel? Round to the nearest foot.', r'$2600\pi$ in. $\approx 681$ ft', round(2600*pi/12)==681)
W(r'A room is 14 ft by 11 ft. New floor costs \$4.50 for each square foot. Find the cost.', r'\$693', 14*11*Q(9,2)==693)
X(r'A circle has radius 9 cm. Find the area exactly.', r'$81\pi$ cm$^2$', 9**2==81)
X(r'A rectangle has area 84 m$^2$ and width 7 m. Find the perimeter.', r'38 m', 2*(84//7)+2*7==38)
X(r'A triangle has base 15 in. and height 8 in. Find the area.', r'60 in.$^2$', 15*8/2==60)
