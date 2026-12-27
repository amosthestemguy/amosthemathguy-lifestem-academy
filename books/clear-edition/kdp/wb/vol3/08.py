from api import *
# ---- tools for vol3/08.py to 13.py. Points are complex numbers, lengths in units of u cm. Marks and labels are drawn from the computed places. ----
import re
from cmath import phase, rect
_api=dict(R=R,F=F,P=P,M=M,W=W,X=X)
_SH={'°':r'^\circ ','△':r'\triangle ','∠':r'\angle ','≅':r'\cong ','∥':r'\parallel ','⊥':r'\perp ','→':r'\to ',r'\seg{':r'\overline{',r'\ray{':r'\overrightarrow{',r'\lin{':r'\overleftrightarrow{'}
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
def pic(*parts,u=1): return r'\par\vspace{4pt}{\centering '+fig(*parts,u=u)+r'\par}'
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
    o=r'\draw[black!28,line width=.35pt] (%d,%d) grid (%d,%d);\draw[<->,line width=.6pt] (%.1f,0)--(%.1f,0) node[right,inner sep=1pt]{\scriptsize$x$};\draw[<->,line width=.6pt] (0,%.1f)--(0,%.1f) node[above,inner sep=1pt]{\scriptsize$y$};'%(x0,y0,x1,y1,x0-.6,x1+.6,y0-.6,y1+.6)
    o+=''.join(r'\node[below,font=\tiny,inner sep=1.5pt] at (%d,0){$%d$};'%(i,i) for i in range(x0,x1+1) if i%2==0 and i)+''.join(r'\node[left,font=\tiny,inner sep=1.5pt] at (0,%d){$%d$};'%(i,i) for i in range(y0,y1+1) if i%2==0 and i)
    return fig(o,*parts,u=u)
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
    return r'\par\vspace{3pt}{\small\renewcommand{\arraystretch}{1.5}\begin{tabular}{@{}p{.5\linewidth}@{\hspace{6pt}}>{\raggedright\arraybackslash}p{.44\linewidth}@{}}\textbf{Statement}&\textbf{Reason}\\'+r'\\'.join('%d. %s&%s'%(i+1,w(m,'.4\\linewidth'),w(r,'\\linewidth')) for i,(m,r) in enumerate(rows))+r'\end{tabular}}'
LINES=r'\writelines{%d}'
#--END TOOLS--

T('08-044',split=2)
A,B,C,D=0j,1.5+.4j,3.6+.96j,2.3-.6j
R(r'Name a line with any two of its points, or with one small letter. Name a plane with three points not on one line. A ray starts at its first letter.')
f=fig(lin(0j,4+0j),dot(.3+0j,'A'),dot(1.6+0j,'B'),dot(3.6+0j,'C'))
F(side(r'Use the picture. Name the opposite rays with endpoint $B$. Then name three segments.',f),[
 (r'\ray{BA}\text{ and }\ray{B\blk}', r'Both start at $B$. They go opposite ways.'),
 (r'\seg{AB},\;\seg{BC},\;\seg{A\blk}', r'Pick two endpoints each time.'),
 (r'\text{one line: }\lin{AB}=\lin{BC}=\lin{\blk C}', r'Any two points name the line.')], ['$C$','$C$','$A$'])
P(r'Name the line in three ways.'+pic(lin(A,C),lb(C,'$k$',15,14),dot(A,'R',105),dot(B,'S',105),dot(C,'T',105)), r'Any three of $\lin{RS}$, $\lin{ST}$, $\lin{RT}$, $k$ (letters in either order)', col(A,B,C))
P(r'Name three collinear points. Then name three points that are not collinear.'+pic(lin(A,C),dot(A,'E',105),dot(B,'F',105),dot(C,'G',105),dot(D,'H',0)), r'$E$, $F$, $G$ are collinear. $H$ and any two of the others are not.', col(A,B,C) and not col(A,B,D))
q=[0j,3.4+0j,4.4+1.5j,1+1.5j]
P(r'Name the plane in two ways.'+pic(poly(*q,st='fill=black!6'),dot(1.2+.5j,'W',0),dot(2.7+.35j,'X',0),dot(2.3+1.1j,'Y',0),at(3.85+1.27j,'$N$')), r'plane $WXY$, plane $N$', not col(1.2+.5j,2.7+.35j,2.3+1.1j))
P(r'How many different segments can you name with the points $J$, $K$, $L$, $M$? List them.'+pic(ln(0,4.2),*[dot(complex(z),k) for z,k in ((0,'J'),(1.1,'K'),(2.6,'L'),(4.2,'M'))]), r'6: $\seg{JK}$, $\seg{JL}$, $\seg{JM}$, $\seg{KL}$, $\seg{KM}$, $\seg{LM}$', comb(4,2)==6)
P(r'Use the picture in Problem 4. Is $\ray{KL}$ the same as $\ray{KM}$? Why?', r'Yes. Same endpoint $K$, same direction.', (2.6-1.1)*(4.2-1.1)>0)
P(r'Use the picture in Problem 4. Is $\ray{LM}$ the same as $\ray{ML}$? Why?', r'No. They have different endpoints.', 'hand: words')
P(r'Points $P$, $Q$, $R$ are on a line in that order. Draw them. Then name the opposite rays with endpoint $Q$.', r'$\ray{QP}$ and $\ray{QR}$', 'hand: drawing')
P(r'Draw three points that are not collinear. Draw every line through two of them. How many lines are there?', r'3 lines', comb(3,2)==3)
z=[0j,3+0j,2.5+1.6j,.4+1.4j]
P(r'Walls $U$ and $V$ of a room meet. The walls are parts of planes. What shape is the intersection of the two planes?', r'a line', 'hand: a postulate')
P(r'Six points, no three collinear. How many lines go through two of them?', r'$5+4+3+2+1=15$', comb(6,2)==15==5+4+3+2+1)
M(r'A student looks at the picture and writes: ``The ray is $\ray{HG}$.\!\!\;\!\!'' What went wrong? Write the correct name.'+pic(ray(0j,3+0j,20),dot(0j,'G'),dot(2.2+0j,'H')), r'The endpoint must come first. The ray starts at $G$: $\ray{GH}$.', 'hand: words')
W(r'A camera stand (tripod) has 3 legs. A table has 4 legs. On a floor that is not flat, which one never wobbles? Use the word ``plane.\!\!\;\!\!'''.replace(r'.\!\!\;\!\!',".''")[:-1] if False else r"A camera stand has 3 legs. A table has 4 legs. On rough ground, which one never wobbles? Use the word \emph{plane} in your answer."+LINES%2, r'The stand. The ends of its 3 legs are three noncollinear points, so they lie in exactly one plane. A 4th point may not be in that plane.', 'hand: a postulate')
W(r'Eight towns, no three on one straight line. A company runs one straight cable between each two towns. How many cables is that?', r'$7+6+5+4+3+2+1=28$ cables', comb(8,2)==28)
X(r'How many endpoints does a segment have?', r'2', 'hand: a definition')
X(r'Which point is the endpoint of $\ray{TV}$?', r'$T$', 'hand: a definition')
X(r'Four points, no three collinear. How many lines join two of them?', r'6', comb(4,2)==6)
