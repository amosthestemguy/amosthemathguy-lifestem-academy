from api import *
# ---- NL: new line under the question, lined up with it.  BIG: larger boxes for the whole sheet (goes in F) ----
NL=r'\par\vspace{8pt}\hangindent=1.9em\hangafter=0\noindent '
BIG=r'\renewcommand{\wbblank}{\raisebox{-5pt}{\fboxsep0pt\fboxrule.6pt\fbox{\rule{0pt}{19pt}\rule{40pt}{0pt}}}}'
# ---- pictures: black and grey, drawn to scale; u = cm on paper for each unit ----
def tk(s,o=''): return r'\begin{tikzpicture}[font=\small,line join=round,step=1,%s]%s\end{tikzpicture}'%(o,s)
def pc(s,u=1): return r'\par\vspace{5pt}{\centering '+tk(s,'x=%gcm,y=%gcm'%(u,u))+r'\par}'
def si(q,f): return r'\begin{minipage}[c]{.5\linewidth}\raggedright '+q+r'\end{minipage}\hfill\begin{minipage}[c]{.46\linewidth}'+f.replace(r'\vspace{5pt}','',1)+r'\end{minipage}'
def poly(pts,g=12,o='thick'): return r'\draw[%s,fill=black!%d] '%(o,g)+'--'.join('(%g,%g)'%p for p in pts)+'--cycle;'
def nd(x,y,t,a=''): return r'\node[%s] at (%g,%g) {%s};'%(a,x,y,t)
def rect(w,h,a,b,u): return pc(poly([(0,0),(w,0),(w,h),(0,h)])+nd(w/2,0,a,'below')+nd(w,h/2,b,'right'),u)
def lpts(W,H,t,r): return [(0,0),(W,0),(W,r),(t,r),(t,H),(0,H)]
def lfig(W,H,t,r,u,unit='cm',q='?'): return pc(poly(lpts(W,H,t,r))+nd(W/2,0,f'{W} {unit}','below')+nd(0,H/2,f'{H} {unit}','left')+nd(t/2,H,f'{t} {unit}','above')+nd(W,r/2,f'{r} {unit}','right')+(nd((W+t)/2,r,q,'above')+nd(t,(H+r)/2,q,'right') if q else ''),u)
def ht(x,h,u,lab,dx=1): s=.22/u*dx; return r'\draw[dashed,thick] (%g,0)--(%g,%g);\draw[thin] (%g,0)|-(%g,%g);'%(x,x,h,x+s,x,abs(s))+nd(x,h*.42,lab,'right,inner sep=5pt')
def dots(w,h): return r'\draw[black!30,thin] (0,0) grid (%g,%g);'%(w,h)
def cells(L,g=18): return ''.join(r'\draw[fill=black!%d] (%g,%g) rectangle +(1,1);'%(g,a,b) for a,b in L)
def circ(lab,d=False,r=1.25,g=10): return pc(r'\draw[thick,fill=black!%d] (0,0) circle (%g);\draw[line width=1.1pt] (%g,0)--(%g,0) node[midway,above] {%s};\fill (0,0) circle (.06);'%(g,r,-r if d else 0,r,lab))
def cuboid(l,w,h,a,b,c,u):
    X,Y=.5*w,.36*w
    s=poly([(0,0),(l,0),(l,h),(0,h)],14)+poly([(0,h),(l,h),(l+X,h+Y),(X,h+Y)],4)+poly([(l,0),(l+X,Y),(l+X,h+Y),(l,h)],28)
    return pc(s+nd(l/2,0,a,'below')+nd(l+X/2,Y/2,b,'below right,inner sep=2pt')+nd(0,h/2,c,'left'),u)
def cubes(l,w,h,u):
    s=''
    for k in range(h):
        for j in reversed(range(w)):
            for i in range(l):
                p,q=i+.5*j,k+.36*j; s+=poly([(p,q),(p+1,q),(p+1,q+1),(p,q+1)],14,'thin')+poly([(p,q+1),(p+1,q+1),(p+1.5,q+1.36),(p+.5,q+1.36)],3,'thin')+poly([(p+1,q),(p+1.5,q+.36),(p+1.5,q+1.36),(p+1,q+1)],32,'thin')
    return pc(s,u)
def cyl(r,h,a,b,u,d=False):
    e=.28*r
    return pc(r'\fill[black!14] (%g,%g)--(%g,0) arc[start angle=180,end angle=360,x radius=%g,y radius=%g]--(%g,%g)--cycle;\draw[thick] (%g,%g)--(%g,0) arc[start angle=180,end angle=360,x radius=%g,y radius=%g]--(%g,%g);\draw[thick,fill=black!4] (0,%g) ellipse[x radius=%g,y radius=%g];\draw[line width=1.1pt] (%g,%g)--(%g,%g);\fill (0,%g) circle (1.4pt);'%(-r,h,-r,r,e,r,h,-r,h,-r,r,e,r,h,h,r,e,-r if d else 0,h,r,h,h)+nd(0 if d else r/2,h+e,a,'above')+nd(r,h/2,b,'right'),u)
# ---- arithmetic for the checks ----
def per(pts): return sum(math.dist(p,q) for p,q in zip(pts,pts[1:]+pts[:1]))
def area(pts): return abs(sum(Q(p[0])*Q(q[1])-Q(q[0])*Q(p[1]) for p,q in zip(pts,pts[1:]+pts[:1])))/2
P7=Q(22,7); P3=Q(314,100)
A2=r'\,cm$^2$'; A3=r'\,cm$^3$'; M2=r'\,m$^2$'; M3=r'\,m$^3$'
U7=r'Use $\pi=\frac{22}{7}$.'; U3=r'Use $\pi=3.14$.'

