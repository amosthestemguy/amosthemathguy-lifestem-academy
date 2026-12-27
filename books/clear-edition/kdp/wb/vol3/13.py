from api import *
_h=open('kdp/wb/vol3/08.py').read().split('#--END TOOLS--')[0].split('\n',1)[1]; exec(_h)   # figure tools

def cut(A,B,C,t,nm='ABCDE',par=True,la=(),u=1):                        # triangle ABC with DE parallel to BC and AD = t AB; la: labels for (AD,DB,AE,EC,DE,BC)
    d,e=A+t*(B-A),A+t*(C-A); o=tri((B,C,A),(nm[1],nm[2],nm[0]))+ln(d,e)+lb(d,'$%s$'%nm[3],150,2)+lb(e,'$%s$'%nm[4],30,2)
    if par: o+=pm(d,e)+pm(B,C)
    la=tuple(la)+('',)*(6-len(la))
    for (p,q,w),t_ in zip(((A,d,C),(d,B,C),(A,e,B),(e,C,B),(d,e,A),(B,C,A)),la):
        if t_: o+=sl(p,q,t_,w)
    return fig(o,u=u)
def simp(a,b): g=Q(a)/Q(b); return g.numerator,g.denominator
def cr(a,b,c,d): return s1(sp.sympify(a)*d-sp.sympify(b)*c)            # solve a/b = c/d
def parts(t,*r): k=Q(t)/sum(r); return [k*i for i in r]
def ssim(p,q):                                                        # common ratio of two sets of sides, or None
    r={Q(a)/Q(b) for a,b in zip(sorted(p),sorted(q))}; return r.pop() if len(r)==1 else None
B0=r'\rule[-11pt]{0pt}{27pt}'

T('13-078',split=3)
R(r'Ratio: same unit, then divide by the common factor. Proportion: \textbf{cross multiply}. Parts in the ratio $2:3$: write $2x$ and $3x$. The geometric mean of $a$ and $b$ is $\sqrt{ab}$.')
F(r'Solve $\dfrac{x+2}{8}=\dfrac{x-1}{5}$.',[
 (r'5(x+2)=\blk(x-1)', r'Cross multiply.'),
 (r'5x+10=8x-\blk', r'Distribute.'),
 (r'18=\blk x', r'Subtract $5x$. Add 8.'),
 (r'x=\blk', r'Check: $\frac{8}{8}=1$ and $\frac{5}{5}=\blk$.')], ['8','8','3','6','1'])
P(r'Simplify: \; (a)~$42:54$ \quad (b)~$4\text{ ft}:16\text{ in}$', r'(a) $7:9$ \; (b) $3:1$', simp(42,54)==(7,9) and simp(48,16)==(3,1))
P(r'A class has 14 boys and 16 girls. Find the ratio of girls to all students.', r'$8:15$', simp(16,30)==(8,15))
P(r'Solve '+B0+r'$\dfrac{x}{14}=\dfrac{9}{21}$.', r'$x=6$', cr(x,14,9,21)==6)
P(r'Solve '+B0+r'$\dfrac{7}{4}=\dfrac{x}{10}$.', r'$x=17.5$', Q(70,4)==Q('17.5'))
P(r'Solve '+B0+r'$\dfrac{x}{x+10}=\dfrac{3}{8}$.', r'$x=6$', cr(x,x+10,3,8)==6)
P(r'Solve '+B0+r'$\dfrac{x+5}{12}=\dfrac{x-1}{4}$.', r'$x=4$', cr(x+5,12,x-1,4)==4)
P(r'The angles of a triangle are in the ratio $3:4:8$. Find each angle.', r'$36°$, $48°$, $96°$', parts(180,3,4,8)==[36,48,96])
P(r'The length and width of a rectangle are in the ratio $9:4$. The perimeter is 78 cm. Find the length and width.', r'27 cm and 12 cm', parts(39,9,4)==[27,12])
P(r'Find the geometric mean: \; (a)~3 and 27 \quad (b)~6 and 10', r'(a) 9 \; (b) $2\sqrt{15}$', sp.sqrt(81)==9 and sp.sqrt(60)==2*sp.sqrt(15))
p1,p2=3*.27,12*.27; hh=6*.27
P(r'Find $h$, the geometric mean of the two parts.'+pic(tri((0j,p1+p2+0j,p1+hh*1j),('','','')),ln(p1+0j,p1+hh*1j,st='densely dashed'),ra(p1+hh*1j,0j,p1+p2+0j,.17),ra(p1+0j,p1+p2+0j,p1+hh*1j,.17),lb(p1/2,'3',270),lb(p1+p2/2,'12',270),lb(p1+hh*.42j,'$h$',0),u=.85), r'$h=6$', sp.sqrt(36)==6 and near(an(p1+hh*1j,0j,p1+p2+0j),90))
M(r'A student simplifies $3\text{ m}:60\text{ cm}$ and gets $1:20$. What went wrong? Write the correct ratio.', r'The units are not the same. $300:60=5:1$', simp(300,60)==(5,1))
W(r'A saltwater mix uses salt and water in the ratio $1:24$ by mass. How much salt is in 500 g of the mix?', r'20 g', parts(500,1,24)[0]==20)
W(r'A nurse gives 5 mL of medicine for each 12 kg of body mass. A child has a mass of 18 kg. How many mL does the child need?', r'7.5 mL', Q(5*18,12)==Q('7.5'))
X(r'Solve $\frac{x}{8}=\frac{15}{20}$.', r'$x=6$', cr(x,8,15,20)==6)
X(r'Find the geometric mean of 5 and 45.', r'15', sp.sqrt(225)==15)
X(r'Simplify $36:48$.', r'$3:4$', simp(36,48)==(3,4))

