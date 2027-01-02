from api import *
from math import hypot
p_=Q(22,7)
def rd(d): return d*pi/180
def dg(r): return r*180/pi
def arc(t,r,p=p_): return Q(t)/360*2*p*r
def sec(t,r,p=p_): return Q(t)/360*p*r*r
def tri(t,r): return .5*r*r*sin(rd(t))
def fig(s): return r'\par\vspace{3pt}{\centering '+s+r'\par}'
def TK(b,o=''): return r'\begin{tikzpicture}[font=\footnotesize,line cap=round,line join=round,>=Stealth'+o+']'+b+r'\end{tikzpicture}'
GC=2*p_*6400
def km(t,c=1.0): return float(Q(t)/360*GC)*c

T('10-01',split=3)
R(r'A sector is the fraction $\dfrac{\theta}{360}$ of a circle. Arc $=\dfrac{\theta}{360}\times 2\pi r$. Area $=\dfrac{\theta}{360}\times\pi r^2=\frac12\times r\times$ arc. Perimeter $=$ arc $+\,2r$. For a cone made from a sector: $\dfrac{r}{l}=\dfrac{\theta}{360}$. Take $\pi=\frac{22}{7}$ here.')
F(r'The radius is 14 cm and the angle is $135^\circ$. Find the area of the sector.', [
 (r'\text{Whole circle}=\tfrac{22}{7}\times 14\times 14=\blk', r'$\pi r^2$, in square cm'),
 (r'\tfrac{135}{360}=\tfrac{3}{8}', r'The fraction of the circle'),
 (r'\tfrac{3}{8}\times 616=\blk\text{ square cm}', r'That fraction of the area')], ['616','231'])
P(r'Find the length of an arc of radius 28 cm and angle $90^\circ$.', r'44 cm', arc(90,28)==44)
P(r'Find the length of an arc of radius 21 cm and angle $240^\circ$.', r'88 cm', arc(240,21)==88)
P(r'Find the area of the shaded sector.'+fig(TK(r'\fill[black!18] (0,0)--(0:1.3) arc (0:60:1.3)--cycle;\draw[semithick] (0,0) circle (1.3);\draw (60:1.3)--(0,0)--(0:1.3);\node at (30:.5){\scriptsize$60^\circ$};\node[below] at (.7,0){\scriptsize 21 cm};\fill (0,0) circle (1.2pt);')), r'231 square cm', sec(60,21)==231)
P(r'The arc of a sector is 14 cm long and the radius is 9 cm. Find the area.', r'63 square cm', Q(1,2)*9*14==63)
P(r'An arc 33 cm long is in a circle of radius 14 cm. Find the angle at the centre.', r'$135^\circ$', solve(x/360*2*Rational(22,7)*14-33)==[135])
P(r'An arc of 11 cm makes an angle of $30^\circ$ at the centre. Find the radius.', r'21 cm', arc(30,21)==11)
P(r'Find the perimeter of a sector of radius 7 cm and angle $270^\circ$.', r'47 cm', arc(270,7)+14==47)
P(r'(JAMB style) A sector of radius 20 cm and angle $126^\circ$ is bent to make a cone. Find the radius of the base.\wbopts{3.5 cm}{7 cm}{10 cm}{14 cm}', r'B (7 cm)', Q(126,360)*20==7)
P(r'The perimeter of a sector is 78 cm and the radius is 28 cm. Find the angle.', r'$45^\circ$', arc(45,28)+56==78)
P(r'(WAEC style) A sector of radius 20 cm and angle $216^\circ$ is bent to make a cone. Find the radius, the height and the volume of the cone. Leave $\pi$ in the volume.', r'12 cm; 16 cm; $768\pi$ cm$^3$', Q(216,360)*20==12 and sqrt(400-144)==16 and Q(12*12*16,3)==768)
M(r'A sector has radius 7 cm and angle $90^\circ$. Bisi found the perimeter like this: $\frac14\times 2\times\frac{22}7\times 7=11$ cm. What went wrong? Write the correct perimeter.', r'11 cm is only the arc. Add the two radii: $11+14=25$ cm', arc(90,7)==11 and 11+14==25)
W(r'A car wiper is 42 cm long from the turning point to the tip. The tip moves through $120^\circ$. How far does the tip move in one sweep?', r'88 cm', arc(120,42)==88)
W(r'A garden sprinkler throws water up to 10.5 m. It turns through $240^\circ$. What area does it water?', r'231 m$^2$', sec(240,Q(21,2))==231)
X(r'Take $\pi=\frac{22}7$. Find the arc: radius 35 cm, angle $72^\circ$.', r'44 cm', arc(72,35)==44)
X(r'A sector has radius 8 cm and arc 11 cm. Find its area.', r'44 square cm', Q(1,2)*8*11==44)
X(r'A $90^\circ$ sector of radius 16 cm makes a cone. Find its base radius.', r'4 cm', Q(90,360)*16==4)

