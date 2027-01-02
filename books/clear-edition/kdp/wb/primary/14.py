from api import *
# ---- NL: new line under the question, lined up with it.  BIG: larger boxes for the whole sheet (goes in F) ----
NL=r'\par\vspace{8pt}\hangindent=1.9em\hangafter=0\noindent '
BIG=r'\renewcommand{\wbblank}{\raisebox{-5pt}{\fboxsep0pt\fboxrule.6pt\fbox{\rule{0pt}{19pt}\rule{40pt}{0pt}}}}'
D=r'^\circ'
# ---- pictures: black and grey, drawn to scale; u = cm on paper for each unit ----
def tk(s,o=''): return r'\begin{tikzpicture}[font=\small,line join=round,step=1,%s]%s\end{tikzpicture}'%(o,s)
def pc(s,u=1,o=''): return r'\par\vspace{5pt}{\centering '+tk(s,'x=%gcm,y=%gcm,%s'%(u,u,o))+r'\par}'
def si(q,f): return r'\begin{minipage}[c]{.5\linewidth}\raggedright '+q+r'\end{minipage}\hfill\begin{minipage}[c]{.46\linewidth}'+f.replace(r'\vspace{5pt}','',1)+r'\end{minipage}'
CB=r'\renewcommand{\wbblank}{\raisebox{-5pt}{\fboxsep0pt\fboxrule.6pt\fbox{\rule{0pt}{19pt}\rule{25pt}{0pt}}}}'
def sm(q,f): return r'\begin{minipage}[t]{.52\linewidth}\raggedright '+q+r'\strut\end{minipage}\hfill\begin{minipage}[t]{.36\linewidth}\vspace{-6pt}'+f.replace(r'\vspace{5pt}','',1)+r'\end{minipage}'
def poly(pts,g=12,o='thick'): return r'\draw[%s,fill=black!%d] '%(o,g)+'--'.join('(%.4g,%.4g)'%p for p in pts)+'--cycle;'
def nd(x,y,t,a=''): return r'\node[%s] at (%.4g,%.4g) {%s};'%(a,x,y,t)
def ln(x1,y1,x2,y2,o='thick'): return r'\draw[%s] (%.4g,%.4g)--(%.4g,%.4g);'%(o,x1,y1,x2,y2)
def sh(p,x,y): return [(a+x,b+y) for a,b in p]
def reg(n,r=1,x=0,y=0,turn=0): return [(x+r*cos(-pi/2-pi/n+2*pi*i/n+turn),y+r*sin(-pi/2-pi/n+2*pi*i/n+turn)) for i in range(n)]
def dots(w,h): return r'\draw[black!30,thin] (0,0) grid (%g,%g);'%(w,h)
def rays(L,arcs,r=1.3): # rays at the angles L; arcs = (from,to,label)
    s=''
    for k,(a,b,t) in enumerate(arcs):
        h=max(.78,.34/sin(min(pi/2,(b-a)*pi/360))); R=.42 if k%2==0 else .34
        s+=r'\fill[black!%d] (0,0)--(%g:%g) arc[start angle=%g,end angle=%g,radius=%g]--cycle;\draw[thin] (%g:%g) arc[start angle=%g,end angle=%g,radius=%g];\node at (%g:%.3g) {%s};'%((22 if k%2==0 else 8),a,R,a,b,R,a,R,a,b,R,(a+b)/2,h,t)
    return s+''.join(r'\draw[line width=1.1pt] (0,0)--(%g:%g);'%(a,r) for a in L)+r'\fill (0,0) circle (.05);'
def tri(b,A,B,la,lb,lt,g=10):
    x=b*sin(B*pi/180)*cos(A*pi/180)/sin((A+B)*pi/180); y=x*tan(A*pi/180) if A!=90 else b*tan(B*pi/180)
    C=180-A-B; f=lambda t: max(.55,.33/sin(t*pi/360))
    return poly([(0,0),(b,0),(x,y)],g)+r'\node at ($(0,0)+(%g:%.3g)$) {%s};\node at ($(%g,0)+(%g:%.3g)$) {%s};\node at ($(%.4g,%.4g)+(%g:%.3g)$) {%s};'%(A/2,f(A)+.1,la,b,180-B/2,f(B)+.1,lb,x,y,180+A+C/2,f(C),lt)
def prism(P0,dx,dy):
    n=len(P0); B=sh(P0,dx,dy); vis=[]; s=''
    for i in range(n):
        (a,b),(c,d)=P0[i],P0[(i+1)%n]; vis.append((d-b)*dx-(c-a)*dy>1e-9)
    s+=poly(P0,14)
    for i in range(n):
        if vis[i]: s+=poly([P0[i],P0[(i+1)%n],B[(i+1)%n],B[i]],30 if P0[(i+1)%n][0]>P0[i][0] or abs(P0[(i+1)%n][0]-P0[i][0])<1e-6 else 4)
    for i in range(n):
        if not vis[i]: s+=ln(*B[i],*B[(i+1)%n],'thin,dashed')
        if not vis[i] and not vis[i-1]: s+=ln(*P0[i],*B[i],'thin,dashed')
    return s
def cubes(cells):
    s=''
    for i,j,k in sorted(cells,key=lambda c:(-c[1],c[2],c[0])):
        p,q=i+.5*j,k+.36*j; s+=poly([(p,q),(p+1,q),(p+1,q+1),(p,q+1)],14,'thin')+poly([(p,q+1),(p+1,q+1),(p+1.5,q+1.36),(p+.5,q+1.36)],3,'thin')+poly([(p+1,q),(p+1.5,q+.36),(p+1.5,q+1.36),(p+1,q+1)],32,'thin')
    return s
def axes(x0,x1,y0,y1):
    s=r'\draw[black!35,thin] (%d,%d) grid (%d,%d);\draw[thick,-{Stealth}] (%d,0)--(%g,0) node[right,inner sep=2pt] {$x$};\draw[thick,-{Stealth}] (0,%d)--(0,%g) node[above,inner sep=2pt] {$y$};'%(x0,y0,x1,y1,x0,x1+.7,y0,y1+.7)
    s+=''.join(nd(v,0,'$%d$'%v,r'below,font=\scriptsize,inner sep=2pt') for v in range(x0,x1+1) if v)+''.join(nd(0,v,'$%d$'%v,r'left,font=\scriptsize,inner sep=2pt') for v in range(y0,y1+1) if v)
    return s
def pt(x,y,t,a='above right'): return r'\fill (%g,%g) circle (2.2pt);'%(x,y)+nd(x,y,t,a+',inner sep=2.5pt')
# ---- facts worked out for the checks ----
def symlines(p):
    "how many lines of symmetry a polygon has"
    cx=sum(a for a,b in p)/len(p); cy=sum(b for a,b in p)/len(p); mids=[((a+c)/2,(b+d)/2) for (a,b),(c,d) in zip(p,p[1:]+p[:1])]; ok=set()
    for a,b in p+mids:
        t=math.atan2(b-cy,a-cx)%pi
        if math.hypot(a-cx,b-cy)<1e-9: continue
        ref=[(cx+(u-cx)*cos(2*t)+(v-cy)*sin(2*t),cy+(u-cx)*sin(2*t)-(v-cy)*cos(2*t)) for u,v in p]
        if all(any(math.dist(r,q)<1e-6 for q in p) for r in ref): ok.add(round(t%(pi-1e-9),5))
    return len(ok)
def parpairs(p):
    v=[(c-a,d-b) for (a,b),(c,d) in zip(p,p[1:]+p[:1])]; return sum(abs(s[0]*t[1]-s[1]*t[0])<1e-9 for s,t in itertools.combinations(v,2))