T('13-079',split=3)
R(r'From $\dfrac ab=\dfrac cd$ you may flip both sides, or switch $b$ and $c$, or add 1: $\dfrac{a+b}{b}=\dfrac{c+d}{d}$. For a scale: $\dfrac{\text{drawing}}{\text{real}}=\dfrac{\text{drawing}}{\text{real}}$.')
F(side(B0+r'$\dfrac{AB}{BC}=\dfrac{4}{5}$ and $AC=63$. Find $AB$ and $BC$.',fig(ln(0,4.5),dot(0j,'A'),dot(2+0j,'B'),dot(4.5+0j,'C'))),[
 (r'AB=4x,\quad BC=\blk x', r'Use the ratio.'),
 (r'4x+5x=\blk,\quad x=\blk', r'The parts add to $AC$.'),
 (r'AB=\blk,\quad BC=\blk', r'Check: the sum is 63.')], ['5','63','7','28','35'])
P(B0+r'$\dfrac ab=\dfrac38$. Find $\dfrac{a+b}{b}$.', r'$\frac{11}{8}$', Q(3,8)+1==Q(11,8))
P(B0+r'$\dfrac xy=\dfrac59$. Find $\dfrac{2x+y}{y}$.', r'$\frac{19}{9}$', 2*Q(5,9)+1==Q(19,9))
P(B0+r'$\dfrac x6=\dfrac{y}{13}$. Find $\dfrac xy$.', r'$\frac{6}{13}$', Q(6*1,13*1)==Q(6,13))
P(B0+r'$Q$ is between $P$ and $R$. $\dfrac{PQ}{QR}=\dfrac38$ and $PR=55$. Find $PQ$ and $QR$.', r'15 and 40', parts(55,3,8)==[15,40])
P(B0+r'$B$ is between $A$ and $C$. $\dfrac{AB}{BC}=\dfrac{3}{7}$ and $AB=12$. Find $BC$ and $AC$.', r'28 and 40', 12*Q(7,3)==28)
A_,B_,C_=1.2+2.0j,0j,3.3+0j
P(B0+r'$\dfrac{AD}{DB}=\dfrac{AE}{EC}=\dfrac34$, $AB=35$, $AE=12$. Find $AD$, $DB$, and $EC$.'+pic(cut(A_,B_,C_,3/7,par=False,u=.9)), r'15, 20, 16', parts(35,3,4)==[15,20] and 12*Q(4,3)==16)
P(r'On a floor plan, 1 in represents 9 ft. A room is 2 in by 3.5 in on the plan. Find the real size and area.', r'18 ft by 31.5 ft; 567 ft$^2$', 2*9*Q('31.5')==567)
P(r'A model train has scale $1:87$. The model is 20 cm long. How long is the real train car in meters?', r'17.4 m', Q(20*87,100)==Q('17.4'))
P(r'On a map, 1 in represents 40 mi. Two cities are 140 mi apart. How far apart are they on the map?', r'3.5 in', Q(140,40)==Q('3.5'))
P(r'A 72 cm board is cut in the ratio $5:7$. How long is each piece?', r'30 cm and 42 cm', parts(72,5,7)==[30,42])
M(B0+r'$\dfrac{AB}{BC}=\dfrac25$ and $AC=21$. A student writes $\dfrac{AB}{21}=\dfrac25$. What went wrong? Find $AB$.', r'21 is the whole, not $BC$. $\frac{AB}{AC}=\frac27$, so $AB=6$.', parts(21,2,5)[0]==6)
W(r'A drawing of a cell has scale $400:1$. In the drawing the cell is 3.2 cm wide. How wide is the real cell in millimeters?', r'0.08 mm', Q(32,400)==Q('0.08'))
W(r'An architect draws a 45 m building with scale 1 cm to 6 m. How tall is the drawing?', r'7.5 cm', Q(45,6)==Q('7.5'))
X(r'$\frac ab=\frac74$. Find $\frac{a+b}{b}$.', r'$\frac{11}{4}$', Q(7,4)+1==Q(11,4))
X(r'Scale: 1 in to 15 ft. A wall is 4 in on the plan. Find its real length.', r'60 ft', 4*15==60)
X(r'A 40 ft rope is cut in the ratio $3:5$. How long is each piece?', r'15 ft and 25 ft', parts(40,3,5)==[15,25])