T('10-02',split=3)
R(r'Triangle in a sector $=\frac12r^2\sin\theta$. \; Minor segment $=$ sector $-$ triangle. \; Major segment $=$ circle $-$ minor segment. \; Perimeter of a segment $=$ arc $+$ chord, and chord $=2r\sin\dfrac{\theta}{2}$. Take $\pi=\frac{22}{7}$ here, unless told.')
F(r'A chord makes $90^\circ$ at the centre of a circle of radius 28 cm. Find the area of the minor segment.', [
 (r'\text{Sector}=\tfrac14\times\tfrac{22}{7}\times 28\times 28=\blk', r'A quarter of the circle'),
 (r'\text{Triangle}=\tfrac12\times 28\times 28\times 1=\blk', r'$\sin 90^\circ=1$'),
 (r'\text{Segment}=\blk\text{ square cm}', r'Sector minus triangle')], ['616','392','224'])
P(r'The perimeter of a sector is 53 cm and the radius is 21 cm. Find the angle.', r'$30^\circ$', arc(30,21)+42==53)
P(r'Two radii of 12 cm make an angle of $30^\circ$. Find the area of the triangle.', r'36 square cm', near(tri(30,12),36))
P(r'Two radii of 10 cm make an angle of $140^\circ$. Find the area of the triangle to 1 decimal place.', r'32.1 square cm', round(tri(140,10),1)==32.1)
P(r'Find the area of the shaded segment.'+fig(TK(r'\fill[black!18] (0,-1.2) arc (-90:0:1.2)--cycle;\draw[semithick] (0,0) circle (1.2);\draw (0,-1.2)--(0,0)--(1.2,0)--(0,-1.2);\draw (0,-.18)--(.18,-.18)--(.18,0);\node[above] at (.6,0){\scriptsize 35 cm};\fill (0,0) circle (1.2pt);')), r'350 square cm', sec(90,35)-Q(35*35,2)==350)
P(r'A chord makes $60^\circ$ at the centre of a circle of radius 21 cm. Find the area of the minor segment to 1 decimal place.', r'40.0 square cm', round(float(sec(60,21))-tri(60,21),1)==40.0)
P(r'A chord makes $30^\circ$ at the centre of a circle of radius 10 cm. Find the area of the minor segment to 1 decimal place. Take $\pi=3.142$.', r'1.2 square cm', round(30/360*314.2-tri(30,10),1)==1.2)
P(r'The minor segment in Problem 4 is cut from the circle. Find the area of the major segment.', r'3,500 square cm', p_*35*35-350==3500)
P(r'(JAMB style) Find the perimeter of the minor segment when the radius is 10.5 cm and the angle is $60^\circ$.\wbopts{11 cm}{21.5 cm}{32 cm}{43 cm}', r'B (21.5 cm)', near(float(arc(60,Q(21,2)))+21*sin(rd(30)),21.5))
P(r'Find the perimeter of the minor segment when the radius is 14 cm and the angle is $120^\circ$, to 1 decimal place.', r'53.6 cm', round(float(arc(120,14))+28*sin(rd(60)),1)==53.6)
P(r'(WAEC style) A chord 24 cm long is in a circle of radius 13 cm. Find the angle at the centre to 1 decimal place. Then find the area of the minor segment to the nearest whole number. Take $\pi=3.142$.', r'$134.8^\circ$; 139 square cm', round(2*dg(asin(12/13)),1)==134.8 and round(134.76/360*3.142*169-60)==139)
M(r'A chord makes $90^\circ$ at the centre of a circle of radius 14 cm. Emeka wrote: perimeter of the minor segment $=22+14+14=50$ cm. What went wrong? Write the correct perimeter to 1 decimal place.', r'The radii are not on the edge of a segment. Add the chord: $22+19.8=41.8$ cm', round(float(arc(90,14))+28*sin(rd(45)),1)==41.8)
W(r'A round window has a radius of 70 cm. A straight bar across it makes an angle of $90^\circ$ at the centre. The small piece below the bar is coloured glass. Find the area of the coloured glass.', r'1,400 square cm', sec(90,70)-Q(4900,2)==1400)
W(r'A tunnel has the shape of a major segment. The radius is 3 m. The floor is a chord that makes $90^\circ$ at the centre. Find the area of the opening to 1 decimal place. Take $\pi=3.142$.', r'25.7 m$^2$', round(3.142*9-(3.142*9/4-4.5),1)==25.7)
X(r'Two radii of 6 cm make $150^\circ$. Find the area of the triangle.', r'9 square cm', near(tri(150,6),9))
X(r'Sector 77 cm$^2$, triangle 49 cm$^2$. Find the minor segment.', r'28 square cm', 77-49==28)
X(r'$r=16$ cm; the angle at the centre is $60^\circ$. Find the chord.', r'16 cm', near(32*sin(rd(30)),16))