def folds(cells):
    "does this net of six squares fold into a cube?"
    st=[(cells[0],((1,0,0),(0,1,0),(0,0,1)))]; seen={cells[0]:(0,0,1)}; neg=lambda w: tuple(-k for k in w)
    while st:
        (a,b),(r,u,n)=st.pop()
        for c,f in (((a+1,b),(neg(n),u,r)),((a-1,b),(n,u,neg(r))),((a,b+1),(r,neg(n),u)),((a,b-1),(r,n,neg(u)))):
            if c in cells and c not in seen: seen[c]=f[2]; st.append((c,f))
    return len(seen)==6 and len(set(seen.values()))==6
DIR=['N','NE','E','SE','S','SW','W','NW']
def turn(d,deg): return DIR[(DIR.index(d)+deg//45)%8]

SQ=[(0,0),(1,0),(1,1),(0,1)]; RE=[(0,0),(2,0),(2,1.1),(0,1.1)]; ARR=[(0,.35),(1.1,.35),(1.1,0),(1.9,.6),(1.1,1.2),(1.1,.85),(0,.85)]; PLUS=[(1,0),(2,0),(2,1),(3,1),(3,2),(2,2),(2,3),(1,3),(1,2),(0,2),(0,1),(1,1)]
T('14-01')
R(r'Count the straight sides to name a shape. \; A line of symmetry is a fold line. The two halves match exactly.')
F(BIG+si(r'Count the parts of this regular pentagon.',pc(poly(reg(5,1.05)))), [
 (r'\text{sides}=\blk', r'Mark one side. Count round to it.'),
 (r'\text{corners}=\blk', r'As many corners as sides'),
 (r'\text{lines of symmetry}=\blk', r'One fold goes through each corner.')], ['5','5','5'])
P(r'Name each shape.'+pc(poly(reg(8,.75))+poly(sh(RE,1.3,-.55))+r'\draw[thick,fill=black!12] (4.6,0) circle (.72);'+nd(0,-1.05,'(a)')+nd(2.3,-1.05,'(b)')+nd(4.6,-1.05,'(c)'))+NL+r'(a) \blkl'+NL+r'(b) \blkl'+NL+r'(c) \blkl', r'(a) octagon (b) rectangle (c) circle', 'hand: names of shapes')
P(r'This shape is turned.'+pc(poly(reg(4,.95,turn=.6)))+NL+r'equal sides: \blk'+NL+r'square corners: \blk'+NL+r'It is a \blkl.', r'4; 4; square', symlines(reg(4,.95,turn=.6))==4)
P(r'Draw all the lines of symmetry.'+pc(poly(sh(RE,0,0),6)+poly(reg(3,.9,3.7,.4),6)), r'Rectangle: 2 lines (across and up). Triangle: 3 lines, one through each corner', symlines(RE)==2 and symlines(reg(3))==3)
HALF=[(0,0),(1,0),(2,0),(2,1),(2,2)]
P(r'The thick dashed line is a line of symmetry. Shade the other half.'+pc(''.join(r'\fill[black!40] (%d,%d) rectangle +(1,1);'%c for c in HALF)+dots(6,3)+ln(3,-.35,3,3.35,'line width=1.6pt,dashed'),.62)+NL+r'whole shape: \blk\ squares', r'10 squares', len(set(HALF)|{(5-a,b) for a,b in HALF})==10)
P(r'Which of the letters B, C, N, X have a line of symmetry?', r'B, C and X', 'hand: fold the letters')
P(r'How many lines of symmetry has each shape?'+pc(poly(ARR)+poly([(3+.5*a,-.15+.5*b) for a,b in PLUS]))+NL+r'\hspace{.6em}\blk\hspace{1.4em}\blk', r'arrow 1; plus 4', symlines(ARR)==1 and symlines(PLUS)==4)
P(r'A hexagon is cut from corner to corner. How many sides has each part?'+pc(poly(reg(6,.85))+ln(-.85,0,.85,0,'thick,dashed')), r'4 sides', len([q for q in reg(6,.85) if q[1]>-1e-6])==4)
P(r'Fill in the boxes.'+NL+r'A hexagon has \blk\ sides.'+NL+r'An octagon has \blk\ corners.', r'6; 8', len(reg(6))==6 and len(reg(8))==8)
M(sm(r'Ayo says the dashed line is a line of symmetry. What went wrong?',pc(poly(RE)+ln(-.2,-.11,2.2,1.21,'thick,dashed'))), r'Fold there and the halves do not match. A rectangle has 2 lines: across the middle and up the middle.', symlines(RE)==2)
W(sm(r"The flag of Nigeria has three equal stripes. How many lines of symmetry has it? Draw them.",pc(poly([(0,0),(3,0),(3,1.5),(0,1.5)],0)+poly([(0,0),(1,0),(1,1.5),(0,1.5)],35)+poly([(2,0),(3,0),(3,1.5),(2,1.5)],35),.85)), r'2: one across the middle and one up the middle', symlines([(0,0),(3,0),(3,1.5),(0,1.5)])==2)
X(r'How many corners has an octagon?', r'8', len(reg(8))==8)
X(r'A rectangle is 5 cm by 3 cm. How many lines of symmetry has it?', r'2', symlines([(0,0),(5,0),(5,3),(0,3)])==2)
X(r'Which letters have a line of symmetry: E, J, V, P?', r'E and V', 'hand: fold the letters')

def net(cells,u=.6,g=14): return pc(''.join(poly([(a,b),(a+1,b),(a+1,b+1),(a,b+1)],g) for a,b in cells),u)
CY=r'\fill[black!14] (-.6,1.2)--(-.6,0) arc[start angle=180,end angle=360,x radius=.6,y radius=.17]--(.6,1.2)--cycle;\draw[thick] (-.6,1.2)--(-.6,0) arc[start angle=180,end angle=360,x radius=.6,y radius=.17]--(.6,1.2);\draw[thick,fill=black!4] (0,1.2) ellipse[x radius=.6,y radius=.17];'
CO=r'\draw[thick,fill=black!14] (0,1.4)--(-.65,0) arc[start angle=180,end angle=360,x radius=.65,y radius=.18]--cycle;'
SP=r'\draw[thick,fill=black!14] (0,.6) circle (.7);\draw[thin] (-.7,.6) arc[start angle=180,end angle=360,x radius=.7,y radius=.2];'
at=lambda x,s: r'\begin{scope}[shift={(%g,0)}]%s\end{scope}'%(x,s)
N1=[(0,1),(1,1),(2,1),(3,1),(0,2),(2,0)]; N2=[(0,0),(1,0),(2,0),(3,0),(2,1),(3,1)]
T('14-02')
R(r'Count the faces ($F$), the vertices ($V$) and the edges ($E$). \; With flat faces: $F+V-E=2$. \; A vertex is a corner.')
F(BIG+si(r'Count the parts of this prism. Its ends are pentagons.',pc(prism(reg(5,.85),1.5,.5))), [
 (r'F=2+5=\blk', r'2 ends and 5 sides'),
 (r'V=5+5=\blk', r'5 corners at each end'),
 (r'E=5+5+5=\blk', r'Front, back and long edges'),
 (r'7+10-\blk=\blk', r'The rule works.')], ['7','10','15','15','2'])
P(r'Name each solid.'+pc(at(0,prism(SQ,.45,.35))+at(2.4,prism([(0,0),(1,0),(.5,.87)],1.1,.45))+at(5.7,SP)+nd(.6,-.5,'(a)')+nd(3.5,-.5,'(b)')+nd(5.7,-.5,'(c)'))+NL+r'(a) \blkl'+NL+r'(b) \blkl'+NL+r'(c) \blkl', r'(a) cube (b) triangular prism (c) sphere', 'hand: names of solids')
P(r'Count the faces, vertices and edges of this box.'+pc(prism([(0,0),(2.2,0),(2.2,1),(0,1)],.7,.5))+NL+r'$F=$ \blk\quad $V=$ \blk'+NL+r'$E=$ \blk', r'$F=6$, $V=8$, $E=12$', 6+2*4-3*4==2)
P(r'How many flat faces has each solid?'+pc(at(0,CY)+at(2.4,CO)+at(4.8,SP))+NL+r'\blk\hspace{1.3em}\blk\hspace{1.3em}\blk', r'2; 1; 0', 'hand: count the flat faces')
P(r'What solid does this net make?'+pc(''.join(poly([(a,0),(a+1,0),(a+1,1.7),(a,1.7)]) for a in range(3))+poly([(1,1.7),(2,1.7),(1.5,2.57)],28)+poly([(1,0),(2,0),(1.5,-.87)],28),.75), r'triangular prism', 'hand: 2 triangles and 3 rectangles')
P(r'Which net folds into a cube?'+pc(''.join(poly(sh([(0,0),(1,0),(1,1),(0,1)],a,b)) for a,b in N1)+''.join(poly(sh([(0,0),(1,0),(1,1),(0,1)],a+5.4,b+.5)) for a,b in N2)+nd(2,-.5,'A')+nd(7.4,-.5,'B'),.6), r'A', folds(N1) and not folds(N2))
P(r'This net of a cube has only 5 squares. Draw one more to finish it.'+net([(0,1),(1,1),(2,1),(3,1),(1,0)],.6,6), r'One square on top of any square in the row of 4', all(folds([(0,1),(1,1),(2,1),(3,1),(1,0),(i,2)]) for i in range(4)))
P(r'A solid has 6 faces and 5 vertices. How many edges?', r'9 edges', solve(6+5-x-2)==[9])
P(r'A solid has 10 edges and 6 vertices. How many faces?', r'6 faces', solve(x+6-10-2)==[6])
M(sm(r'Temi counted 3 faces on this cube. What went wrong? Write the correct answer.',pc(poly(SQ,14)+poly([(1,0),(1.45,.35),(1.45,1.35),(1,1)],30)+poly([(0,1),(1,1),(1.45,1.35),(.45,1.35)],4))), r'Temi counted only the faces you can see. The back, the bottom and one side are hidden. A cube has 6 faces.', solve(x+8-12-2)==[6])
W(r'A builder makes a box frame from steel rods. It is 2 m long, 1 m wide and 1 m high. There is a rod on every edge. How many metres of rod?', r'$4\times2+4\times1+4\times1=16$ m', 4*(2+1+1)==16)
X(r'How many edges has a square pyramid?', r'8', solve(5+5-x-2)==[8])
X(r'A solid has 7 faces and 7 vertices. How many edges?', r'12', solve(7+7-x-2)==[12])
X(r'Name the solid with 2 flat round faces and 1 curved face.', r'cylinder', 'hand: name of a solid')

PG=[(0,0),(2,0),(2.6,1),(.6,1)]; TZ=[(0,0),(2.2,0),(1.7,1),(.5,1)]
T('14-03')
R(r'Same gap all along: \textbf{parallel} ($\parallel$). \; Square corner: \textbf{perpendicular} ($\perp$). \; Horizontal is flat. Vertical is straight up.')
F(BIG+si(r'Look at the lines $a$, $b$ and $c$. Write the missing letters.',pc(ln(-.3,0,3.6,0)+ln(-.3,1,3.6,1)+ln(2.4,-.6,2.4,1.6)+r'\draw[thin] (2.4,.22)-|(2.62,0) (2.4,1.22)-|(2.62,1);'+nd(-.3,1,'$a$','left')+nd(-.3,0,'$b$','left')+nd(2.4,1.6,'$c$','above'))), [
 (r'a\parallel\blk', r'The gap is the same all along.'),
 (r'a\perp\blk', r'They make a square corner.'),
 (r'b\perp\blk', r'They make a square corner too.')], ['$b$','$c$','$c$'])
P(r'Write \textbf{parallel}, \textbf{perpendicular} or \textbf{neither}.'+pc(r'\begin{scope}[rotate=25]\draw[line width=1.1pt] (0,0)--(1.6,0) (0,.5)--(1.6,.5);\end{scope}\draw[line width=1.1pt] (2.5,.1)--(4.1,.5) (2.5,1.1)--(4.1,.8);\begin{scope}[shift={(5.6,.6)},rotate=-20]\draw[line width=1.1pt] (-.8,0)--(.8,0) (0,-.7)--(0,.7);\end{scope}'+nd(.7,-.45,'(a)')+nd(3.3,-.45,'(b)')+nd(5.6,-.45,'(c)'))+NL+r'(a) \blkl'+NL+r'(b) \blkl'+NL+r'(c) \blkl', r'(a) parallel (b) neither (c) perpendicular', 'hand: read from the drawing')
P(r'Write H on two horizontal edges. Write V on two vertical edges.'+pc(poly([(0,0),(3,0),(3,1.7),(0,1.7)],4)+poly([(0,1.7),(3,1.7),(1.5,2.7)],14)+poly([(1.8,0),(2.5,0),(2.5,1.1),(1.8,1.1)],0)+poly([(.5,.6),(1.2,.6),(1.2,1.2),(.5,1.2)],0)), r'H: any flat edge, like the ground. V: any upright edge, like the side of the door', 'hand: many answers')
P(r'Draw a line through P parallel to the thick line.'+pc(dots(8,4)+ln(1,0,7,3,'line width=1.8pt')+pt(2,3,'P','above left'),.62), r'From P, go 2 right and 1 up each time, like the thick line', Q(3-0,7-1)==Q(1,2))
P(r'Draw a line through P perpendicular to the thick line.'+pc(dots(8,4)+ln(0,1,8,1,'line width=1.8pt')+pt(5,3,'P'),.62), r'The upright line through P', (8-0)*0+(1-1)*1==0)
P(r'Look at the rectangle.'+pc(poly([(0,0),(3,0),(3,1.2),(0,1.2)])+nd(0,0,'E','below left,inner sep=1pt')+nd(3,0,'F','below right,inner sep=1pt')+nd(3,1.2,'G','above right,inner sep=1pt')+nd(0,1.2,'H','above left,inner sep=1pt'),.95)+NL+r'side parallel to EH: \blk'+NL+r'sides perpendicular to EF:'+NL+r'\blk\ and \blk', r'FG; EH and FG', parpairs([(0,0),(3,0),(3,1.2),(0,1.2)])==2)
P(r'How many pairs of parallel sides?'+pc(poly(PG)+poly(sh(TZ,3.1,0))+poly(reg(8,.62,6.7,.5)))+NL+r'\blk\hspace{1.5em}\blk\hspace{1.5em}\blk', r'2; 1; 4', (parpairs(PG),parpairs(TZ),parpairs(reg(8)))==(2,1,4))
P(r'Look at the letters F, N, T, X. Which have parallel lines?', r'F and N', 'hand: look at the strokes')
P(r'On a flat page $p\perp q$ and $q\perp r$. What can you say about $p$ and $r$? Draw them.', r'They are parallel.', (90+90)%180==0)
M(sm(r'Obi says: ``These lines do not touch, so they are parallel.\textquotedblright\ What went wrong?',pc(ln(0,0,3.2,.35,'line width=1.1pt')+ln(0,1.1,3.2,.75,'line width=1.1pt'))), r'The gap gets smaller. If the lines go on, they meet. They are not parallel.', (Q(35,100)-0)*Q(32,10)-(Q(75,100)-Q(110,100))*Q(32,10)!=0)
W(r'A ladder has 2 long rails and 8 rungs.'+NL+r'Two rungs are \blkl'+NL+r'A rung and a rail:'+NL+r'\blkl', r'parallel; perpendicular', 'hand: a real ladder')
W(r'A builder hangs a weight on a string. The string is vertical. What should a good wall be: parallel or perpendicular to the string?', r'parallel', 'hand: a good wall is vertical too')
X(r'Is the edge of a floor horizontal or vertical?', r'horizontal', 'hand: a floor is flat')
X(r'How many pairs of parallel sides has a rectangle?', r'2', parpairs(RE)==2)
X(r'Two lines meet at $90^\circ$. Are they parallel or perpendicular?', r'perpendicular', 'hand: meaning of the word')

def dialh(h=None): return r'\draw[very thick] (0,0) circle (1.1);'+''.join(r'\node[font=\footnotesize] at (%d:.86) {%d};'%(90-30*k,k) for k in(12,3,6,9))+(r'\draw[line width=1.6pt,-{Stealth}] (0,0)--(%d:.62);'%(90-30*h) if h else '')+r'\fill (0,0) circle (.06);'
def comp(show,face=None): return ''.join(r'\draw[thin] (0,0)--(%d:.95);'%(90-45*i)+(r'\node[font=\footnotesize] at (%d:1.25) {%s};'%(90-45*i,d) if d in show else '') for i,d in enumerate(DIR))+(r'\draw[line width=1.8pt,-{Stealth}] (0,0)--(%d:.95);'%(90-45*DIR.index(face)) if face else '')+r'\fill (0,0) circle (.05);'
T('14-04')
R(r'Quarter turn $90^\circ$. Half turn $180^\circ$. Full turn $360^\circ$. \; Going clockwise: North, East, South, West.')
F(BIG+si(r'You face West. Turn $135^\circ$ clockwise. Which way do you face now?',pc(comp(DIR,'W'))), [
 (r'135=45+45+\blk', r'Three small steps'),
 (r'\text{W}\to\text{NW}\to\blk\to\blk', r'Count the steps on the compass.'),
 (r'\text{I face }\blk.', r'Write the answer.')], ['45','N','NE','NE'])
P(r'The hand makes a quarter turn clockwise. Draw where it points now.'+pc(dialh(6)), r'It points to 9.', (6+3-1)%12+1==9)
P(r'The hand makes a quarter turn counterclockwise. Draw where it points now.'+pc(dialh(3)), r'It points to 12.', (3-3-1)%12+1==12)
P(r'Fill in the other seven directions.'+pc(''.join(ln(0,0,1.0*cos((90-45*i)*pi/180),1.0*sin((90-45*i)*pi/180),'thin') for i in range(8))+nd(0,1.28,'N')+''.join(r'\draw[black!60] ($(%d:1.42)+(-.24,-.17)$) rectangle +(.56,.36);'%(90-45*i) for i in range(1,8)),1.1), r'Clockwise from N: NE, E, SE, S, SW, W, NW', [turn('N',45*i) for i in range(1,8)]==['NE','E','SE','S','SW','W','NW'])
P(r'You face North.'+NL+r'Turn $90^\circ$ counterclockwise.'+NL+r'You face \blk\ .'+NL+r'Turn $180^\circ$ more. You face \blk\ .', r'West; East', turn('N',-90)=='W' and turn('W',180)=='E')
P(r'Read the map. Then draw a tree in D3.'+pc(r'\draw[thin] (0,0) grid (4,3);'+''.join(nd(i+.5,0,c,'below') for i,c in enumerate('ABCD'))+''.join(nd(0,i+.5,str(i+1),'left') for i in range(3))+nd(1.5,.5,'well',r'font=\scriptsize')+nd(2.5,2.5,'school',r'font=\scriptsize'),.95)+NL+r'well \blk\quad school \blk', r'well B1; school C3; tree in column D, row 3', 'hand: read the map')
P(r'Start at the dot, going up. Go forward 2. Turn right. Go forward 3. Turn right. Go forward 1. Draw it.'+pc(dots(6,4)+r'\fill (1,1) circle (2.6pt);',.6)+NL+r'\blk\ squares', r'6 squares; it ends 3 right and 1 up from the dot', 2+3+1==6 and (1+3,1+2-1)==(4,2))
P(r'You face South. Make a quarter turn clockwise. Which way do you face?', r'West', turn('S',90)=='W')
P(r'How many degrees is it from N to SE, clockwise?', r'$135^\circ$', DIR.index('SE')*45==135)
M(r'You face North. You make a quarter turn clockwise. Kemi says you face West. What went wrong? Write the correct answer.', r'Kemi turned the wrong way. Clockwise goes N, E, S, W. You face East.', turn('N',90)=='E' and turn('N',-90)=='W')
W(r'A plane flies South. It turns $90^\circ$ clockwise, then $45^\circ$ clockwise. Which way does it fly now?', r'North-West', turn('S',135)=='NW')
W(r'A robot faces East. It goes forward 3, turns right, then goes forward 2. How many squares? Which way does it face?', r'5 squares; South', 3+2==5 and turn('E',90)=='S')
X(r'You face West. Turn $90^\circ$ clockwise. Which way do you face?', r'North', turn('W',90)=='N')
X(r'How many degrees are in three quarter turns?', r'$270^\circ$', 3*90==270)
X(r'A clock hand points to 9. It makes a half turn. Where does it point?', r'3', (9+6-1)%12+1==3)

def prot(a,r=2.5):
    s=r'\draw[thick,fill=black!5] (%g,0) arc[start angle=0,end angle=180,radius=%g]--cycle;'%(r,r)
    for t in range(5,180,5): s+=r'\draw[thin] (%d:%g)--(%d:%g);'%(t,r,t,r-(.18 if t%10==0 else .1))
    for t in range(0,181,30): s+=r'\node[font=\footnotesize\bfseries,inner sep=0pt] at (%d:%g) {%d};'%(t,r+.33,t)+(r'\node[font=\scriptsize,inner sep=0pt] at (%d:%g) {%d};'%(t,r-.4,180-t) if t not in(0,180) and abs(t-a)>13 else '')
    return pc(s+r'\draw[line width=1.7pt] (%g:%g)--(0,0)--(0:%g);\fill (0,0) circle (.07);'%(a,r,r),.82)
def ang(a,x=0,r=1.1): return at(x,r'\fill[black!20] (0,0)--(0:.35) arc[start angle=0,end angle=%g,radius=.35]--cycle;\draw[line width=1.2pt] (0:%g)--(0,0)--(%g:%g);'%(a,r,a,r))
kind=lambda a: 'acute' if a<90 else 'right' if a==90 else 'obtuse' if a<180 else 'straight' if a==180 else 'reflex'
T('14-05')
R(r'Acute: less than $90^\circ$. Right: $90^\circ$. Obtuse: between $90^\circ$ and $180^\circ$. Reflex: more than $180^\circ$. \; Measure: start at 0 and count up.')
F(BIG+r"The hour hand goes from 1 o'clock to 5 o'clock. How many degrees does it turn?", [
 (r'360\div 12=\blk\,{}^\circ', r'One step on the clock'),
 (r'5-1=\blk\text{ steps}', r'From 1 to 5'),
 (r'\blk\times 30=\blk\,{}^\circ', r'Steps times degrees')], ['30','4','4','120'])
P(r'Write \textbf{acute}, \textbf{right} or \textbf{obtuse}.'+pc(ang(55)+ang(145,3.2)+ang(90,5)+nd(.5,-.4,'(a)')+nd(3.2,-.4,'(b)')+nd(5.4,-.4,'(c)'))+NL+r'(a) \blkl'+NL+r'(b) \blkl'+NL+r'(c) \blkl', r'(a) acute (b) obtuse (c) right', [kind(a) for a in(55,145,90)]==['acute','obtuse','right'])
P(r'What kind of angle is it?'+NL+r'$170^\circ$ \blkl'+NL+r'$35^\circ$ \blkl'+NL+r'$290^\circ$ \blkl', r'obtuse; acute; reflex', [kind(a) for a in(170,35,290)]==['obtuse','acute','reflex'])
P(r'Read the angle.'+prot(70)+NL+r'\blk$\,^\circ$', r'$70^\circ$', kind(70)=='acute')
P(r'Read the angle.'+prot(150)+NL+r'\blk$\,^\circ$', r'$150^\circ$', kind(150)=='obtuse')
P(r'Use a protractor. Draw an angle of $40^\circ$ at the dot.'+pc(r'\fill (0,0) circle (.07);\draw[line width=1.2pt] (0,0)--(4,0);\path (0,2.1);'), r'Check with a protractor.', 'hand: a drawing')
P(r'Use a protractor. Draw an angle of $110^\circ$ at the dot.'+pc(r'\fill (0,0) circle (.07);\draw[line width=1.2pt] (0,0)--(3.2,0);\path (-1.2,2.1);'), r'Check with a protractor.', 'hand: a drawing')
P(r'Write in order, smallest first: $100^\circ$, $30^\circ$, $175^\circ$, $90^\circ$.', r'$30^\circ$, $90^\circ$, $100^\circ$, $175^\circ$', sorted([100,30,175,90])==[30,90,100,175])
P(r'How many degrees does the minute hand turn in 20 minutes?', r'$120^\circ$', 360*20//60==120)
M(r'Ngozi measured a sharp angle. It is smaller than a square corner. Ngozi read $130^\circ$ on the protractor. What went wrong? Write the correct answer.', r'Ngozi read the wrong row of numbers. A sharp angle is less than $90^\circ$. It is $180-130=50^\circ$.', 180-130==50 and kind(50)=='acute')
W(r'A safe ladder makes an angle of about $75^\circ$ with the ground. What kind of angle is that?', r'acute', kind(75)=='acute')
W(r'A dancer spins 2 full turns and a half turn. How many degrees is that?', r'$900^\circ$', 2*360+180==900)
X(r'What kind of angle is $140^\circ$?', r'obtuse', kind(140)=='obtuse')
X(r'How many degrees are in 2 right angles?', r'$180^\circ$', 2*90==180)
X(r'The minute hand goes from 12 to 3. How many degrees?', r'$90^\circ$', 3*30==90)

T('14-06')
R(r'Angles on a straight line make $180^\circ$. \; Angles all round a point make $360^\circ$. \; Opposite angles at a cross are equal.')
F(BIG+si(r'Find $z$.',pc(rays([0,130,225],[(0,130,r'$130^\circ$'),(130,225,r'$95^\circ$'),(225,360,'$z$')],1.2))), [
 (r'130+95=\blk', r'Add the two you know.'),
 (r'360-\blk=\blk', r'All the way round is $360^\circ$.'),
 (r'z=\blk\,{}^\circ', r'Write the answer.')], ['225','225','135','135'])
P(r'Find $x$.'+pc(rays([0,145,180],[(0,145,r'$145^\circ$'),(145,180,'$x$')],1.7)), r'$35^\circ$', 180-145==35)
P(r'Find $y$.'+pc(rays([0,35,115,180],[(0,35,r'$35^\circ$'),(35,115,r'$80^\circ$'),(115,180,'$y$')],1.7)), r'$65^\circ$', 180-35-80==65)
P(r'The corner is a right angle. Find $a$.'+pc(rays([0,25,90],[(0,25,r'$25^\circ$'),(25,90,'$a$')],1.9)), r'$65^\circ$', 90-25==65)
P(r'Find $w$.'+pc(rays([0,90,230,300],[(0,90,r'$90^\circ$'),(90,230,r'$140^\circ$'),(230,300,r'$70^\circ$'),(300,360,'$w$')],1.25)), r'$60^\circ$', 360-90-140-70==60)
P(r'Two lines cross. Find $a$, $b$ and $c$.'+pc(rays([0,40,180,220],[(0,40,r'$40^\circ$'),(40,180,'$a$'),(180,220,'$b$'),(220,360,'$c$')],1.7)), r'$a=140^\circ$, $b=40^\circ$, $c=140^\circ$', 180-40==140 and 2*(40+140)==360)
s75=1.25/tan(75*pi/180)
P(r'The two flat lines are parallel. Find $p$ and $q$.'+pc(at(0,r'\fill[black!22] (0,0)--(0:.4) arc[start angle=0,end angle=75,radius=.4]--cycle;\fill[black!8] (0,0)--(75:.34) arc[start angle=75,end angle=180,radius=.34]--cycle;')+r'\begin{scope}[shift={(%g,1.25)}]\fill[black!22] (0,0)--(0:.4) arc[start angle=0,end angle=75,radius=.4]--cycle;\node at (37:.85) {$75^\circ$};\end{scope}\node at (37:.75) {$p$};\node at (127:.62) {$q$};'%s75+r'\draw[line width=1.1pt] (-1.5,0)--(2.2,0) (-1.2,1.25)--(2.5,1.25) (75:-.6)--(75:2.3);'), r'$p=75^\circ$, $q=105^\circ$', 180-75==105)
P(r'Six equal angles go round a point. How big is each?', r'$60^\circ$', 360/6==60)
P(r'Two angles on a line are $x$ and $3x$. Find $x$.', r'$45^\circ$', solve(x+3*x-180)==[45])
M(r'Two lines cross. One angle is $65^\circ$. Ada says the angle opposite it is $115^\circ$. What went wrong? Write the correct answer.', r'Opposite angles are equal, so it is $65^\circ$. The angles beside it are $180-65=115^\circ$.', 180-65==115)
W(r'A pair of scissors is open. The angle between the blades is $30^\circ$. What is the angle between the handles?', r'$30^\circ$ (opposite angles)', 180-(180-30)==30)
W(r'A wheel has 8 spokes. The gaps are equal. What is the angle between two spokes side by side?', r'$45^\circ$', 360/8==45)
X(r'Two angles are on a line. One is $72^\circ$. Find the other.', r'$108^\circ$', 180-72==108)
X(r'Angles at a point are $100^\circ$, $110^\circ$ and $x$. Find $x$.', r'$150^\circ$', 360-210==150)
X(r'Nine equal angles go round a point. How big is each?', r'$40^\circ$', 360/9==40)

T('14-07')
R(r'The three angles of a triangle make $180^\circ$. \; Sides: equilateral 3 equal, isosceles 2 equal, scalene none equal.')
F(BIG+si(r'The two slanting sides are equal. Find $b$.',pc(tri(1.7,70,70,'$b$','$b$',r'$40^\circ$'))), [
 (r'180-40=\blk', r'Left for the two base angles'),
 (r'\blk\div 2=\blk', r'The base angles are equal.'),
 (r'b=\blk\,{}^\circ', r'Check: $70+70+40=180$')], ['140','140','70','70'])
def tside(a,b,c): X0=(a*a+c*c-b*b)/(2*c); return [(0,0),(c,0),(X0,sqrt(a*a-X0*X0))]
P(r'Name each triangle by its sides.'+pc(poly(tside(5,5,5))+poly(sh(tside(6,6,4),7,0))+poly(sh(tside(3,5,7),13,0))+nd(2.5,0,'5','below')+nd(1,2.4,'5','left')+nd(4,2.4,'5','right')+nd(9,0,'4','below')+nd(7.9,3,'6','left')+nd(10.1,3,'6','right')+nd(16.5,0,'7','below')+nd(14,1.1,'3','left')+nd(17.5,1.5,'5','above')+nd(2.5,-2.2,'(a)')+nd(9,-2.2,'(b)')+nd(16.5,-2.2,'(c)'),.34)+NL+r'(a) \blkl'+NL+r'(b) \blkl'+NL+r'(c) \blkl', r'(a) equilateral (b) isosceles (c) scalene', [len(set(t)) for t in((5,5,5),(6,6,4),(3,5,7))]==[1,2,3])
P(r'Write \textbf{right}, \textbf{acute} or \textbf{obtuse} for the biggest angle.'+pc(poly([(0,0),(1.5,0),(1.05,1.3)])+poly([(2.3,0),(4,0),(2.3,1.1)])+r'\draw[thin] (2.5,0)|-(2.3,.2);'+poly([(5.1,0),(6.4,0),(4.5,1)])+nd(.75,-.35,'(a)')+nd(3.1,-.35,'(b)')+nd(5.7,-.35,'(c)'))+NL+r'(a) \blkl'+NL+r'(b) \blkl'+NL+r'(c) \blkl', r'(a) acute (b) right (c) obtuse', (0-1.05)*(1.5-1.05)+1.3**2>0 and 1.5**2+(1.05**2+1.3**2)>(.45**2+1.3**2) and (6.4-5.1)*(4.5-5.1)<0)
P(r'Find $x$.'+pc(tri(3,55,65,r'$55^\circ$',r'$65^\circ$','$x$')), r'$60^\circ$', 180-55-65==60)
P(r'Find $y$.'+pc(poly([(0,0),(3.2,0),(0,3.2*tan(28*pi/180))])+r'\draw[thin] (.24,0)|-(0,.24);\node at ($(3.2,0)+(166:1.25)$) {$28^\circ$};\node at ($(0,%.4g)+(-59:.52)$) {$y$};'%(3.2*tan(28*pi/180))), r'$62^\circ$', 180-90-28==62)
P(r'The base angles are $75^\circ$ each. Find $t$.'+pc(tri(1.3,75,75,'','','$t$')), r'$30^\circ$', 180-75-75==30)
h7=3*sin(35*pi/180)*sin(70*pi/180)/sin(105*pi/180)
P(r'Find $k$. Then find the outside angle $e$.'+pc(tri(2.9,35,70,r'$35^\circ$','$k$',r'$75^\circ$')+r'\draw[thick] (2.9,0)--(4.3,0);\node at (3.35,.32) {$e$};'), r'$k=70^\circ$, $e=110^\circ$', 180-35-75==70 and 180-70==110==35+75)
P(r'Draw a triangle with two equal sides. Mark the equal sides.'+pc(dots(8,5),.6), r'Any isosceles triangle. One way: base on a line, top corner over the middle of the base', 'hand: a drawing')
P(r'The angles of a triangle are $x$, $2x$ and $2x$. Find $x$.', r'$36^\circ$', solve(5*x-180)==[36])
M(r'Two angles of a triangle are $80^\circ$ and $50^\circ$. Tolu says the third is $130^\circ$. What went wrong? Write the correct answer.', r'Tolu added but did not take away from 180. $180-130=50^\circ$', 180-(80+50)==50)
W(r'A roof is an isosceles triangle. The angle at the top is $120^\circ$. Find each base angle.', r'$30^\circ$', Q(180-120,2)==30)
W(r'A road sign is a triangle with three equal sides. How big is each angle?', r'$60^\circ$', 180/3==60)
X(r'Two angles of a triangle are $45^\circ$ and $85^\circ$. Find the third.', r'$50^\circ$', 180-45-85==50)
X(r'Name the triangle with sides 4 cm, 7 cm and 7 cm.', r'isosceles', len({4,7,7})==2)
X(r'Can a triangle have angles $90^\circ$, $60^\circ$ and $40^\circ$?', r'No. They make $190^\circ$.', 90+60+40==190)

def quad(A,B,C_,a,h,lab):
    "quadrilateral with bottom side a, left side h, angles A at (0,0), B at (a,0), D at the top left"
    r=pi/180; Dp=(h*cos(A*r),h*sin(A*r)); Dang=360-A-B-C_; d=(cos((A+180+Dang)*r),sin((A+180+Dang)*r)); e=(cos((180-B)*r),sin((180-B)*r))
    det=d[0]*-e[1]+e[0]*d[1]; t=((a-Dp[0])*-e[1]+e[0]*(-Dp[1]))/det; Cp=(Dp[0]+t*d[0],Dp[1]+t*d[1]); p=[(0,0),(a,0),Cp,Dp]
    cx=sum(q[0] for q in p)/4; cy=sum(q[1] for q in p)/4; s=poly(p,8)
    for q,l in zip(p,lab): k=math.dist(q,(cx,cy)); s+=nd(q[0]+(cx-q[0])*.55/k,q[1]+(cy-q[1])*.55/k,l)
    return p,s
def angs(p):
    o=[]; n=len(p)
    for i in range(n):
        a=[p[i-1][k]-p[i][k] for k in(0,1)]; b=[p[(i+1)%n][k]-p[i][k] for k in(0,1)]; o.append(math.degrees(acos((a[0]*b[0]+a[1]*b[1])/math.hypot(*a)/math.hypot(*b))))
    return o
T('14-08')
R(r'The 4 angles of a quadrilateral make $360^\circ$. \; $n$ sides: $(n-2)\times180^\circ$. \; The outside angles make $360^\circ$.')
F(BIG+si(r'Find each angle of this regular 12-sided shape.',pc(poly(reg(12,.85)))), [
 (r'12-2=\blk', r'Triangles inside it'),
 (r'\blk\times 180=\blk', r'All the angles together'),
 (r'\blk\div 12=\blk\,{}^\circ', r'12 equal angles')], ['10','10','1,800','1,800','150'])
RH=[(0,0),(1.2,0),(1.2+1.2*cos(1.05),1.2*sin(1.05)),(1.2*cos(1.05),1.2*sin(1.05))]; KT=[(0,0),(.75,1.05),(0,1.6),(-.75,1.05)]
P(r'Name each shape. (a) has 4 equal sides.'+pc(poly(RH)+poly(sh(TZ,2.3,0))+poly(sh(KT,5.7,-.3))+nd(.8,-.55,'(a)')+nd(3.4,-.55,'(b)')+nd(5.7,-.62,'(c)'))+NL+r'(a) \blkl'+NL+r'(b) \blkl'+NL+r'(c) \blkl', r'(a) rhombus (b) trapezoid (c) kite', parpairs(RH)==2 and parpairs(TZ)==1 and symlines(KT)==1)
q1,s1=quad(105,85,60,2.1,1.3,[r'$105^\circ$',r'$85^\circ$','$x$',r'$110^\circ$'])
P(r'Find $x$.'+pc(s1), r'$60^\circ$', 360-105-85-110==60 and near(angs(q1)[2],60,1e-3))
PA=[(0,0),(2.8,0),(2.8+1.4*cos(70*pi/180),1.4*sin(70*pi/180)),(1.4*cos(70*pi/180),1.4*sin(70*pi/180))]
P(r'This is a parallelogram. Find $a$, $b$ and $c$.'+pc(poly(PA)+r'\node at (35:.62) {$70^\circ$};\node at ($(2.8,0)+(125:.42)$) {$a$};\node at ($(%.4g,%.4g)+(215:.5)$) {$b$};\node at ($(%.4g,%.4g)+(305:.42)$) {$c$};'%(PA[2]+PA[3]),1.1), r'$a=110^\circ$, $b=70^\circ$, $c=110^\circ$', near(angs(PA)[1],110) and near(angs(PA)[2],70) and near(angs(PA)[3],110))
P(r'I have 4 sides. Two sides next to each other are 3 cm. The other two are 5 cm. What am I?', r'kite', 'hand: name from facts')
w=1.5; up=w/tan(60*pi/180); dn=w/tan(25*pi/180); KK=[(0,-dn),(w,0),(0,up),(-w,0)]
P(r'Draw lines from A to the other corners.'+pc(poly(reg(7,1.15),6)+r'\node at (90:1.4) {A};\fill (90:1.15) circle (.06);')+NL+r'triangles: \blk'+NL+r'angle sum: \blk$\,^\circ$', r'5 triangles; $900^\circ$', 7-2==5 and near(sum(angs(reg(7))),900))
P(r'This is a kite. Find $k$.'+pc(poly(KK)+nd(0,up-.42,r'$120^\circ$')+nd(0,-dn+1.0,r'$50^\circ$')+nd(w-.55,-.12,'$k$')+nd(-w+.55,-.12,'$k$'),.75), r'$95^\circ$', near(angs(KK)[1],95) and Q(360-120-50,2)==95)
P(r'Write T for true or F for false.'+NL+r'\blk\ A rhombus is a square.'+NL+r'\blk\ A square is a rectangle.'+NL+r'\blk\ A square is a rhombus.', r'F (some rhombuses have no square corners); T; T', not near(angs(RH)[0],90) and parpairs(RE)==2 and len({1,1,1,1})==1)
P(r'Each outside angle of a regular polygon is $45^\circ$. How many sides has it?', r'8 sides', Q(360,45)==8)
M(r'Find the angle sum of a pentagon. Sani wrote $5\times180=900^\circ$. What went wrong? Write the correct answer.', r'A pentagon makes 3 triangles, not 5. $(5-2)\times180=540^\circ$', near(sum(angs(reg(5))),540))
W(r'Three tiles are regular pentagons. They meet at one point. Each angle is $108^\circ$. How big is the gap that is left?', r'$360-3\times108=36^\circ$', 360-3*108==36)
X(r'Three angles of a quadrilateral are $80^\circ$, $100^\circ$, $110^\circ$. Find the fourth.', r'$70^\circ$', 360-290==70)
X(r'Each outside angle of a regular polygon is $60^\circ$. How many sides?', r'6', 360/60==6)
X(r'One angle of a parallelogram is $55^\circ$. Find the angle next to it.', r'$125^\circ$', 180-55==125)

def rt(a,b,la,lb,lc,u): return pc(poly([(0,0),(a,0),(0,b)])+r'\draw[thin] (%.3g,0)|-(0,%.3g);'%(.24/u,.24/u)+nd(a/2,0,la,'below')+nd(0,b/2,lb,'left')+nd(a/2,b/2,lc,'above right,inner sep=2pt'),u)
T('14-09')
R(r'Right angle: $a^2+b^2=c^2$. The side $c$ is the longest. \; Find the longest side: add. \; Find a short side: take away.')
F(BIG+si(r'Find $c$.',rt(20,15,'20 cm','15 cm','$c$',.12)), [
 (r'15^2=\blk', r'$15\times15$'),
 (r'20^2=\blk', r'$20\times20$'),
 (r'c^2=225+400=\blk', r'Add the squares.'),
 (r'c=\blk\text{ cm}', r'Which number times itself is that?')], ['225','400','625','25'])
P(r'Write the squares.'+NL+r'$6^2=\blk$ \quad $8^2=\blk$'+NL+r'$11^2=\blk$ \quad $30^2=\blk$', r'36; 64; 121; 900', (6**2,8**2,11**2,30**2)==(36,64,121,900))
P(r'Find $c$.'+rt(24,18,'24 cm','18 cm','$c$',.1), r'30 cm', 24**2+18**2==30**2)
P(r'Find $c$.'+rt(21,20,'21 cm','20 cm','$c$',.1), r'29 cm', 21**2+20**2==29**2)
P(r'Find $a$. Take away this time.'+rt(15,8,'15 cm','$a$','17 cm',.17), r'8 cm', 17**2-15**2==8**2)
P(r'The longest side is 41 cm. One short side is 40 cm. Find the other.', r'9 cm', 41**2-40**2==9**2)
P(r'Is there a right angle? Write yes or no.'+NL+r'sides 10, 24, 26 \blk'+NL+r'sides 7, 8, 10 \blk', r'yes ($676=676$); no ($113$ is not $100$)', 10**2+24**2==26**2 and 7**2+8**2==113!=10**2)
P(r'Each square is 1 km. Start at S. Go 8 km east, then 6 km north. Draw it. How far is it straight back to S?'+pc(dots(9,7)+pt(0,0,'S','below left'),.42), r'10 km', 8**2+6**2==10**2)
P(r'A 10 m wire holds up a pole. It is fixed to the ground 6 m from the pole. How high up the pole does it reach?', r'8 m', 10**2-6**2==8**2)
M(r'The longest side is 30 cm. One short side is 18 cm. To find the other, Femi wrote $900+324$. What went wrong? Write the correct answer.', r'Add only to find the longest side. For a short side, take away: $900-324=576$, so 24 cm', 30**2-18**2==576==24**2)
W(r'A TV screen is 80 cm wide and 60 cm high. How long is it from corner to corner?', r'100 cm', 80**2+60**2==100**2)
W(r'A builder marks 6 m on one wall and 8 m on the next. The line between the marks is 10 m. Is the corner square?', r'Yes. $36+64=100$', 6**2+8**2==10**2)
X(r'The short sides are 12 cm and 16 cm. Find the longest side. (Right angle)', r'20 cm', 12**2+16**2==20**2)
X(r'Right triangle: longest side 13 cm, one side 5 cm. Find the other side.', r'12 cm', 13**2-5**2==12**2)
X(r'A triangle has sides 5, 7 and 9. Is there a right angle?', r'No. $25+49=74$, not 81', 5**2+7**2==74!=81)

T('14-10')
R(r'Go \textbf{along first, then up}: $(x,y)$. \; Slide: add to $x$ and to $y$. \; Flip: same distance on the other side of the mirror.')
tr=[(1,2),(4,2),(1,4)]
F(BIG+CB+si(r'Slide the triangle 3 right and 1 up. Write the new points. Draw it.',pc(axes(0,8,0,5)+poly(tr,28),.4)), [
 (r'(1,2)\to(4,\blk)', r'Add 3 to $x$. Add 1 to $y$.'),
 (r'(4,2)\to(\blk,3)', r'The same for each corner'),
 (r'(1,4)\to(\blk,\blk)', r'The shape does not turn.')], ['3','7','4','5'])
P(r'Write the coordinates.'+pc(axes(0,6,0,5)+pt(3,1,'A')+pt(1,5,'B')+pt(6,4,'C'),.42)+NL+r'A(\blk , \blk)\; B(\blk , \blk)'+NL+r'C(\blk , \blk)', r'$A(3,1)$, $B(1,5)$, $C(6,4)$', 'hand: read from the grid')
P(r'Plot and label $P(2,4)$, $Q(5,1)$ and $R(0,3)$.'+pc(axes(0,6,0,5),.42), r'$P$: along 2, up 4. $Q$: along 5, up 1. $R$: on the $y$-axis at 3', 'hand: a drawing')
P(r'Slide $(3,2)$ by 2 left and 5 up. Where is it now?', r'$(1,7)$', (3-2,2+5)==(1,7))
P(r'Flip $(5,2)$ over the $y$-axis. Then flip $(5,2)$ over the $x$-axis.', r'$(-5,2)$; $(5,-2)$', (-5,2)==(-1*5,2) and (5,-2)==(5,-1*2))
P(r'Write the coordinates.'+pc(axes(-4,4,-3,3)+pt(-3,2,'D','above left')+pt(-1,-2,'E','below left')+pt(4,-1,'F','below right'),.6)+NL+r'D(\blk , \blk)\; E(\blk , \blk)'+NL+r'F(\blk , \blk)', r'$D(-3,2)$, $E(-1,-2)$, $F(4,-1)$', 'hand: read from the grid')
P(r'Plot and label $G(-2,3)$, $H(-4,-1)$ and $K(3,-3)$.'+pc(axes(-4,4,-3,3),.6), r'$G$: left 2, up 3. $H$: left 4, down 1. $K$: right 3, down 3', 'hand: a drawing')
P(r'Plot $(2,1)$, $(6,1)$, $(6,4)$, $(2,4)$. Join them. Name the shape.'+pc(axes(0,7,0,4),.42)+NL+r'area = \blk\ squares', r'rectangle; 12 squares', (6-2)*(4-1)==12)
P(r'Flip the triangle over the $y$-axis. Draw it.'+pc(axes(-4,4,0,4)+poly([(1,1),(3,1),(3,4)],28),.5), r'New corners $(-1,1)$, $(-3,1)$, $(-3,4)$', [(-a,b) for a,b in((1,1),(3,1),(3,4))]==[(-1,1),(-3,1),(-3,4)])
M(r'Lola wants to plot $(2,5)$. Lola goes 5 along and 2 up. What went wrong?', r'The first number is along. Go 2 along and 5 up. Lola plotted $(5,2)$.', (2,5)!=(5,2) and (2,5)==(5,2)[::-1])
W(r'On a farm map the well is at $(1,1)$ and the barn is at $(5,4)$. Each unit is 10 m. You walk only along and up. How far is it from the well to the barn?', r'$4+3=7$ units, so 70 m', ((5-1)+(4-1))*10==70)
X(r'Slide $(1,6)$ by 3 right and 2 down. Where is it now?', r'$(4,4)$', (1+3,6-2)==(4,4))
X(r'Flip $(4,-2)$ over the $y$-axis. Where is it now?', r'$(-4,-2)$', (-1*4,-2)==(-4,-2))
X(r'How long is the line from $(-3,1)$ to $(5,1)$?', r'8 units', 5-(-3)==8)

def squares(w_,h_): return sum((w_-k)*(h_-k) for k in range(min(w_,h_)))
STEP=[(i,j,0) for i in range(3) for j in range(2)]+[(i,1,1) for i in range(3)]
T('14-11')
R(r'Count by size. First the smallest. Then two joined. Then bigger. Write each count. Add at the end.')
F(BIG+si(r'How many squares are in this grid?',pc(poly([(0,0),(3,0),(3,2),(0,2)])+r'\draw[thick] (0,0) grid (3,2);',.8)), [
 (r'\text{1 by 1: }\blk', r'Every small square'),
 (r'\text{2 by 2: }\blk', r'Slide a 2 by 2 frame along.'),
 (r'6+\blk=\blk', r'Add the two sizes.')], ['6','2','2','8'])
P(r'How many squares?'+pc(poly([(0,0),(4,0),(4,2),(0,2)])+r'\draw[thick] (0,0) grid (4,2);',.8)+NL+r'1 by 1: \blk'+NL+r'2 by 2: \blk'+NL+r'all: \blk', r'$8+3=11$', squares(4,2)==11)
P(r'How many rectangles? Squares count too.'+pc(poly([(0,0),(5,0),(5,1),(0,1)])+r'\draw[thick] (0,0) grid (5,1);',.95), r'$5+4+3+2+1=15$', comb(6,2)==15)
ap=(1.8,2); cut=lambda x_: (ap[0]+(x_-ap[0])*.55,ap[1]-ap[1]*.55)
P(r'How many triangles?'+pc(poly([(0,0),(3.8,0),ap])+ln(*ap,2,0)+ln(*cut(0),*cut(3.8))), r'$3+3=6$ (3 above the line across, 3 to the bottom)', 2*comb(3,2)==6)
P(r'How many triangles? Do not forget the big one.'+pc(poly([(0,0),(3.2,0),(1.6,2.4)])+poly([(1.6,0),(.8,1.2),(2.4,1.2)],28)), r'$4+1=5$', 4+1==5)
P(r'How many blocks? Some hold up others.'+pc(cubes(STEP),.7), r'9 blocks (6 below, 3 on top)', len(STEP)==9)
B22=[(i,j,k) for i in range(4) for j in range(2) for k in range(2)]
P(r'This block is 4 long, 2 wide and 2 high.'+pc(cubes(B22),.6)+NL+r'cubes: \blk'+NL+r'cubes you cannot see: \blk', r'16; 3', len(B22)==16 and sum(j>0 and k<1 and i<3 for i,j,k in B22)==3)
P(r'This is a tangram. Shade the square piece. How many pieces are triangles?'+pc(poly([(0,0),(2,2),(0,4)],0)+poly([(0,4),(2,2),(4,4)],0)+poly([(4,4),(3,3),(4,2)],0)+poly([(2,2),(3,1),(4,2),(3,3)],0)+poly([(2,0),(4,0),(4,2)],0)+poly([(0,0),(2,0),(3,1),(1,1)],0)+poly([(1,1),(3,1),(2,2)],0),.52), r'5 triangles. The square is the piece with 4 equal sides near the right.', 7-1-1==5)
P(r'Draw lines to cut this square into 4 equal triangles.'+pc(poly([(0,0),(2.1,0),(2.1,2.1),(0,2.1)],0)), r'Draw both lines from corner to corner.', Q(1,2)*1*Q(1,2)==Q(1,4))
M(sm(r'Chika counted 7 small cubes here. What went wrong? Write the correct answer.',pc(cubes([(i,j,k) for i in range(2) for j in range(2) for k in range(2)]),.6)), r'One cube is hidden at the back. $2\times2\times2=8$', 2**3==8)
W(r'A truck carries crates. They are 5 long, 3 wide and 4 high, with no gaps. How many crates?', r'60 crates', 5*3*4==60)
W(r'A tangram square has a side of 12 cm. One big triangle is $\frac14$ of it. Find the area of the big triangle.', r'36\,cm$^2$', Q(12*12,4)==36)
X(r'A row has 6 equal squares. How many rectangles in all? Squares count.', r'21', comb(7,2)==21)
X(r'A block is 5 cubes long, 2 wide and 3 high. How many cubes?', r'30', 5*2*3==30)
X(r'A tangram has 7 pieces. 5 are triangles. How many are not?', r'2', 7-5==2)