T('13-080',split=3)
R(r'Similar: matching angles are equal and matching sides have one ratio $k$ (the scale factor). The order of the letters shows the matches. Perimeters have ratio $k$. Areas have ratio $k^2$.')
Z=sss(2.0,1.5,1.25); Z2=tuple(z*1.5+3.2 for z in Z)
F(side(r'$\triangle ABC\sim\triangle DEF$. Find the scale factor $k$ of $\triangle ABC$ to $\triangle DEF$, $x$, and the ratio of the areas.',fig(tri(Z),tri(Z2,'DEF'),sl(Z[0],Z[1],'16',Z[2]),sl(Z[1],Z[2],'10',Z[0]),sl(Z2[0],Z2[1],'24',Z2[2]),sl(Z2[1],Z2[2],'$x$',Z2[0]),u=.78)),[
 (r'k=\dfrac{AB}{DE}=\dfrac{16}{24}=\dfrac{2}{\blk}', r'First and second letters match.'),
 (r'\dfrac{10}{x}=\dfrac23,\quad 2x=\blk,\quad x=\blk', r'$BC$ matches $EF$.'),
 (r'\text{areas: }k^2=\dfrac{4}{\blk}', r'Square the scale factor.')], ['3','30','15','9'])
P(r'$ABCD\sim EFGH$, $AB=14$, $EF=35$, $BC=6$. Find the scale factor of $ABCD$ to $EFGH$. Then find $FG$.', r'$\frac25$; 15', Q(14,35)==Q(2,5) and 6*Q(5,2)==15)
P(r'$\triangle ABC\sim\triangle XYZ$, $AB=9$, $XY=12$, $AC=21$. Find $XZ$.', r'28', 21*Q(12,9)==28)
P(r'$\triangle ABC\sim\triangle DEF$, $m∠B=47°$, $m∠D=68°$. Find $m∠C$ and $m∠F$.', r'$65°$ each', 180-47-68==65)
P(r'Is a $6\times9$ rectangle similar to an $8\times12$ rectangle? Why?', r'Yes, $\frac68=\frac{9}{12}=\frac34$.', Q(6,8)==Q(9,12))
P(r'Is a $4\times7$ rectangle similar to a $6\times9$ rectangle? Why?', r'No, $\frac46\ne\frac79$.', Q(4,6)!=Q(7,9))
P(r'A square and a rhombus both have sides of 8. All the ratios of the sides are 1. Are they similar? Why?', r'Not always. The angles must match too.', 'hand: words')
P(r'Two similar triangles have perimeters 30 and 42. The shortest side of the smaller is 5. Find the shortest side of the larger.', r'7', 5*Q(42,30)==7)
P(r'Two similar figures have sides in the ratio $3:7$. Find the ratio of the perimeters and the ratio of the areas.', r'$3:7$; $9:49$', (3**2,7**2)==(9,49))
P(r'Two similar triangles have scale factor $3:5$. The smaller has perimeter 27 cm and area 36 cm$^2$. Find both for the larger.', r'45 cm; 100 cm$^2$', 27*Q(5,3)==45 and 36*Q(25,9)==100)
P(r'Two similar polygons have areas 48 and 75. Find the ratio of their perimeters.', r'$4:5$', simp(48,75)==(16,25) and sp.sqrt(Rational(16,25))==Rational(4,5))
M(r'Two similar gardens have sides in the ratio $1:3$. The small garden has an area of 20 m$^2$. A student says that the large area is 60 m$^2$. What went wrong? Find the area.', r'Areas use $k^2=9$, not 3. $20\cdot9=180$ m$^2$', 20*3**2==180)
W(r'A 12-inch square pizza costs \$10.80. The price goes by area. How much is a 16-inch square pizza?', r'\$19.20', Q('10.80')*Q(16,12)**2==Q('19.20'))
W(r'A photo is 10 cm by 15 cm. A poster is similar to it, and its short side is 60 cm. Find the long side. How many times the area is the poster?', r'90 cm; 36 times', 15*6==90 and 6**2==36)
X(r'Two similar figures have sides in the ratio $4:9$. Find the ratio of the areas.', r'$16:81$', (4**2,9**2)==(16,81))
X(r'$\triangle ABC\sim\triangle DEF$, $AB=6$, $DE=15$, $BC=8$. Find $EF$.', r'20', 8*Q(15,6)==20)
X(r'Similar figures: $k=3$, small area 11 cm$^2$. Find the large area.', r'99 cm$^2$', 11*9==99)