T('13-01')
R(r'Perimeter is once round the edge. Add \textbf{all} the sides. \; Rectangle: $2\times(\text{length}+\text{width})$.')
F(BIG+si(r'Find the two missing sides. Then find the perimeter.',lfig(8,6,3,2,.42)), [
 (r'8-3=\blk', r'The flat missing side'),
 (r'6-2=\blk', r'The upright missing side'),
 (r'8+2+5+4+3+6=\blk\text{ cm}', r'Go round. Count six sides.')], ['5','4','28'])
P(r'Find the perimeter.'+rect(6,4,'6 cm','4 cm',.5), r'20 cm', 2*(6+4)==20)
P(r'Find the perimeter.'+pc(poly([(0,0),(7,0),(Q(7*7+36-25,14).__float__(),math.sqrt(36-(60/14)**2))])+nd(3.5,0,'7 cm','below')+nd(1.9,2.2,'6 cm','left')+nd(5.9,2.2,'5 cm','right'),.55), r'18 cm', 7+6+5==18)
P(r'Find the perimeter.'+lfig(11,8,5,3,.33), r'38 cm', near(per(lpts(11,8,5,3)),38))
P(r'A regular pentagon has 5 equal sides. Each side is 6 cm. Find its perimeter.', r'30 cm', 5*6==30)
P(r'Each square is 1 cm wide. Draw a rectangle with a perimeter of 12 cm.'+pc(dots(6,6)), r'5 by 1, or 4 by 2, or 3 by 3', all(2*(a+b)==12 for a,b in((5,1),(4,2),(3,3))))
P(r'The perimeter of a square is 28 cm. Find one side.', r'7 cm', Q(28,4)==7)
P(r'The perimeter of a rectangle is 26 cm. Its length is 8 cm. Find its width.', r'5 cm', solve(2*(8+x)-26)==[5])
P(r'A field is 40 m long and 25 m wide. A fence costs \naira 600 for each metre. Find the cost.', r'\naira 78,000', 2*(40+25)*600==78000)
M(r'\begin{minipage}[t]{.5\linewidth}\raggedright Dayo wrote $7+5+3+2=17$ cm for this perimeter. What went wrong? Write the correct answer.\end{minipage}\hfill\begin{minipage}[t]{.42\linewidth}\vspace{-14pt}'+lfig(7,5,3,2,.4,q='')+r'\end{minipage}', r'Two sides have no number. Dayo left them out. They are 4 cm and 3 cm. Perimeter 24 cm', near(per(lpts(7,5,3,2)),24) and 7-3==4 and 5-2==3)
W(r'A football pitch is 100 m long and 64 m wide. Zara runs round it 2 times. How far is that?', r'656 m', 2*2*(100+64)==656)
W(r'A tailor sews lace round a square cloth of side 1.5 m. How much lace?', r'6 m', 4*Q(3,2)==6)
X(r'Find the perimeter of a square of side 8 cm.', r'32 cm', 4*8==32)
X(r'A rectangle is 10 cm by 7 cm. Find its perimeter.', r'34 cm', 2*(10+7)==34)
X(r'A square has a perimeter of 44 cm. Find one side.', r'11 cm', Q(44,4)==11)

T('13-02')
R(r'Area is the space inside. We count it in squares. \; Area of a rectangle $=\text{length}\times\text{width}$.')
F(BIG+r'A room is 8 m by 5 m. Tiles cost \naira 2,000 for each square metre. Find the cost.', [
 (r'8\times 5=\blk\text{ m}^2', r'Tiles cover the floor, so find the area.'),
 (r'\blk\times 2{,}000=\blk', r'Money for each square metre'),
 (r'\text{cost}=\text{\naira}\,\blk', r'Write the answer.')], ['40','40','80,000','80,000'])
P(r'Each square is 1'+A2+r'. Find the area.'+pc(cells([(a,b) for a in range(7) for b in range(3)]),.6), r'21'+A2, 7*3==21)
SH=[(a,b) for a in range(6) for b in (0,)]+[(a,b) for a in range(3) for b in(1,2)]
P(r'Each square is 1'+A2+r'. Find the area.'+pc(cells(SH),.6), r'12'+A2, len(SH)==12)
TR=[(0,0),(6,0),(4,2),(2,2)]
P(r'Each square is 1'+A2+r'. Count the whole grey squares. Then count the halves.'+pc(poly(TR,18)+r'\draw[black!55] (0,0) grid (6,2);'+poly(TR,0,'line width=1.2pt,fill opacity=0'),.75)+NL+r'\blk\ whole \; \blk\ halves'+NL+r'area = \blk'+A2, r'6 whole, 4 halves; 8'+A2, area(TR)==8==6+Q(4,2))
P(r'Find the area.'+rect(8,5,'8 cm','5 cm',.5), r'40'+A2, 8*5==40)
P(r'A square has a side of 6 cm. Find its area.', r'36'+A2, 6*6==36)
P(r'The area is 45'+A2+r'. Find the width.'+pc(poly([(0,0),(9,0),(9,5),(0,5)])+nd(4.5,2.5,'45'+A2)+nd(4.5,0,'9 cm','below')+nd(9,2.5,'?','right'),.45), r'5 cm', Q(45,9)==5)
P(r'Each square is 1'+A2+r'. Draw two different rectangles with an area of 12'+A2+'.'+pc(dots(12,8),.5), r'Any two of 12 by 1, 6 by 2, 4 by 3', all(a*b==12 for a,b in((12,1),(6,2),(4,3))))
P(r'A mat is 7 m by 2 m. Find both.'+NL+r'perimeter = \blk\ m'+NL+r'area = \blk'+M2, r'18 m; 14'+M2, 2*(7+2)==18 and 7*2==14)
M(r'Find the area of a 6 cm by 4 cm card. Sade wrote $2\times(6+4)=20$. What went wrong? Write the correct answer.', r'Sade found the perimeter. Area is $6\times4=24$'+A2, 6*4==24 and 2*(6+4)==20)
W(r'A roof is 6 m by 4 m. One solar panel covers 2'+M2+r'. How many panels cover the roof?', r'12 panels', Q(6*4,2)==12)
W(r'A classroom is 9 m by 6 m. It has 36 pupils. How much floor is there for each pupil?', r'1.5'+M2, Q(9*6,36)==Q(3,2))
X(r'Find the area of a rectangle 7 cm by 6 cm.', r'42'+A2, 7*6==42)
X(r'A square has a side of 11 cm. Find its area.', r'121'+A2, 11*11==121)
X(r'A rectangle has area 40'+A2+r' and length 8 cm. Find its width.', r'5 cm', Q(40,8)==5)