T('10-03',split=3)
R(r'Cylinder $\pi r^2h$. Cone $\frac13\pi r^2h$. Sphere $\frac43\pi r^3$. Hemisphere $\frac23\pi r^3$, total surface $3\pi r^2$. Recast: the volume stays the same. Water rise $=\dfrac{\text{volume of the solid}}{\text{area of the water surface}}$. Take $\pi=\frac{22}7$ if you need a number.')
F(r'A metal sphere of radius 3 cm is recast into a cylinder of radius 2 cm. Find the height of the cylinder.', [
 (r'\tfrac43\pi\times 27=\blk\,\pi', r'Volume of the sphere'),
 (r'\pi\times\blk\times h=36\pi', r'The cylinder has the same volume.'),
 (r'h=\blk\text{ cm}', r'$\pi$ cancels. Divide.')], ['36','4','9'])
P(r'Find the volume of a cylinder of radius 14 cm and height 5 cm.', r'3,080 cm$^3$', p_*196*5==3080)
P(r'Find the volume of a cone of radius 3 cm and height 14 cm.', r'132 cm$^3$', p_*9*14/3==132)
P(r'A solid hemisphere has radius 6 cm. Find its volume and its total surface area in terms of $\pi$.', r'$144\pi$ cm$^3$; $108\pi$ square cm', Q(2,3)*216==144 and 3*36==108)
P(r'A cylinder has volume 1,386 cm$^3$ and radius 7 cm. Find its height.', r'9 cm', 1386/(p_*49)==9)
P(r'A cone has volume 1,232 cm$^3$ and height 6 cm. Find its radius.', r'14 cm', p_*14*14*6/3==1232)
P(r'(JAMB style) The volume of a sphere is $288\pi$ cm$^3$. Find its radius.\wbopts{4 cm}{6 cm}{8 cm}{12 cm}', r'B (6 cm)', Q(4,3)*6**3==288)
P(r'A metal cylinder of radius 8 cm and height 9 cm is recast into spheres of radius 3 cm. How many spheres are made?', r'16', Q(64*9)/(Q(4,3)*27)==16)
P(r'A metal block 22 cm by 14 cm by 5 cm is recast into a cylinder of radius 7 cm. Find the height of the cylinder.', r'10 cm', 22*14*5/(p_*49)==10)
P(r'A ball of radius 3 cm is lowered into a cylinder of water of radius 4 cm and covered. How far does the water rise?', r'2.25 cm', Q(4,3)*27/16==Q(9,4))
P(r'(WAEC style) A cylindrical tank has radius 1.4 m and height 2 m. Water enters at 44 litres a minute. How many litres does the tank hold? How long does it take to fill the empty tank, in hours and minutes?', r'12,320 litres; 280 minutes, or 4 hours 40 minutes', p_*140*140*200/1000==12320 and 12320/44==280==4*60+40)
M(r'The volume of a sphere is $36\pi$ cm$^3$. Seun wrote: $\frac43r^3=36$, so $r^3=27$ and $r=27\div 3=9$ cm. What went wrong? Write the correct radius.', r'$r^3=27$ means $r\times r\times r=27$. Take the cube root: $r=3$ cm', Q(4,3)*3**3==36)
W(r'A capsule factory pours medicine from a full cylinder of radius 10 cm and height 21 cm into tubes of radius 1 cm and height 7 cm. How many tubes can it fill?', r'300', Q(100*21,7)==300)
W(r'A stone is lowered into a tank of water with a base 30 cm by 20 cm. The water covers it and rises by 4 cm. The mass of the stone is 6,000 g. Find its volume and its density.', r'2,400 cm$^3$; 2.5 g/cm$^3$', 30*20*4==2400 and 6000/2400==2.5)
X(r'Find the volume of a sphere of radius 9 cm in terms of $\pi$.', r'$972\pi$ cm$^3$', Q(4,3)*729==972)
X(r'A cylinder: volume $150\pi$ cm$^3$, radius 5 cm. Find the height.', r'6 cm', Q(150,25)==6)
X(r'How many spheres of radius 1 cm have the volume of one of radius 5 cm?', r'125', 5**3==125)