T('13-081',split=3)
R(r'\textbf{AA:} two equal angles make triangles similar. Look for a shared angle, vertical angles, or parallel lines. With $\seg{DE}∥\seg{BC}$, compare the small triangle with the \textbf{whole} triangle.')
F(side(r'$\seg{DE}∥\seg{BC}$, $AD=8$, $DB=4$, $DE=10$. Find $BC$.',cut(A_,B_,C_,2/3,la=('8','4','','','10','?'))),[
 (r'\triangle ADE\sim\triangle\blkl', r'$∠A$ is shared. $∠ADE≅∠B$ (corresponding).'),
 (r'AB=8+4=\blk', r'Use the whole side.'),
 (r'\dfrac{8}{12}=\dfrac{10}{BC}', r'Matching sides'),
 (r'8\cdot BC=\blk,\quad BC=\blk', r'Cross multiply. Divide by 8.')], ['ABC','12','120','15'])
P(r'$\triangle ABC$: $A=48°$, $B=77°$. $\triangle DEF$: $D=48°$, $E=55°$. Are they similar? Write the statement.', r'Yes, AA. $\triangle ABC\sim\triangle DFE$', 180-48-77==55 and 180-48-55==77)
P(r'$\triangle ABC$: $A=62°$, $B=81°$. $\triangle DEF$: $D=62°$, $E=39°$. Are they similar?', r'No. $m∠C=37°$ and $m∠F=79°$', 180-62-81==37 and 180-62-39==79)
P(r'$\seg{DE}∥\seg{BC}$. Find $BC$.'+pic(cut(A_,B_,C_,3/5,la=('9','6','','','12','?'),u=.9)), r'20', 12*Q(15,9)==20)
P(r'$\seg{DE}∥\seg{BC}$, $D$ is on $\seg{AB}$, $E$ is on $\seg{AC}$. $AD=6$, $AB=21$, $AE=8$. Find $AC$.', r'28', 8*Q(21,6)==28)
th=math.degrees(math.asin(20*math.sin(math.radians(35))/16)); a1,c1=1.2*cis(145),.96*cis(th); b1,d1=-a1*1.5,-c1*1.5
P(r'$\seg{AC}∥\seg{BD}$. Find $ED$.'+pic(ln(a1,b1),ln(c1,d1),ln(a1,c1),ln(b1,d1),pm(a1,c1),pm(d1,b1),lb(a1,'$A$',150,2),lb(c1,'$C$',30,2),lb(b1,'$B$',330,2),lb(d1,'$D$',210,2),lb(0j,'$E$',95,5),sl(a1,0j,'20',c1),sl(0j,b1,'30',d1),sl(0j,c1,'16',a1),sl(d1,0j,'?',b1)), r'24', 16*Q(30,20)==24 and near(a1.imag,c1.imag))
P(r'$\seg{AB}$ and $\seg{CD}$ meet at $E$, and $\seg{AC}∥\seg{BD}$. $AE=10$, $EB=25$, $EC=14$. Find $ED$.', r'35', 14*Q(25,10)==35)
P(r'A 5 ft student casts an 8 ft shadow. At the same time a flagpole casts a 40 ft shadow. How tall is the pole?', r'25 ft', 5*Q(40,8)==25)
P(r'You see the top of a tower in a mirror on the ground. Your eyes are 1.5 m high. The mirror is 2 m from you and 24 m from the tower. How tall is the tower?', r'18 m', Q('1.5')*Q(24,2)==18)
P(r'$∠C$ is a right angle and $\seg{CD}⊥\seg{AB}$. $AD=3$ and $DB=27$. Find $CD$.', r'9', sp.sqrt(81)==9)
P(r'Given: $\seg{AC}∥\seg{BD}$; $\seg{AB}$ and $\seg{CD}$ meet at $E$. Prove: $\triangle AEC\sim\triangle BED$. Write the missing reasons.'+proof([(r'$\seg{AC}∥\seg{BD}$','_'),(r'$∠AEC≅∠BED$','_'),(r'$∠A≅∠B$','_'),(r'$\triangle AEC\sim\triangle BED$','_')]), r'1.~Given \; 2.~Vertical angles \; 3.~Alternate interior angles \; 4.~AA', 'hand: proof')
M(r'$\seg{DE}∥\seg{BC}$, $AD=5$, $DB=10$, $DE=7$. A student writes $\dfrac{5}{10}=\dfrac{7}{BC}$ and gets 14. What went wrong? Find $BC$.', r'Use the whole side $AB=15$: $\frac{5}{15}=\frac{7}{BC}$, so $BC=21$.', 7*Q(15,5)==21)
W(r'A surveyor holds a 2 m pole upright. Its shadow is 1.6 m. A cliff casts a 36 m shadow at the same time. How high is the cliff?', r'45 m', 2*Q(36)/Q('1.6')==45)
W(r'A wheelchair ramp rises 1 ft for every 12 ft along the ground. The door is 2.5 ft high. How far along the ground does the ramp go?', r'30 ft', 12*Q('2.5')==30)
X(r'Two right triangles each have a $28°$ angle. Are they similar? Why?', r'yes, AA', 180-90-28==62)
X(r'A 6 ft person casts a 9 ft shadow. A tree casts a 24 ft shadow. How tall is it?', r'16 ft', 6*Q(24,9)==16)
X(r'$\triangle ABC$: $A=30°$, $B=70°$. $\triangle DEF$: $D=80°$, $E=30°$. Similar?', r'yes, AA', {180-100,30,70}=={80,30,180-110})