T('13-03')
R(r'Parallelogram: area = base $\times$ height. \; Triangle: area = base $\times$ height $\div\ 2$. \; The height makes a square corner with the base.')
F(BIG+si(r'Find the area of the triangle.',pc(poly([(0,0),(12,0),(4,5)])+ht(4,5,.38,'5 cm')+nd(6,0,'12 cm','below'),.38)), [
 (r'12\times 5=\blk', r'Base times height'),
 (r'\blk\div 2=\blk', r'A triangle is half.'),
 (r'\text{area}=\blk\text{ cm}^2', r'Area is in squares.')], ['60','60','30','30'])
P(r'Find the area.'+pc(poly([(0,0),(8,0),(10,5),(2,5)])+ht(2,5,.45,'5 cm')+nd(4,0,'8 cm','below'),.45), r'40'+A2, area([(0,0),(8,0),(10,5),(2,5)])==40)
P(r'Find the area.'+pc(poly([(0,0),(6,0),(2,4)])+ht(2,4,.6,'4 cm')+nd(3,0,'6 cm','below'),.6), r'12'+A2, area([(0,0),(6,0),(2,4)])==12)
P(r'Find the area. One number is not needed.'+pc(poly([(0,0),(12,0),(0,9)])+r'\draw[thin] (.7,0)|-(0,.7);'+nd(6,0,'12 cm','below')+nd(0,4.5,'9 cm','left')+nd(6,4.5,'15 cm','above right'),.28), r'54'+A2, area([(0,0),(12,0),(0,9)])==54)
P(r'Find the area. One number is not needed.'+pc(poly([(0,0),(7,0),(10,4),(3,4)])+ht(3,4,.5,'4 cm')+nd(3.5,0,'7 cm','below')+nd(1.4,2.2,'5 cm','left'),.5), r'28'+A2, area([(0,0),(7,0),(10,4),(3,4)])==28)
P(r'Each square is 1 cm wide. Draw a triangle with base 6 cm and height 4 cm.'+pc(dots(8,5),.65)+NL+r'area = \blk'+A2, r'12'+A2, Q(6*4,2)==12)
P(r'A triangle has a base of 11 cm and a height of 4 cm. Find its area.', r'22'+A2, Q(11*4,2)==22)
P(r'A parallelogram has an area of 63'+A2+r'. Its base is 9 cm. Find its height.', r'7 cm', Q(63,9)==7)
P(r'A triangle has an area of 20'+A2+r'. Its base is 8 cm. Find its height.', r'5 cm', Q(20*2,8)==5)
M(r'A triangle has a base of 10 cm and a height of 7 cm. Ife wrote: area = 70'+A2+r'. What went wrong? Write the correct answer.', r'Ife did not halve. $70\div2=35$'+A2, Q(10*7,2)==35)
W(r'A road sign is a metal triangle. Its base is 90 cm. Its height is 78 cm. How much metal is in it?', r'3,510'+A2, Q(90*78,2)==3510)
W(r'A plot is a triangle. Its base is 60 m and its height is 40 m. One bag of fertilizer covers 400'+M2+r'. How many bags?', r'3 bags', Q(60*40,2)/400==3)
X(r'Triangle: base 10 cm, height 8 cm. Find the area.', r'40'+A2, Q(10*8,2)==40)
X(r'Parallelogram: base 9 cm, height 6 cm. Find the area.', r'54'+A2, 9*6==54)
X(r'Triangle: base 13 cm, height 6 cm. Find the area.', r'39'+A2, Q(13*6,2)==39)

def trap(b,t,h,s,u,lb,lt,lh): return pc(poly([(0,0),(b,0),(s+t,h),(s,h)])+ht(s,h,u,lh)+nd(b/2,0,lb,'below')+nd(s+t/2,h,lt,'above'),u)
ta=lambda p,q,h: Q(p+q)*h/2
T('13-04')
R(r'Area of a trapezoid $=(\text{top}+\text{bottom})\times\text{height}\div 2$. \; A trapezoid is also called a trapezium.')
F(BIG+si(r'Find the area of this trapezoid.',trap(8,4,5,1,.3,'8 cm','4 cm','5 cm')), [
 (r'4+8=\blk', r'Add the two parallel sides.'),
 (r'\blk\times 5=\blk', r'Times the height'),
 (r'\blk\div 2=\blk\text{ cm}^2', r'Halve it.')], ['12','12','60','60','30'])