T('10-04',split=3)
R(r'Frustum $=$ whole cone $-$ small cone, or $V=\frac13\pi h(R^2+Rr+r^2)$. \; Slant height $l=\sqrt{h^2+(R-r)^2}$. Curved surface $=\pi(R+r)l$. \; If the small cone has $\frac1k$ of the height, it has $\frac1{k^3}$ of the volume. Pyramid: $\frac h3\left(A+\sqrt{AB}+B\right)$.')
F(r'A frustum has radii 7 cm and 4 cm and height 5 cm. Find its volume in terms of $\pi$.', [
 (r'R^2+Rr+r^2=49+\blk+16', r'$R=7$, $r=4$'),
 (r'=\blk', r'Add.'),
 (r'\tfrac13\pi\times 5\times 93=\blk\,\pi\text{ cm}^3', r'Multiply by $\frac13\pi h$.')], ['28','93','155'])
def fr(R_,r,h): return Q(h,3)*(R_*R_+R_*r+r*r)
P(r'A cone of radius 9 cm and height 12 cm loses a small cone of radius 3 cm and height 4 cm from its top. Find the volume of the frustum in terms of $\pi$.', r'$312\pi$ cm$^3$', Q(81*12-9*4,3)==312)
P(r'A frustum has radii 10 cm and 6 cm and height 8 cm. Find the height of the small cone that was cut off.', r'12 cm', solve(x*10-6*(x+8))==[12])
P(r'Find the volume of a frustum with radii 6 cm and 3 cm and height 11 cm in terms of $\pi$.', r'$231\pi$ cm$^3$', fr(6,3,11)==231)
P(r'Find the volume of a frustum with radii 14 cm and 7 cm and height 9 cm. Take $\pi=\frac{22}7$.', r'3,234 cm$^3$', fr(14,7,9)*p_==3234)
P(r'Find the slant height, and the curved surface in terms of $\pi$.'+fig(TK(r'\draw[semithick] (0,0) ellipse (1.6 and .32);\draw[semithick] (0,1.6) ellipse (.8 and .16);\draw[semithick] (-1.6,0)--(-.8,1.6) (1.6,0)--(.8,1.6);\draw[dashed] (0,0)--(0,1.6);\draw[<->] (0,0)--(1.6,0);\node at (.8,-.5){\scriptsize 10 cm};\draw[<->] (0,1.6)--(.8,1.6);\node[above] at (.4,1.72){\scriptsize 5 cm};\node[left,inner sep=1.5pt] at (0,.85){\scriptsize 12 cm};')), r'13 cm; $195\pi$ square cm', hypot(12,10-5)==13 and (10+5)*13==195)
P(r'Find the total surface area of the frustum in Problem 5 in terms of $\pi$.', r'$320\pi$ square cm', 195+100+25==320)
P(r'A frustum of a square pyramid has ends of side 9 cm and 6 cm. Its height is 4 cm. Find its volume.', r'228 cm$^3$', Q(4,3)*(81+54+36)==228)
P(r'(JAMB style) A cone is cut one third of the way down from the tip, parallel to its base. What fraction of the volume is the small cone?\wbopts{$\frac13$}{$\frac16$}{$\frac19$}{$\frac1{27}$}', r'D ($\frac1{27}$)', Q(1,3)**3==Q(1,27))
P(r'A frustum has volume $95\pi$ cm$^3$ and radii 3 cm and 2 cm. Find its height.', r'15 cm', fr(3,2,15)==95)
P(r'(WAEC style) A bucket is a frustum. The top has radius 15 cm, the bottom has radius 9 cm and the depth is 28 cm. How many litres does it hold, to 2 decimal places? Take $\pi=\frac{22}7$.', r'12.94 litres', round(float(fr(15,9,28)*p_/1000),2)==12.94)
M(r'A cone of volume 400 cm$^3$ is cut halfway up, parallel to its base. Lami wrote: small cone $=\frac12\times 400=200$ cm$^3$. What went wrong? Find the volume of the frustum.', r'Half the height gives $\left(\frac12\right)^3=\frac18$ of the volume. Small cone: 50 cm$^3$. Frustum: 350 cm$^3$', 400*(1-Q(1,8))==350)
W(r'A cooling tower is close to a frustum. The base has radius 30 m, the top has radius 20 m and the height is 63 m. Find the volume of the space inside. Take $\pi=\frac{22}7$.', r'125,400 m$^3$', fr(30,20,63)*p_==125400)
W(r'About 3,800 years ago, a scribe in Egypt found the volume of a frustum of a square pyramid. The sides were 4 and 2 units and the height was 6 units. Find the volume.', r'56 cubic units', Q(6,3)*(16+8+4)==56)
X(r'A frustum has radii 9 cm and 1 cm, height 6 cm. Find the slant height.', r'10 cm', hypot(6,8)==10)
X(r'A cone of volume 80 cm$^3$ is cut halfway up. Find the small cone.', r'10 cm$^3$', 80/8==10)
X(r'Frustum: radii 4 cm and 1 cm, height 7 cm. Find $V$ in terms of $\pi$.', r'$49\pi$ cm$^3$', fr(4,1,7)==49)