T('13-082',split=3)
R(r'\textbf{SSS:} put both sets of sides in order. All three ratios must be equal. \textbf{SAS:} two ratios are equal, and the angle \textbf{between} those sides is equal.')
F(r'Are triangles with sides 12, 8, 14 and 21, 12, 18 similar?',[
 (r'8,\ 12,\ 14\quad\text{and}\quad 12,\ \blk,\ \blk', r'Put both in order.'),
 (r'\dfrac{8}{12}=\dfrac{2}{3}\qquad\dfrac{12}{18}=\dfrac23\qquad\dfrac{14}{21}=\dfrac{2}{\blk}', r'Short, middle, long'),
 (r'\text{All three ratios are \blkl.}', r'So they are similar by \blkl.')], ['18','21','3','equal','SSS'])
P(r'Sides 6, 9, 12 and 10, 15, 20. Are the triangles similar? Find $k$.', r'Yes, SSS, $k=\frac35$', ssim((6,9,12),(10,15,20))==Q(3,5))
P(r'Sides 5, 8, 11 and 10, 16, 21. Are the triangles similar? Why?', r'No, $\frac{11}{21}\ne\frac12$.', ssim((5,8,11),(10,16,21)) is None and Q(5,10)==Q(8,16)==Q(1,2))
P(r'Sides 28, 12, 20 and 9, 21, 15. Are the triangles similar? Find $k$.', r'Yes, SSS, $k=\frac43$', ssim((28,12,20),(9,21,15))==Q(4,3))
P(r'Sides 6, 10, 13 are similar to 18, 30, $x+4$. Find $x$.', r'$x=35$', 13*3-4==35)
Zs=(0j,1.5+0j,1.2*cis(55)); Zl=tuple(3.0+1.5*z for z in Zs)
P(r'Are the triangles similar? Why?'+pic(tri(Zs),tri(Zl,'DEF'),ang(Zs[0],Zs[1],Zs[2],r'\footnotesize$55°$',r=.2,R=.52),ang(Zl[0],Zl[1],Zl[2],r'\footnotesize$55°$',r=.25,R=.6),sl(Zs[0],Zs[1],'10',Zs[2]),sl(Zs[0],Zs[2],'8',Zs[1]),sl(Zl[0],Zl[1],'15',Zl[2]),sl(Zl[0],Zl[2],'12',Zl[1]),u=1.05), r'Yes, SAS. $\frac{10}{15}=\frac{8}{12}=\frac23$', Q(10,15)==Q(8,12)==Q(2,3) and near(1.2/1.5,.8))
P(r'$AB=9$, $AC=6$, $m∠A=75°$. $DE=12$, $DF=9$, $m∠D=75°$. Are the triangles similar? Why?', r'No, $\frac{9}{12}\ne\frac69$.', Q(9,12)!=Q(6,9))
P(r'$∠B≅∠E$, $AB=10$, $BC=16$, $DE=25$. Find $EF$ so that $\triangle ABC\sim\triangle DEF$.', r'40', 16*Q(25,10)==40)
P(r'A triangle has sides 9, 12, 18. A similar triangle has its longest side 30. Find its other sides.', r'15 and 20', (9*Q(30,18),12*Q(30,18))==(15,20))
P(r'$D$ is on $\seg{AB}$ and $E$ is on $\seg{AC}$. $AB=20$, $AC=24$, $BC=28$, $AD=15$, $AE=18$. Is $\triangle ADE\sim\triangle ABC$? Find $DE$.', r'Yes, SAS ($\frac34$, shared $∠A$). $DE=21$', Q(15,20)==Q(18,24)==Q(3,4) and 28*Q(3,4)==21)
P(r'Given: $AB=3\cdot DE$, $BC=3\cdot EF$, $∠B≅∠E$. Prove: $\triangle ABC\sim\triangle DEF$.'+LINES%3, r'(1)~$AB=3DE$, $BC=3EF$, $∠B≅∠E$ (Given). (2)~$\frac{AB}{DE}=3$ and $\frac{BC}{EF}=3$ (Division). (3)~$\triangle ABC\sim\triangle DEF$ (SAS Similarity).', 'hand: proof')
M(r'Sides 4, 5, 6 and 6, 7, 8. A student says, “Each side is 2 longer, so the triangles are similar.” What went wrong?', r'Similar means equal ratios, not equal differences. $\frac46\ne\frac57$', ssim((4,5,6),(6,7,8)) is None)
W(r'A real sail has sides 6 m, 9 m, and 10 m. A model has sides 18 cm, 27 cm, and 30 cm. Is the model similar to the sail? What is the scale?', r'Yes, SSS. 3 cm for each 1 m', ssim((6,9,10),(18,27,30))==Q(1,3))
W(r'Two roof frames each have a $110°$ angle at the top. Frame 1 has top sides of 8 ft and 8 ft. Frame 2 has top sides of 14 ft and 14 ft. Are they similar? Why?', r'Yes, SAS. Both ratios are $\frac47$.', Q(8,14)==Q(4,7))
X(r'Sides 3, 4, 6 and 12, 16, 24. Are the triangles similar?', r'yes, SSS, $k=\frac14$', ssim((3,4,6),(12,16,24))==Q(1,4))
X(r'Sides 5, 6, 9 are similar to 15, 18, $x$. Find $x$.', r'$x=27$', 9*3==27)
X(r'Sides 2, 3, 4 and 6, 9, 11. Are the triangles similar?', r'no, $\frac{4}{11}\ne\frac13$', ssim((2,3,4),(6,9,11)) is None)