P(r'Find the area.'+trap(9,5,4,2,.5,'9 cm','5 cm','4 cm'), r'28'+A2, ta(9,5,4)==28)
P(r'Find the area.'+pc(poly([(0,0),(8,0),(6,5),(0,5)])+r'\draw[thin] (.5,0)|-(0,.5);'+nd(4,0,'8 cm','below')+nd(3,5,'6 cm','above')+nd(0,2.5,'5 cm','left'),.48), r'35'+A2, area([(0,0),(8,0),(6,5),(0,5)])==35)
P(r'Find the area. One number is not needed.'+pc(poly([(0,0),(12,0),(9,4),(3,4)])+ht(3,4,.42,'4 cm')+nd(6,0,'12 cm','below')+nd(6,4,'6 cm','above')+nd(1.4,2.2,'5 cm','left'),.42), r'36'+A2, area([(0,0),(12,0),(9,4),(3,4)])==36)
P(r'The parallel sides are 7 cm and 13 cm. The height is 6 cm. Find the area.', r'60'+A2, ta(7,13,6)==60)
P(r'Find the area of each triangle. Add.'+pc(poly([(0,0),(10,0),(2,4)],22)+poly([(10,0),(7,4),(2,4)],4)+ht(2,4,.5,'4 cm')+nd(5,0,'10 cm','below')+nd(4.5,4,'5 cm','above'),.5)+NL+r'\blk\ + \blk\ = \blk'+A2, r'$20+10=30$'+A2, area([(0,0),(10,0),(2,4)])==20 and area([(10,0),(7,4),(2,4)])==10 and ta(10,5,4)==30)
P(r'The parallel sides are 4 m and 5 m. The height is 6 m. Find the area.', r'27'+M2, ta(4,5,6)==27)
P(r'The area is 40'+A2+r'. The parallel sides are 3 cm and 7 cm. Find the height.', r'8 cm', Q(40*2,3+7)==8)
P(r'The area is 30'+A2+r'. The height is 5 cm. One parallel side is 4 cm. Find the other.', r'8 cm', Q(30*2,5)-4==8)
M(r'A trapezoid has parallel sides 5 cm and 9 cm and height 4 cm. Tunde wrote $(5+9)\times4=56$'+A2+r'. What went wrong? Write the correct answer.', r'Tunde did not halve. $56\div2=28$'+A2, ta(5,9,4)==28 and (5+9)*4==56)
W(r'The end of a canal is a trapezoid. It is 3 m wide at the top, 1 m wide at the bottom and 1 m deep. Find its area.', r'2'+M2, ta(3,1,1)==2)
W(r'A roof is a trapezoid. The parallel sides are 12 m and 8 m. They are 5 m apart. Find its area.', r'50'+M2, ta(12,8,5)==50)
X(r'Trapezoid: parallel sides 4 cm and 6 cm, height 7 cm. Find the area.', r'35'+A2, ta(4,6,7)==35)
X(r'Trapezoid: area 24'+A2+r', parallel sides 5 cm and 7 cm. Find the height.', r'4 cm', Q(48,12)==4)
X(r'Trapezoid: parallel sides 10 m and 8 m, height 3 m. Find the area.', r'27'+M2, ta(10,8,3)==27)

T('13-05')
R(r'Cut the shape into parts. Find each area. \textbf{Add}. \; If a piece is missing, find the whole and \textbf{take away}.')
L1=lpts(9,7,4,3)
F(BIG+si(r'Find the area. It is cut into two rectangles.',pc(poly(L1)+r'\draw[dashed,thick] (0,3)--(4,3);'+nd(4.5,0,'9 cm','below')+nd(0,3.5,'7 cm','left')+nd(2,7,'4 cm','above')+nd(9,1.5,'3 cm','right'),.28)), [
 (r'9\times 3=\blk', r'Bottom rectangle'),
 (r'7-3=\blk', r'Height of the top rectangle'),
 (r'4\times\blk=\blk', r'Top rectangle'),
 (r'27+\blk=\blk\text{ cm}^2', r'Add the two parts.')], ['27','4','4','16','16','43'])