T('10-05',split=3)
R(r'Join: \textbf{add} the volumes. Cut out: \textbf{subtract} the volumes. For surface area, count only the faces on the outside. Two faces that are joined are inside, so do not count them. Take $\pi=\frac{22}7$ if you need a number.')
F(r'A cone of radius 5 cm and height 12 cm sits on a hemisphere of radius 5 cm. Find the surface area in terms of $\pi$.', [
 (r'l=\sqrt{5^2+12^2}=\blk', r'Slant height of the cone'),
 (r'\pi\times 5\times 13=\blk\,\pi', r'Curved surface of the cone, $\pi rl$'),
 (r'2\pi\times 5^2=\blk\,\pi', r'Curved surface of the hemisphere'),
 (r'\text{Total}=\blk\,\pi\text{ square cm}', r'The flat circles are inside.')], ['13','65','50','115'])
P(r'A cylinder of radius 6 cm and height 7 cm has a hemisphere of radius 6 cm on top. Find the volume in terms of $\pi$.', r'$396\pi$ cm$^3$', 36*7+Q(2,3)*216==396)
P(r'A cylinder of radius 4 cm and height 10 cm has a cone of radius 4 cm and height 3 cm on top. Find the volume in terms of $\pi$.', r'$176\pi$ cm$^3$', 160+Q(16*3,3)==176)
P(r'Find the volume in terms of $\pi$.'+fig(TK(r'\draw[semithick] (-1.2,.75)--(1.2,.75) arc (90:-90:.75)--(-1.2,-.75) arc (270:90:.75);\draw[dashed] (1.2,.75)--(1.2,-.75) (-1.2,.75)--(-1.2,-.75);\draw[<->] (-1.2,-1)--node[below]{\scriptsize 20 cm}(1.2,-1);\draw[<->] (0,0)--node[right,inner sep=2pt]{\scriptsize 6 cm}(0,.75);\draw[dashed] (-1.2,0)--(1.2,0);')), r'$1{,}008\pi$ cm$^3$', 36*20+Q(4,3)*216==1008)
P(r'A metal block is 20 cm by 11 cm by 14 cm. A round hole of radius 3.5 cm is drilled through it, along the 14 cm length. Find the volume that is left.', r'2,541 cm$^3$', 20*11*14-p_*Q(49,4)*14==2541)
P(r'A cone is cut out of a solid cylinder. Both have radius 3 cm and height 21 cm. Find the volume that is left.', r'396 cm$^3$', p_*9*21*Q(2,3)==396)
P(r'(JAMB style) A pipe is 14 cm long. Its outside radius is 6 cm and its inside radius is 5 cm. Find the volume of the metal.\wbopts{44 cm$^3$}{484 cm$^3$}{1,100 cm$^3$}{1,584 cm$^3$}', r'B (484 cm$^3$)', p_*14*(36-25)==484)
P(r'A solid cylinder of radius 3 cm and height 10 cm has a hemisphere of radius 3 cm on top. Find the total surface area in terms of $\pi$.', r'$87\pi$ square cm', 9+2*3*10+2*9==87)
P(r'A solid cylinder of radius 6 cm and height 5 cm has a cone of height 8 cm on top, with the same radius. Find the total surface area in terms of $\pi$.', r'$156\pi$ square cm', 36+2*6*5+6*hypot(6,8)==156)
P(r'The solid in Problem 1 is recast into cones of radius 3 cm and height 4 cm. How many cones are made?', r'33', Q(396)/Q(9*4,3)==33)
P(r'(WAEC style) A solid is a cylinder with a hemisphere on top. Both have radius 6 cm. The total volume is $468\pi$ cm$^3$. Find the height of the cylinder, and the total surface area in terms of $\pi$.', r'9 cm; $216\pi$ square cm', solve(36*x+144-468)==[9] and 36+2*6*9+72==216)
M(r'A cylinder of radius 7 cm and height 10 cm has a cone on top with the same radius. Kunle wrote: total surface $=$ curved side $+$ cone $+$ \textbf{two} circles. What went wrong? Which circle must be counted?', r'The top circle is joined to the cone, so it is inside. Count only the circle at the bottom.', 'hand: only one flat face is outside')
W(r'A gas tank for a truck is a cylinder with a hemisphere on each end. The radius is 0.7 m and the cylinder is 3 m long. Find the volume to 2 decimal places.', r'6.06 m$^3$', round(float(p_*Q(49,100)*3+Q(4,3)*p_*Q(343,1000)),2)==6.06)
W(r'A grain store is a cylinder with a cone for a roof. The radius is 3.5 m, the wall is 4 m high and the cone is 1.5 m high. Grain fills the wall and the roof. Find the volume.', r'173.25 m$^3$', p_*Q(49,4)*4+p_*Q(49,4)*Q(3,2)/3==Q(17325,100))
X(r'A cylinder of $90\pi$ cm$^3$ has a cone of $25\pi$ cm$^3$ cut out. What is left?', r'$65\pi$ cm$^3$', 90-25==65)
X(r'Find the curved surface of a cone: $r=8$ cm, $h=6$ cm. Leave $\pi$.', r'$80\pi$ square cm', 8*hypot(8,6)==80)
X(r'A pipe 10 cm long has radii 4 cm and 3 cm. Find the metal, in $\pi$ cm$^3$.', r'$70\pi$ cm$^3$', 10*(16-9)==70)