T('13-083',split=3)
R(r'If $\seg{DE}∥\seg{BC}$, then $\dfrac{AD}{DB}=\dfrac{AE}{EC}$. If the ratios are equal, the lines are parallel. If $\ray{AD}$ bisects $∠A$, then $\dfrac{BD}{DC}=\dfrac{AB}{AC}$.')
F(side(r'$\seg{DE}∥\seg{BC}$. Find $x$ and $AE$.',cut(A_,B_,C_,.4,la=('6','9','$x$','$x+4$'))),[
 (r'\dfrac{6}{9}=\dfrac{x}{\blk}', r'Part over part on both sides'),
 (r'6(x+4)=\blk x', r'Cross multiply.'),
 (r'24=\blk x,\quad x=\blk', r'Subtract $6x$. Divide.'),
 (r'AE=8,\quad EC=\blk', r'Check: $\frac69=\frac{8}{12}$.')], ['$x+4$','9','3','8','12'])
P(r'$\seg{DE}∥\seg{BC}$. Find $EC$.'+pic(cut(A_,B_,C_,2/5,la=('10','15','12','?'),u=.9)), r'18', 12*Q(15,10)==18)
P(r'$\seg{DE}∥\seg{BC}$, $AD=9$, $DB=12$, $EC=20$. Find $AE$.', r'15', 20*Q(9,12)==15)
P(r'$\seg{DE}∥\seg{BC}$, $AD=x$, $DB=x+6$, $AE=5$, $EC=8$. Find $x$.', r'$x=10$', cr(x,x+6,5,8)==10)
P(r'$\seg{DE}∥\seg{BC}$, $AD=8$, $DB=6$, $AC=21$. Find $AE$ and $EC$.', r'12 and 9', parts(21,8,6)==[12,9])
P(r'$AD=6$, $DB=15$, $AE=8$, $EC=20$. Is $\seg{DE}∥\seg{BC}$? Why?', r'Yes. Both ratios are $\frac25$.', Q(6,15)==Q(8,20)==Q(2,5))
P(r'$AD=9$, $DB=6$, $AE=10$, $EC=7$. Is $\seg{DE}∥\seg{BC}$? Why?', r'No, $\frac96\ne\frac{10}{7}$.', Q(9,6)!=Q(10,7))
def three(p,q,la,ta=100,tb=62,H=1.5,g=1.6,u=1):                          # three parallel lines; the gaps are in the ratio p:q
    y=[H,H*q/(p+q),0]; o=''; X1=[complex(v/math.tan(math.radians(ta)),v) for v in y]; X2=[complex(g+v/math.tan(math.radians(tb)),v) for v in y]
    for v in y: o+=ln(complex(-.7,v),complex(g+1.6,v),st='<->')+pm(complex(.55,v),complex(1.0,v))
    o+=ln(X1[2]-.3*cis(ta),X1[0]+.3*cis(ta))+ln(X2[2]-.3*cis(tb),X2[0]+.3*cis(tb))
    for (i,j),(l,r) in zip(((0,1),(1,2)),la): o+=lb((X1[i]+X1[j])/2,l,180)+lb((X2[i]+X2[j])/2,r,0)
    return fig(o,u=u)