P(r'Find the area.'+pc(poly(lpts(7,6,3,2))+r'\draw[dashed,thick] (0,2)--(3,2);'+nd(3.5,0,'7 cm','below')+nd(0,3,'6 cm','left')+nd(1.5,6,'3 cm','above')+nd(7,1,'2 cm','right'),.36), r'26'+A2, area(lpts(7,6,3,2))==26)
H=[(0,0),(6,0),(6,4),(3,7),(0,4)]
P(r'Find the area of this house wall.'+pc(poly(H)+r'\draw[dashed,thick] (0,4)--(6,4) (3,4)--(3,7);'+nd(3,0,'6 m','below')+nd(6,2,'4 m','right')+nd(3,5.0,'3 m','right,inner sep=3pt'),.4), r'33'+M2, area(H)==33)
Tt=[(3,0),(5,0),(5,4),(8,4),(8,6),(0,6),(0,4),(3,4)]
P(r'Draw a line to cut it into two rectangles. Find the area.'+pc(poly(Tt)+nd(4,6,'8 cm','above')+nd(8,5,'2 cm','right')+nd(4,0,'2 cm','below')+nd(5,2,'4 cm','right'),.33), r'24'+A2, area(Tt)==24)
P(r'A square hole is cut out. Find the grey area.'+pc(poly([(0,0),(10,0),(10,6),(0,6)],18)+poly([(4,2),(6,2),(6,4),(4,4)],0)+nd(6,3,'2 cm','right')+nd(5,0,'10 cm','below')+nd(10,3,'6 cm','right'),.34), r'56'+A2, 10*6-2*2==56)
P(r'A wall is 4 m by 3 m. The door is 1 m by 2 m. Find the area to paint.'+pc(poly([(0,0),(4,0),(4,3),(0,3)],18)+poly([(2.5,0),(3.5,0),(3.5,2),(2.5,2)],0)+nd(3,1,'door',r'font=\scriptsize')+nd(2,0,'4 m','below')+nd(4,1.5,'3 m','right'),.6), r'10'+M2, 4*3-1*2==10)
P(r'A photo is 10 cm by 6 cm. A frame 1 cm wide goes all round. Find the area of the frame.'+pc(poly([(0,0),(12,0),(12,8),(0,8)],35)+poly([(1,1),(11,1),(11,7),(1,7)],0)+nd(6,4,'10 by 6'),.28), r'36'+A2, 12*8-10*6==36)
P(r'A field is 20 m by 10 m. Two paths, each 1 m wide, cross in it. Find the area of the paths.'+pc(poly([(0,0),(20,0),(20,10),(0,10)],6)+r'\fill[black!45] (0,4.5) rectangle (20,5.5) (9.5,0) rectangle (10.5,10);\draw[thick] (0,0) rectangle (20,10);'+nd(10,0,'20 m','below')+nd(20,5,'10 m','right'),.19), r'29'+M2, 20*1+10*1-1==29)
P(r'A square of side 4 cm is joined to a square of side 2 cm. Find the total area.', r'20'+A2, 4*4+2*2==20)
M(r'A pool is 10 m by 6 m. A path 2 m wide goes all round it. Amina said the outside is 12 m by 8 m. What went wrong? Find the area of the path.', r'The path is on both sides, so add 2 m two times: 14 m by 10 m. $140-60=80$'+M2, (10+4)*(6+4)-10*6==80)
W(r'A clinic floor is 8 m by 6 m. A store 3 m by 2 m gets no tiles. Tiles cost \naira 4,000 for 1'+M2+r'. Find the cost.', r'\naira 168,000', (8*6-3*2)*4000==168000)
X(r'A 3 cm by 3 cm hole is cut in an 8 cm by 7 cm card. Find the area left.', r'47'+A2, 8*7-3*3==47)
X(r'Squares of side 4 cm and 6 cm are joined. Find the total area.', r'52'+A2, 4*4+6*6==52)
X(r'A wall 7 m by 3 m has a door 2 m by 1 m. Find the area to paint.', r'19'+M2, 7*3-2==19)

T('13-06')
R(r'Diameter $=2\times$ radius. \; Circumference $=\pi\times$ diameter. \; $\pi$ is about $3.14$ or $\frac{22}{7}$.')
F(BIG+r'The radius of a circle is 21 cm. Find the circumference. '+U7, [
 (r'2\times 21=\blk\text{ cm}', r'First the diameter'),
 (r'\tfrac{22}{7}\times\blk', r'Pi times the diameter'),
 (r'22\times\blk=\blk\text{ cm}', r'Divide by 7 first. Then times 22.')], ['42','42','6','132'])
P(r'Write the names: centre, radius, diameter, circumference.'+pc(r'\draw[thick,fill=black!8] (0,0) circle (1.4);\draw[line width=1.2pt] (-1.4,0)--(1.4,0) (0,0)--(60:1.4);\fill (0,0) circle (.07);'+''.join(r'\draw[thin,Stealth-] %s--%s;\node[circle,draw,inner sep=1.5pt,fill=white,font=\footnotesize] at %s {%d};'%(a,b,b,n) for a,b,n in (('(0,-.08)','(1.9,-1.35)',1),('(.33,.72)','(2.0,1.25)',2),('(-1,0)','(-2.0,.9)',3),('(215:1.4)','(-2.0,-1.3)',4))))+NL+r'1 \blkl'+NL+r'2 \blkl'+NL+r'3 \blkl'+NL+r'4 \blkl', r'1 centre; 2 radius; 3 diameter; 4 circumference', 'hand: names of parts')
P(r'Fill in the boxes.'+circ('6 cm')+NL+r'diameter = \blk\ cm'+NL+r'The diameter of another circle is 18 cm.'+NL+r'radius = \blk\ cm', r'12 cm; 9 cm', 2*6==12 and Q(18,2)==9)
P(r'Find the circumference. '+U7+circ('7 cm',True), r'22 cm', P7*7==22)
P(r'Find the circumference. '+U3+circ('30 cm',True), r'94.2 cm', P3*30==Q(942,10))
P(r'The diameter is 56 cm. Find the circumference. '+U7, r'176 cm', P7*56==176)
P(r'The radius is 4 cm. Find the circumference. '+U3, r'25.12 cm', P3*2*4==Q(2512,100))
P(r'Find the perimeter of this half circle. '+U7+pc(r'\draw[thick,fill=black!12] (-1.5,0) arc[start angle=180,end angle=0,radius=1.5]--cycle;\node[below] at (0,0) {7 cm};'), r'18 cm', P7*7/2+7==18)
P(r'The circumference is 110 cm. Find the diameter. '+U7, r'35 cm', 110/P7==35)
M(r'The radius is 5 cm. Bayo wrote $3.14\times5=15.7$ cm for the circumference. What went wrong? Write the correct answer.', r'Bayo used the radius. The diameter is 10 cm. $3.14\times10=31.4$ cm', P3*10==Q(314,10) and P3*5==Q(157,10))
W(r'A bicycle wheel is 63 cm across. How many centimetres does it roll in 10 turns? '+U7, r'1,980 cm', P7*63*10==1980)
W(r'A round tank is 3 m across. How long is a steel band round it? '+U3, r'9.42 m', P3*3==Q(942,100))
X(r'The radius of a circle is 12 cm. Find its diameter.', r'24 cm', 2*12==24)
X(r'Circle: diameter 14 cm. '+U7+r' Find the circumference.', r'44 cm', P7*14==44)
X(r'Circle: diameter 40 cm. '+U3+r' Find the circumference.', r'125.6 cm', P3*40==Q(1256,10))