T('10-06',split=3)
R(r'On one meridian: same side of the Equator, subtract the latitudes; opposite sides, add. \; Distance $=\dfrac{\theta}{360}\times 2\pi R$ km, or $60\times\theta$ nautical miles. 1 knot $=1$ nautical mile an hour. Take $R=6{,}400$ km and $\pi=\frac{22}7$.')
F(r"Find the distance in nautical miles from $(14^\circ\text{N}, 5^\circ\text{E})$ to $(11^\circ\text{S}, 5^\circ\text{E})$. How long does a ship take at 20 knots?", [
 (r'\theta=14^\circ+11^\circ=\blk^\circ', r'Opposite sides of the Equator: add.'),
 (r'60\times 25=\blk\text{ nautical miles}', r'60 for each degree'),
 (r'1{,}500\div 20=\blk\text{ hours}', r'Time $=$ distance $\div$ speed')], ['25','1,500','75'])
P(r'Find the angle at the centre of the Earth between $(47^\circ\text{N}, 12^\circ\text{E})$ and $(19^\circ\text{N}, 12^\circ\text{E})$.', r'$28^\circ$', 47-19==28)
P(r'Write the latitudes of $P$ and $Q$. Find angle $POQ$.'+fig(TK(r'\draw[semithick] (0,0) circle (1.3);\draw (-1.3,0)--(1.3,0);\draw[semithick] (50:1.3)--(0,0)--(-25:1.3);\draw (0:.42) arc (0:50:.42);\draw (0:.6) arc (0:-25:.6);\node at (25:.66){\scriptsize$50^\circ$};\node at (-12.5:.86){\scriptsize$25^\circ$};\node[left] at (0,.02){};\node[above left,inner sep=1pt] at (0,0){$O$};\node at (50:1.5){$P$};\node at (-25:1.52){$Q$};\node[left] at (-1.3,0){\scriptsize Equator};\node[above] at (0,1.3){\scriptsize N};\node[below] at (0,-1.3){\scriptsize S};')), r'$P$: $50^\circ$N, $Q$: $25^\circ$S; $75^\circ$', 50+25==75)
P(r'Find the distance in km from $(48^\circ\text{N}, 6^\circ\text{E})$ to $(30^\circ\text{N}, 6^\circ\text{E})$, to the nearest km.', r'2,011 km', round(km(18))==2011)
P(r'Find the distance in km from $(12^\circ\text{N}, 8^\circ\text{E})$ to $(33^\circ\text{S}, 8^\circ\text{E})$, to the nearest km.', r'5,029 km', round(km(45))==5029)
P(r'How far is latitude $72^\circ$S from the South Pole along a meridian, to the nearest km?', r'2,011 km', round(km(90-72))==2011)
P(r'(JAMB style) Two places on one meridian are 2,700 nautical miles apart. Find the angle between them at the centre of the Earth.\wbopts{$27^\circ$}{$45^\circ$}{$60^\circ$}{$75^\circ$}', r'B ($45^\circ$)', 2700/60==45)
P(r"Find the distance in nautical miles from $(9^\circ40'\text{N}, 7^\circ\text{E})$ to $(6^\circ15'\text{N}, 7^\circ\text{E})$.", r'205 nautical miles', (9*60+40)-(6*60+15)==205)
P(r'A ship sails due north from $(12^\circ\text{S}, 4^\circ\text{E})$ for 1,080 nautical miles. Find its new position.', r'$(6^\circ\text{N}, 4^\circ\text{E})$', 1080/60-12==6)
P(r'A plane flies due south from $(20^\circ\text{N}, 3^\circ\text{E})$ for 3,352 km. Find its new position to the nearest degree.', r'$(10^\circ\text{S}, 3^\circ\text{E})$', round(3352*360/float(GC))-20==10)
P(r'(WAEC style) A plane flies from $(9^\circ\text{N}, 7^\circ\text{E})$ along the meridian to $(45^\circ\text{N}, 7^\circ\text{E})$ at 800 km/h. Find the distance to the nearest km and the time to 1 decimal place.', r'4,023 km; 5.0 hours', round(km(36))==4023 and round(km(36)/800,1)==5.0)
M(r'Find the angle between $(30^\circ\text{N}, 10^\circ\text{E})$ and $(20^\circ\text{S}, 10^\circ\text{E})$. Yemi wrote: $30^\circ-20^\circ=10^\circ$. What went wrong? Write the correct angle.', r'One place is north and one is south of the Equator, so add: $30^\circ+20^\circ=50^\circ$', 30+20==50)
W(r'About 2,200 years ago, Eratosthenes measured the Earth. Two towns in Egypt, 5,000 stadia apart, made an angle of $7.2^\circ$ at the centre of the Earth. How many stadia is the whole circle?', r'250,000 stadia', near(5000*360/7.2,250000))
W(r'Kano is near $(12^\circ\text{N}, 8.5^\circ\text{E})$ and Tunis, in Tunisia, is near $(37^\circ\text{N}, 10^\circ\text{E})$. Treat them as on one meridian. About how far apart are they, to the nearest 100 km?', r'About 2,800 km', round(km(25),-2)==2800)
X(r'Change an arc of $8^\circ$ of a meridian to nautical miles.', r'480 nautical miles', 60*8==480)
X(r'Find the angle between latitudes $17^\circ$N and $26^\circ$S on one meridian.', r'$43^\circ$', 17+26==43)
X(r'A ship sails 900 nautical miles at 18 knots. Find the time.', r'50 hours', 900/18==50)