P(r'The three lines are parallel. Find $x$.'+pic(three(8,12,(('8','10'),('12','$x$')),u=.9)), r'$x=15$', cr(8,12,10,x)==15)
P(r'Three parallel lines cut one transversal into 4 and 7. The two parts on another add to 33. Find them.', r'12 and 21', parts(33,4,7)==[12,21])
c_,b_,a_1=12/7,18/7,20/7; xx=(a_1**2+c_**2-b_**2)/(2*a_1); Ab=complex(xx,math.sqrt(c_**2-xx**2)); Db=8/7+0j
P(r'$\ray{AD}$ bisects $∠A$. Find $DC$.'+pic(poly(0j,a_1+0j,Ab),ln(Ab,Db),lb(0j,'$B$',215,2),lb(a_1+0j,'$C$',325,2),lb(Ab,'$A$',90,2),lb(Db,'$D$',270,2),ang(Ab,0j,Db,r=.3),ang(Ab,Db,a_1+0j,r=.36),sl(0j,Ab,'12',a_1+0j),sl(Ab,a_1+0j,'18',0j),lb(Db/2,'8',270),lb((Db+a_1)/2,'?',270)), r'12', 8*Q(18,12)==12 and near(an(Ab,0j,Db),an(Ab,Db,a_1+0j)))
P(r'$\ray{AD}$ bisects $∠A$. $D$ is on $\seg{BC}$. $AB=16$, $AC=24$, $BC=30$. Find $BD$ and $DC$.', r'12 and 18', parts(30,16,24)==[12,18])
M(r'$\seg{DE}∥\seg{BC}$, $AD=6$, $AB=18$, $AE=7$. A student writes $\dfrac{6}{18}=\dfrac{7}{EC}$ and gets 21. What went wrong? Find $EC$.', r'18 is the whole side. $DB=12$: $\frac{6}{12}=\frac{7}{EC}$, so $EC=14$.', 7*Q(18-6,6)==14)
W(r'Three parallel streets cut two avenues. The parts of 1st Avenue are 90 m and 150 m. The first part of 2nd Avenue is 105 m. Find the second part.', r'175 m', 105*Q(150,90)==175)
W(r'A shelf is parallel to the floor in an A-shaped bookcase. The left leg is cut into 40 cm (top) and 60 cm. The top part of the right leg is 44 cm. How long is the bottom part?', r'66 cm', 44*Q(60,40)==66)
X(r'$\seg{DE}∥\seg{BC}$, $AD=3$, $DB=9$, $AE=5$. Find $EC$.', r'15', 5*Q(9,3)==15)
X(r'$\ray{AD}$ bisects $∠A$, $D$ on $\seg{BC}$, $AB=6$, $AC=9$, $BD=4$. Find $DC$.', r'6', 4*Q(9,6)==6)
X(r'Three parallel lines cut parts 2 and 5 on one line, 6 and $x$ on another. Find $x$.', r'$x=15$', 6*Q(5,2)==15)