def sector(a,lab,g=25): return pc(r'\draw[dashed,thin] (0,0) circle (1.4);\draw[thick,fill=black!%d] (0,0)--(0:1.4) arc[start angle=0,end angle=%g,radius=1.4]--cycle;\fill (0,0) circle (.06);'%(g,a)+lab)
T('13-07')
R(r'Area of a circle $=\pi\times r\times r$. Find the \textbf{radius} first. \; For a sector, take that fraction of the circle.')
F(BIG+r'The radius of a circle is 20 cm. Find the area. '+U3, [
 (r'20\times 20=\blk', r'Radius times radius'),
 (r'3.14\times\blk=\blk', r'Times pi'),
 (r'\text{area}=\blk\text{ cm}^2', r'Area is in squares.')], ['400','400','1,256','1,256'])
P(r'Find the area. '+U3+circ('2 cm'), r'12.56'+A2, P3*2*2==Q(1256,100))
P(r'Find the radius first. Then find the area. '+U7+circ('14 cm',True)+NL+r'radius = \blk\ cm', r'7 cm; 154'+A2, P7*Q(14,2)**2==154)
P(r'The radius is 28 cm. Find the area. '+U7, r'2,464'+A2, P7*28*28==2464)
P(r'The diameter is 6 cm. Find the area. '+U3, r'28.26'+A2, P3*3*3==Q(2826,100))
P(r'Find the area of the half circle. '+U3+pc(r'\draw[thick,fill=black!14] (-1.5,0) arc[start angle=180,end angle=0,radius=1.5]--cycle;\draw[line width=1.1pt] (0,0)--(1.5,0);\fill (0,0) circle (.06);\node[below] at (.75,0) {10 cm};'), r'157'+A2, P3*100/2==157)
P(r'Find the grey area. The radius is 20 cm. '+U3+sector(90,r'\draw[thin] (.22,0)|-(0,.22);'), r'314'+A2, P3*20*20*Q(90,360)==314)
P(r'The angle is $60^\circ$. The radius is 6 cm. Find the grey area. '+U3+sector(60,r'\node at (30:.75) {$60^\circ$};'), r'18.84'+A2, P3*6*6*Q(60,360)==Q(1884,100))
P(r'The big radius is 20 cm. The small radius is 10 cm. Find the grey ring. '+U3+pc(r'\draw[thick,fill=black!22] (0,0) circle (1.4);\draw[thick,fill=white] (0,0) circle (.7);\fill (0,0) circle (.06);\draw[thick] (0,0)--(.7,0) (0,0)--(120:1.4);'), r'942'+A2, P3*(20*20-10*10)==942)
M(r'A circle is 10 cm across. Uche wrote $3.14\times10\times10=314$'+A2+r'. What went wrong? Write the correct answer.', r'10 cm is the diameter. The radius is 5 cm. $3.14\times5\times5=78.5$'+A2, P3*25==Q(785,10))
W(r'A garden sprinkler throws water 14 m all round. What area gets wet? '+U7, r'616'+M2, P7*14*14==616)
W(r'A radio mast can be heard 10 km away on every side. What area can hear it? '+U3, r'314 km$^2$', P3*10*10==314)
X(r'Circle: radius 3 cm. '+U3+r' Find the area.', r'28.26'+A2, P3*9==Q(2826,100))
X(r'Circle: diameter 8 cm. '+U3+r' Find the area.', r'50.24'+A2, P3*16==Q(5024,100))
X(r'Circle: radius 70 cm. '+U7+r' Find the area.', r'15,400'+A2, P7*4900==15400)

T('13-08')
R(r'Volume of a box = length $\times$ width $\times$ height. \; 1,000'+A3+r' = 1 litre. \; 1'+M3+r' = 1,000 litres.')
F(BIG+r'A tank is 40 cm long, 30 cm wide and 20 cm high. How many litres does it hold?', [
 (r'40\times 30=\blk', r'Area of the bottom'),
 (r'\blk\times 20=\blk\text{ cm}^3', r'Times the height'),
 (r'\blk\div 1{,}000=\blk\text{ litres}', r'1,000 cm$^3$ make 1 litre.')], ['1,200','1,200','24,000','24,000','24'])