T('10-07',split=3)
R(r'Radius of the parallel of latitude $\alpha$: $r=R\cos\alpha$. Longitudes: both east or both west, subtract; one east and one west, add. \; Distance $=\dfrac{\theta}{360}\times 2\pi R\cos\alpha$ km, or $60\times\theta\times\cos\alpha$ nautical miles. $R=6{,}400$ km, $\pi=\frac{22}7$.')
F(r'Find the distance in nautical miles along the parallel from $(60^\circ\text{N}, 18^\circ\text{W})$ to $(60^\circ\text{N}, 32^\circ\text{E})$.', [
 (r'\theta=18^\circ+32^\circ=\blk^\circ', r'One west and one east: add.'),
 (r'60\times 50\times\cos 60^\circ=3{,}000\times\blk', r'Put the numbers in the formula.'),
 (r'=\blk\text{ nautical miles}', r'')], ['50','0.5','1,500'])
c_60=cos(rd(60))
P(r'Find the radius of the parallel of latitude $25^\circ$N to the nearest km.', r'5,800 km', round(6400*cos(rd(25)))==5800)
P(r'The radius of a parallel of latitude is 5,120 km. Find the latitude to 1 decimal place.', r'$36.9^\circ$, N or S', round(dg(acos(5120/6400)),1)==36.9)
P(r'Find the difference in longitude between (a)~$14^\circ$E and $61^\circ$E, (b)~$28^\circ$W and $17^\circ$E.', r'(a) $47^\circ$; (b) $45^\circ$', 61-14==47 and 28+17==45)
P(r'Find the smaller angle between the meridians $150^\circ$E and $140^\circ$W.', r'$70^\circ$', 360-(150+140)==70)
P(r'Find the distance in nautical miles along the parallel from $(30^\circ\text{S}, 5^\circ\text{E})$ to $(30^\circ\text{S}, 45^\circ\text{E})$, to the nearest whole number.', r'2,078 nautical miles', round(60*40*cos(rd(30)))==2078)
P(r'(JAMB style) Find the distance in nautical miles along the Equator from $12^\circ$W to $23^\circ$E.\wbopts{660}{1,380}{2,100}{2,760}', r'C (2,100)', 60*(12+23)==2100)
P(r'Find the distance in km along the parallel from $(60^\circ\text{N}, 15^\circ\text{W})$ to $(60^\circ\text{N}, 57^\circ\text{E})$, to the nearest km.', r'4,023 km', round(km(72)*c_60)==4023)
P(r'A ship sails due east from $(60^\circ\text{N}, 8^\circ\text{E})$ for 900 nautical miles. Find its new position.', r'$(60^\circ\text{N}, 38^\circ\text{E})$', near(900/(60*c_60)+8,38))
P(r'Find the length of the whole parallel of latitude $20^\circ$N to the nearest km. Take $\cos 20^\circ=0.9397$.', r'37,803 km', round(float(GC)*.9397)==37803)
P(r'(WAEC style) $A$ is at $(40^\circ\text{N}, 30^\circ\text{W})$ and $B$ is at $(40^\circ\text{N}, 150^\circ\text{E})$. Take $\cos 40^\circ=0.7660$. Find, to the nearest km, the distance (a)~along the parallel, (b)~over the North Pole.', r'(a) 15,408 km; (b) 11,175 km', 30+150==180 and round(km(180)*.7660)==15408 and round(km(100))==11175)
M(r'Two places on latitude $60^\circ$N differ in longitude by $20^\circ$. Hauwa wrote: distance $=60\times 20=1{,}200$ nautical miles. What went wrong? Write the correct distance.', r'A parallel is smaller than the Equator, so multiply by $\cos 60^\circ=0.5$. The distance is 600 nautical miles.', near(60*20*c_60,600))
W(r'Lagos is near $(6.5^\circ\text{N}, 3.4^\circ\text{E})$ and Enugu is near $(6.5^\circ\text{N}, 7.5^\circ\text{E})$. Find the distance along the parallel to the nearest 10 km. Take $\cos 6.5^\circ=0.9936$.', r'460 km', abs(km(Q(41,10))*.9936-455.2)<1 and round(km(Q(41,10))*.9936,-1)==460)
W(r'The Earth turns once in 24 hours. How fast does a town on latitude $60^\circ$N move, to the nearest km/h?', r'838 km/h', round(float(GC)*c_60/24)==838)
X(r'Find the radius of the parallel of latitude $60^\circ$S. $R=6{,}400$ km.', r'3,200 km', near(6400*c_60,3200))
X(r'Find the difference in longitude between $35^\circ$W and $20^\circ$E.', r'$55^\circ$', 35+20==55)
X(r'Latitude $60^\circ$, longitudes differ by $10^\circ$. Find the nautical miles.', r'300 nautical miles', near(600*c_60,300))