def dil(p,k,c=(0,0)): return tuple(Q(k)*(Q(a)-b)+b for a,b in zip(p,c))
T('13-084',split=3)
R(r'Center $(0,0)$: $(x,y)\rightarrow(kx,ky)$. Center $(a,b)$: subtract the center, multiply by $k$, add the center back. $k=\dfrac{\text{image}}{\text{preimage}}$. Areas are multiplied by $k^2$.')
F(r'Dilate $(5,-1)$ with center $(3,2)$ and $k=4$.',[
 (r'(5-3,\;-1-2)=(2,\;\blk)', r'Subtract the center.'),
 (r'(4\cdot2,\;4\cdot(-3))=(\blk,\;\blk)', r'Multiply by $k$.'),
 (r'(8+3,\;-12+2)=(\blk,\;\blk)', r'Add the center back.')], ['$-3$','8','$-12$','11','$-10$'])
P(r'Dilate $(-2,7)$ with center $(0,0)$ and $k=3$.', r'$(-6,21)$', dil((-2,7),3)==(-6,21))
P(r'Dilate $(10,-4)$ with center $(0,0)$ and $k=\frac12$. Then dilate $(10,-4)$ with $k=-1$.', r'$(5,-2)$; $(-10,4)$', dil((10,-4),Q(1,2))==(5,-2) and dil((10,-4),-1)==(-10,4))
P(r"Dilate $A(1,2)$, $B(2,0)$, $C(-1,-1)$ with center $(0,0)$ and $k=2$. Draw both triangles. Write $A'$, $B'$, $C'$."+blank(5,.3), r"$A'(2,4)$, $B'(4,0)$, $C'(-2,-2)$", [dil(p,2) for p in ((1,2),(2,0),(-1,-1))]==[(2,4),(4,0),(-2,-2)])
g1=(1+1j,2+1j,1+2j); g2=tuple(3*z for z in g1)
P(r'Center $(0,0)$. The small triangle is the preimage. Find $k$. Is it an enlargement or a reduction?'+pic(gr(-1,7,-1,7,poly(*g1,st='thick'),poly(*g2,st='thick'),*[ln(0j,z,st='densely dotted') for z in g2],u=.36)), r'$k=3$; enlargement', [dil((int(z.real),int(z.imag)),3) for z in g1]==[(int(z.real),int(z.imag)) for z in g2])
P(r'Center $(0,0)$: $(8,-12)$ goes to $(6,-9)$. Find $k$. Is it an enlargement or a reduction?', r'$k=\frac34$; reduction', dil((8,-12),Q(3,4))==(6,-9))
P(r'A 15 cm side goes to a 25 cm side. Find $k$. Then find the ratio of the image area to the preimage area.', r'$\frac53$; $25:9$', Q(25,15)==Q(5,3) and Q(5,3)**2==Q(25,9))
P(r'$k=4$. The preimage has area 6 cm$^2$ and perimeter 11 cm. Find the area and perimeter of the image.', r'96 cm$^2$; 44 cm', 6*16==96 and 11*4==44)
P(r'Dilate $(1,6)$ with center $(4,3)$ and $k=2$.', r'$(-2,9)$', dil((1,6),2,(4,3))==(-2,9))
P(r'Dilate $(9,7)$ with center $(1,-1)$ and $k=\frac14$.', r'$(3,1)$', dil((9,7),Q(1,4),(1,-1))==(3,1))
P(r'Dilate $(-1,4)$ with center $(0,0)$ and $k=3$. Then translate 2 left and 5 down.', r'$(-5,7)$', tuple(a+b for a,b in zip(dil((-1,4),3),(-2,-5)))==(-5,7))
M(r'A dilation sends a length of 8 to a length of 20. A student writes $k=\frac{8}{20}$. What went wrong? Find $k$.', r'It is image over preimage: $k=\frac{20}{8}=\frac52$.', Q(20,8)==Q(5,2))
W(r'A microscope shows a cell with $k=250$. The real cell is 0.06 mm wide. How wide is the image?', r'15 mm', Q('0.06')*250==15)
W(r'A 4 in by 6 in photo is enlarged with $k=1.5$. Find the new size. How many times the old area is the new area?', r'6 in by 9 in; 2.25 times', 4*1.5==6 and 6*1.5==9 and 1.5**2==2.25)
X(r'Dilate $(3,-5)$ with center $(0,0)$ and $k=4$.', r'$(12,-20)$', dil((3,-5),4)==(12,-20))
X(r'Center $(0,0)$: $(2,7)$ goes to $(10,35)$. Find $k$.', r'$k=5$', dil((2,7),5)==(10,35))
X(r'$k=\frac13$. The preimage has area 45 cm$^2$. Find the image area.', r'5 cm$^2$', 45*Q(1,9)==5)