P(r'Each cube is 1'+A3+r'. Find the volume.'+cubes(3,2,2,.75), r'12'+A3, 3*2*2==12)
P(r'Each cube is 1'+A3+r'. Do not forget the hidden cubes. Find the volume.'+cubes(4,3,3,.6), r'36'+A3, 4*3*3==36)
P(r'Find the volume.'+cuboid(7,3,4,'7 cm','3 cm','4 cm',.5), r'84'+A3, 7*3*4==84)
P(r'Find the volume of this cube.'+cuboid(3,3,3,'3 cm','3 cm','3 cm',.65), r'27'+A3, 3**3==27)
P(r'A box is 6 cm by 5 cm by 1.5 cm. Find its volume.', r'45'+A3, 6*5*Q(3,2)==45)
P(r'The volume is 72'+A3+r'. Find the height.'+cuboid(6,4,3,'6 cm','4 cm','?',.5), r'3 cm', Q(72,24)==3)
P(r'Fill in the boxes.'+NL+r'5,000'+A3+r' = \blk\ litres'+NL+r'3.5 litres = \blk'+A3+NL+r'2'+M3+r' = \blk\ litres', r'5; 3,500; 2,000', Q(5000,1000)==5 and Q(7,2)*1000==3500 and 2*1000==2000)
P(r'Cubes of side 3 cm go into a box 12 cm by 9 cm by 6 cm. How many fit?', r'24 cubes', Q(12*9*6,27)==24)
M(r'A box is 5 cm by 4 cm by 2 cm. Halima wrote $5+4+2=11$'+A3+r'. What went wrong? Write the correct answer.', r'Halima added. Volume is $5\times4\times2=40$'+A3, 5*4*2==40)
W(r'A roof tank is 2 m by 2 m by 1.5 m. A family uses 300 litres a day. How many days does a full tank last?', r'20 days', Q(2*2*1500,300)==20)
W(r'The bottom of a fish tank is 50 cm by 20 cm. A stone goes in. The water rises 3 cm. Find the volume of the stone.', r'3,000'+A3, 50*20*3==3000)
X(r'Find the volume of a box 6 cm by 5 cm by 3 cm.', r'90'+A3, 6*5*3==90)
X(r'Find the volume of a cube of side 7 cm.', r'343'+A3, 7**3==343)
X(r'Change 7,000'+A3+r' to litres.', r'7 litres', Q(7000,1000)==7)

T('13-09')
R(r'Volume of a cylinder = area of the round end $\times$ height = \mbox{$\pi\times r\times r\times h$}.')
F(BIG+r'The radius is 7 cm. The height is 8 cm. Find the volume. '+U7, [
 (r'\tfrac{22}{7}\times 7\times 7=\blk\text{ cm}^2', r'Area of the round end'),
 (r'\blk\times 8=\blk', r'Times the height'),
 (r'\text{volume}=\blk\text{ cm}^3', r'Volume is in cubes.')], ['154','154','1,232','1,232'])
P(r'The round end is 50'+A2+r'. The height is 9 cm. Find the volume.'+pc(r'\fill[black!14] (-1.1,1.9)--(-1.1,0) arc[start angle=180,end angle=360,x radius=1.1,y radius=.32]--(1.1,1.9)--cycle;\draw[thick] (-1.1,1.9)--(-1.1,0) arc[start angle=180,end angle=360,x radius=1.1,y radius=.32]--(1.1,1.9);\draw[thick,fill=black!4] (0,1.9) ellipse[x radius=1.1,y radius=.32];\node[font=\scriptsize] at (0,1.9) {50\,cm$^2$};\node[right] at (1.1,.95) {9 cm};'), r'450'+A3, 50*9==450)
P(r'Find the volume. '+U3+cyl(10,4,'10 cm','4 cm',.15), r'1,256'+A3, P3*100*4==1256)
P(r'Find the volume. '+U7+cyl(7,6,'7 cm','6 cm',.2), r'924'+A3, P7*49*6==924)
P(r'Find the radius first. Then find the volume. '+U3+cyl(10,7,'20 cm','7 cm',.14,True)+NL+r'radius = \blk\ cm', r'10 cm; 2,198'+A3, P3*Q(20,2)**2*7==2198)
P(r'The radius is 2 cm. The height is 10 cm. Find the volume. '+U3, r'125.6'+A3, P3*4*10==Q(1256,10))
P(r'The volume is 942'+A3+r'. The radius is 10 cm. Find the height. '+U3, r'3 cm', 942/(P3*100)==3)
P(r'A pot has radius 14 cm and height 20 cm. How many litres does it hold? '+U7, r'12.32 litres', P7*14*14*20/1000==Q(1232,100))
P(r'Which tin holds more? How much more? '+U3+r'\par\vspace{5pt}{\centering '+tk(r'\foreach \x/\r/\h/\n in {0/5/8/A,16/4/10/B}{\begin{scope}[shift={(\x,0)}]\fill[black!14] (-\r,\h)--(-\r,0) arc[start angle=180,end angle=360,x radius=\r,y radius=.28*\r]--(\r,\h)--cycle;\draw[thick] (-\r,\h)--(-\r,0) arc[start angle=180,end angle=360,x radius=\r,y radius=.28*\r]--(\r,\h);\draw[thick,fill=black!4] (0,\h) ellipse[x radius=\r,y radius=.28*\r];\draw[thick] (0,\h)--(\r,\h);\node[above] at (\r/2,\h+.28*\r) {\r\ cm};\node[right] at (\r,\h/2) {\h\ cm};\node at (0,\h/2-1) {\n};\end{scope}}','x=.18cm,y=.18cm')+r'\par}', r'A (628'+A3+r') holds 125.6'+A3+r' more than B (502.4'+A3+r').', P3*25*8==628 and P3*16*10==Q(5024,10) and 628-Q(5024,10)==Q(1256,10))
M(r'A tin is 10 cm across and 6 cm high. Kunle wrote $3.14\times10\times10\times6=1{,}884$'+A3+r'. What went wrong? Write the correct answer.', r'10 cm is the diameter. The radius is 5 cm. $3.14\times5\times5\times6=471$'+A3, P3*25*6==471 and P3*100*6==1884)
W(r'A well is 2 m across and 8 m deep. How much soil was dug out? '+U3, r'25.12'+M3, P3*1*8==Q(2512,100))
W(r'A cup has radius 3.5 cm and height 10 cm. How many mL does it hold? (1'+A3+r' = 1 mL.) '+U7, r'385 mL', P7*Q(7,2)**2*10==385)
X(r'Cylinder: area of the end 30'+A2+r', height 8 cm. Find the volume.', r'240'+A3, 30*8==240)
X(r'Cylinder: radius 10 cm, height 8 cm. '+U3+r' Find the volume.', r'2,512'+A3, P3*100*8==2512)
X(r'Cylinder: radius 7 cm, height 9 cm. '+U7+r' Find the volume.', r'1,386'+A3, P7*49*9==1386)

def net(l,w,h,u,labs):
    b=lambda a,c,p,q,g,t: poly([(a,c),(a+p,c),(a+p,c+q),(a,c+q)],g)+nd(a+p/2,c+q/2,t)
    return pc(b(h,0,l,h,12,labs[0])+b(h,h+w,l,h,12,labs[1])+b(h,h,l,w,26,labs[2])+b(h,2*h+w,l,w,26,labs[3])+b(0,h,h,w,3,labs[4])+b(h+l,h,h,w,3,labs[5]),u)
sa=lambda l,w,h: 2*(l*w+l*h+w*h)
T('13-10')
R(r'Surface area: open the solid into a net. Add the areas of \textbf{all} the faces. \; 1 hectare (ha) = 10,000'+M2+'.')
F(BIG+r'A box is 7 cm long, 3 cm wide and 2 cm high. Find its surface area.', [
 (r'7\times 3=\blk', r'Top and bottom: two of these'),
 (r'7\times 2=\blk', r'Front and back: two of these'),
 (r'3\times 2=\blk', r'Left and right: two of these'),
 (r'2\times(21+14+6)=\blk\text{ cm}^2', r'Three pairs')], ['21','14','6','82'])
P(r'Each square is 1'+A2+r'. Write the area in each face. Find the surface area.'+pc(''.join(r'\draw[thick,fill=black!%d] (%d,%d) rectangle +(%d,%d);\draw[black!45,thin,shift={(%d,%d)}] (0,0) grid (%d,%d);\draw[line width=1.3pt] (%d,%d) rectangle +(%d,%d);'%(g,a,b,p,q,a,b,p,q,a,b,p,q) for a,b,p,q,g in ((2,0,5,2,8),(2,2,5,4,18),(2,6,5,2,8),(2,8,5,4,18),(0,2,2,4,0),(7,2,2,4,0))),.42), r'20, 20, 10, 10, 8, 8; total 76'+A2, sa(5,4,2)==76)
P(r'This is the net of a cube. Find the surface area.'+pc(''.join(poly([(a,b),(a+1,b),(a+1,b+1),(a,b+1)]) for a,b in ((0,1),(1,1),(2,1),(3,1),(1,0),(1,2)))+nd(1.5,0,'4 cm','below'),1), r'96'+A2, 6*4*4==96)
P(r'Find the surface area.'+cuboid(6,5,3,'6 cm','5 cm','3 cm',.45), r'126'+A2, sa(6,5,3)==126)
P(r'A box has \textbf{no top}. Find the area of card.'+pc(poly([(0,0),(8,0),(8,2),(0,2)],14)+poly([(0,2),(8,2),(11,4.16),(3,4.16)],0)+poly([(8,0),(11,2.16),(11,4.16),(8,2)],28)+r'\draw[thin] (3,4.16)--(3,2.16) (3,2.16)--(11,2.16);\fill[black!14] (0,0) rectangle (8,2);\draw[thick] (0,0) rectangle (8,2);'+poly([(8,0),(11,2.16),(11,4.16),(8,2)],28)+nd(4,0,'8 cm','below')+nd(9.5,1,'6 cm','below right,inner sep=2pt')+nd(0,1,'2 cm','left'),.48), r'104'+A2, 8*6+2*(8*2+6*2)==104)
P(r'Find the surface area of a cube of side 7 cm.', r'294'+A2, 6*49==294)
P(r'Fill in the boxes.'+NL+r'3 ha = \blkl'+M2+NL+r'60,000'+M2+r' = \blk\ ha', r'30,000; 6', 3*10000==30000 and Q(60000,10000)==6)
P(r'Write P for perimeter, A for area, S for surface area or V for volume.'+NL+r'(a) grass on a pitch \blk'+NL+r'(b) lace round a cloth \blk'+NL+r'(c) water in a pot \blk'+NL+r'(d) paper to wrap a gift \blk', r'(a) A (b) P (c) V (d) S', 'hand: meaning of the words')
P(r'A closed tin has radius 7 cm and height 20 cm. Find its surface area. '+U7+NL+r'two ends: \blk'+NL+r'label: \blk', r'$308+880=1{,}188$'+A2, 2*P7*49==308 and P7*14*20==880 and 308+880==1188)
M(r'A box is 4 cm by 3 cm by 2 cm. Ngozi wrote $12+8+6=26$'+A2+r' for the surface area. What went wrong? Write the correct answer.', r'A box has 6 faces, not 3. Each area comes two times. $2\times26=52$'+A2, sa(4,3,2)==52)
W(r'A farm is 600 m by 200 m. Each hectare needs 5 bags of fertilizer. How many bags?', r'60 bags', Q(600*200,10000)*5==60)
W(r'A room is 6 m by 5 m. It is 3 m high. Paint only the four walls. How many square metres?', r'66'+M2, 2*(6+5)*3==66)
X(r'Find the surface area of a cube of side 6 cm.', r'216'+A2, 6*36==216)
X(r'Change 5 ha to m$^2$.', r'50,000'+M2, 5*10000==50000)
X(r'Find the surface area of a box 5 cm by 2 cm by 1 cm.', r'34'+A2, sa(5,2,1)==34)
