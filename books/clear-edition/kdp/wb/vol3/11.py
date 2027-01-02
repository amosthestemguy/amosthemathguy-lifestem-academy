from api import *
exec(open('kdp/wb/vol3/08.py').read().split('#--END TOOLS--')[0].split('\n',1)[1])   # figure tools

def d2(p,q): return (p[0]-q[0])**2+(p[1]-q[1])**2                     # distance squared, exact
def D(p,q): return sp.sqrt(d2(p,q))
def sides(*z): return sorted([d2(z[0],z[1]),d2(z[1],z[2]),d2(z[0],z[2])])
def mv(Z,by=0j,turn=0,flip=False,c=None):                             # move a copy of a figure: flip left-right, turn, then slide
    c=sum(Z)/len(Z) if c is None else c
    return tuple(((-(z-c).conjugate() if flip else z-c)*cis(turn))+c+by for z in Z)
def two(Z,n1,n2,by=3+0j,turn=0,flip=False,t=(),a=(),r=(),u=1,extra='',e2=''):   # two congruent triangles; t: ((i,j,ticks),..) a: ((vertex,arcs),..) r: right-angle vertices
    W=mv(Z,by,turn,flip); o=''
    for q,n in ((Z,n1),(W,n2)):
        o+=tri(q,n)
        for i,j,k in t: o+=tk(q[i],q[j],k)
        for i,k in a: o+=ang(q[i],q[(i+1)%3],q[(i+2)%3],n=k)
        for i in r: o+=ra(q[i],q[(i+1)%3],q[(i+2)%3])
    return fig(o,u=u)

T('11-064',split=3)
R(r'The angles of a triangle add to $180°$. An exterior angle equals the sum of the two \textbf{remote} (far) interior angles. The acute angles of a right triangle add to $90°$.')
A,B,C=asa(2.4,45,71); D_=B+1.1
F(side(r'$m∠A=(3x)°$ and $m∠C=(4x+4)°$. Find $x$, $m∠A$, and $m∠C$.',fig(tri((A,B,C)),ln(B,D_,st='->'),dot(D_-.12,'D',270),ang(B,D_,C,r'\scriptsize$109°$',r=.2,R=.5))),[
 (r'3x+(4x+4)=\blk', r'The exterior angle equals the two far angles.'),
 (r'7x=105,\quad x=\blk', r'Subtract 4. Divide by 7.'),
 (r'm∠A=\blk°,\quad m∠C=\blk°', r'Put $x$ back. Check: $45+64=109$.')], ['109','15','45','64'])
Z=asa(2.7,38,67)
P(r'Find $m∠C$.'+pic(tri(Z),ang(Z[0],Z[1],Z[2],'$38°$'),ang(Z[1],Z[2],Z[0],'$67°$')), r'$75°$', 180-38-67==75)
P(r'The sides are 7, 7, and 10. The angles are $44°$, $44°$, and $92°$. Classify the triangle by sides and by angles.', r'isosceles, obtuse', 44+44+92==180 and 92>90)
P(r'Two angles of a triangle are $29°$ and $61°$. Find the third angle. Classify the triangle by angles.', r'$90°$; right', 180-29-61==90)
v=s1(9*x-180)
P(r'The angles of a triangle are $(2x)°$, $(3x)°$, and $(4x)°$. Find $x$ and the angles.', r'$x=20$; $40°$, $60°$, $80°$', v==20 and [2*v,3*v,4*v]==[40,60,80])
Z=asa(2.2,58,66)
P(r'Find $m∠CBD$.'+pic(tri(Z),ln(Z[1],Z[1]+1.2,st='->'),dot(Z[1]+1.05,'D',270),ang(Z[0],Z[1],Z[2],'$58°$'),ang(Z[2],Z[0],Z[1],'$56°$')), r'$114°$', 58+56==114 and near(an(Z[2],Z[0],Z[1]),56))
v=s1(5*x-2+4*x+1-(8*x+12))
P(r'An exterior angle is $(8x+12)°$. The two remote interior angles are $(5x-2)°$ and $(4x+1)°$. Find $x$ and the exterior angle.', r'$x=13$; $116°$', v==13 and 8*v+12==116 and 5*v-2+4*v+1==116)
v=s1(3*x+7+2*x+8-90)
P(r'The acute angles of a right triangle are $(3x+7)°$ and $(2x+8)°$. Find both angles.', r'$52°$ and $38°$', v==15 and 3*v+7==52 and 2*v+8==38)
P(r'$A(0,0)$, $B(4,2)$, $C(-1,2)$. Find the squared side lengths. Classify $\triangle ABC$ by sides. Is it a right triangle?', r'$AB^2=20$, $AC^2=5$, $BC^2=25$: scalene; right, because $20+5=25$', (d2((0,0),(4,2)),d2((0,0),(-1,2)),d2((4,2),(-1,2)))==(20,5,25))
P(r'Can a triangle have two obtuse angles? Explain.', r'No. Two obtuse angles add to more than $180°$.', 90+90==180)
P(r'$m∠P=2(m∠Q)$ and $m∠R=m∠Q+20°$. Find all three angles.', r'$m∠P=80°$, $m∠Q=40°$, $m∠R=60°$', s1(2*x+x+x+20-180)==40)
Z=asa(2.3,62,53)
M(r'A student writes $m∠1=62°+53°=115°$ for this picture. What went wrong? Find $m∠1$.'+pic(tri(Z,('','','')),ln(Z[1],Z[1]+1.2,st='->'),ang(Z[0],Z[1],Z[2],'$62°$'),ang(Z[1],Z[2],Z[0],'$53°$'),at(Z[1]+.35+.28j,'$1$')), r'$53°$ is next to $∠1$, not far from it. $m∠1=180°-53°=127°$', 180-53==127 and 62+(180-62-53)==127)
W(r'A roof has the shape of an isosceles triangle. The angle at the top is $116°$. Find the angle at each side.', r'$32°$', Q(180-116,2)==32)
W(r'A ladder stands on flat ground and leans on a vertical wall. It makes a $71°$ angle with the ground. What angle does it make with the wall?', r'$19°$', 90-71==19)
X(r'Two angles of a triangle are $47°$ and $85°$. Find the third.', r'$48°$', 180-47-85==48)
X(r'The remote interior angles are $36°$ and $78°$. Find the exterior angle.', r'$114°$', 36+78==114)
X(r'A right triangle has a $23°$ angle. Find the other acute angle.', r'$67°$', 90-23==67)

T('11-065',split=3)
R(r'In $\triangle ABC≅\triangle XYZ$ the \textbf{order} tells the matches: $A↔X$, $B↔Y$, $C↔Z$. Matching parts are congruent. If two pairs of angles are congruent, so is the third.'.replace('↔',r'\leftrightarrow '))
F(r'$\triangle DEF≅\triangle KLM$. \; $m∠D=48°$, \; $m∠L=77°$, \; $EF=9$, \; $LM=2x-5$. Find $m∠F$ and $x$.',[
 (r'm∠E=m∠L=\blk°', r'E is second. L is second.'),
 (r'm∠F=180°-48°-77°=\blk°', r'Triangle sum'),
 (r'\seg{EF}\text{ matches }\blkl', r'Second and third letters'),
 (r'2x-5=\blk,\quad x=\blk', r'Add 5. Divide by 2.')], ['77','55',r'$\seg{LM}$','9','7'])
P(r'$\triangle PQR≅\triangle WUV$. Write the three pairs of congruent angles.', r'$∠P≅∠W$, $∠Q≅∠U$, $∠R≅∠V$', dict(zip('PQR','WUV'))=={'P':'W','Q':'U','R':'V'})
P(r'$\triangle PQR≅\triangle WUV$. Write the three pairs of congruent sides.', r'$\seg{PQ}≅\seg{WU}$, $\seg{QR}≅\seg{UV}$, $\seg{PR}≅\seg{WV}$', dict(zip('PQR','WUV'))=={'P':'W','Q':'U','R':'V'})
Z=sss(2.1,1.7,1.3)
P(r'Write a congruence statement.'+pic(two(Z,'ABC','RST',by=2.9+0j,flip=True,t=((0,1,1),(1,2,2),(0,2,3)),a=((0,1),(1,2),(2,3)))), r'$\triangle ABC≅\triangle RST$', 'hand: marks')
P(r'$\triangle ABC≅\triangle RST$. $AB=12$, $ST=8$, $AC=15$. Find $RS$, $BC$, and $RT$.', r'$RS=12$, $BC=8$, $RT=15$', dict(zip('ABC','RST'))['B']+dict(zip('ABC','RST'))['C']=='ST')
P(r'$\triangle GHJ≅\triangle NPQ$. $m∠G=(5x-6)°$ and $m∠N=(3x+24)°$. Find $x$ and $m∠G$.', r'$x=15$; $69°$', s1(5*x-6-(3*x+24))==15 and 5*15-6==69)
P(r'$\triangle ABC≅\triangle DEF$. $m∠A=63°$, $m∠F=41°$. Find $m∠B$.', r'$76°$', 180-63-41==76)
P(r'$∠A≅∠X$ and $∠B≅∠Y$. $m∠A=52°$, $m∠B=74°$, $m∠Z=(6x)°$. Find $x$. Name the theorem.', r'$x=9$; Third Angles Theorem', Q(180-52-74,6)==9)
P(r'$ABCD≅EFGH$. $AB=3y+1$, $EF=22$, $m∠C=88°$. Find $y$ and $m∠G$.', r'$y=7$; $m∠G=88°$', s1(3*x+1-22)==7)
Z=(0j,2.6+0j,.9+1.3j)
K=(0j,2.6+0j,3.5+1.3j,.9+1.3j)
P(r'Write the congruence statement for the two triangles.'+pic(poly(*K),ln(K[1],K[3]),names(K,'JKLM'),tk(K[0],K[1],1),tk(K[2],K[3],1),tk(K[0],K[3],2),tk(K[1],K[2],2)), r'$\triangle JKM≅\triangle LMK$', near(abs(K[0]-K[1]),abs(K[2]-K[3])) and near(abs(K[0]-K[3]),abs(K[2]-K[1])))
P(r'Use the figure in Problem 9. Which side is in both triangles? Name the property that says it is congruent to itself.', r'$\seg{KM}$; Reflexive Property', 'hand: a definition')
M(r'$\triangle ABC≅\triangle MKL$. A student writes $\seg{BC}≅\seg{MK}$. What went wrong? Write the correct match.', r'B and C are the second and third letters. $\seg{BC}≅\seg{KL}$', dict(zip('ABC','MKL'))['B']+dict(zip('ABC','MKL'))['C']=='KL')
W(r'A factory cuts triangular tiles that are all congruent. One tile has sides 6 cm, 8 cm, and 11 cm. What is the total edge length of 40 tiles?', r'1,000 cm', 40*(6+8+11)==1000)
W(r'Two congruent street signs are triangles. One has angles of $35°$ and $35°$. What is the largest angle of the other sign?', r'$110°$', 180-70==110)
X(r'$\triangle ABC≅\triangle XYZ$. Which side matches $\seg{AC}$?', r'$\seg{XZ}$', dict(zip('ABC','XYZ'))['C']=='Z')
X(r'$\triangle RST≅\triangle DEF$. $m∠S=39°$. Name another $39°$ angle.', r'$∠E$', dict(zip('RST','DEF'))['S']=='E')
X(r'$\triangle ABC≅\triangle DEF$, $AB=4x$, $DE=52$. Find $x$.', r'$x=13$', 52/4==13)

T('11-066',split=3)
R(r'\textbf{SSS:} If three sides of one triangle are congruent to three sides of another, the triangles are congruent. Look for a shared side. On a graph use $d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}$.')
K=(0j,1.9+1j,3.2+0j,1.9-1j)
F(side(r'Given: $\seg{AB}≅\seg{AD}$, $\seg{CB}≅\seg{CD}$. \; Prove: $\triangle ABC≅\triangle ADC$.',fig(poly(*K),ln(K[0],K[2]),names(K,'ABCD'),tk(K[0],K[1]),tk(K[0],K[3]),tk(K[1],K[2],2),tk(K[3],K[2],2))),[
 (r'1.\;\seg{AB}≅\seg{AD},\;\seg{CB}≅\seg{CD}', r'\blkl'),
 (r'2.\;\seg{AC}≅\blkl', r'Reflexive Property'),
 (r'3.\;\triangle ABC≅\triangle ADC', r'\blkl')], ['Given',r'$\seg{AC}$','SSS'])
Z=sss(2.2,1.8,1.4)
P(r'Are the triangles congruent by SSS? If yes, write the statement.'+pic(two(Z,'EFG','PQR',by=3+0j,turn=0,flip=True,t=((0,1,1),(1,2,2),(0,2,3)))), r'Yes. $\triangle EFG≅\triangle PQR$', 'hand: marks')
P(r'$AB=7$, $BC=9$, $AC=12$. $XY=9$, $YZ=12$, $XZ=7$. Are the triangles congruent? Write the statement.', r'Yes. $\triangle ABC≅\triangle ZXY$', (lambda L,M:[M[''.join(sorted(dict(zip('ABC','ZXY'))[k] for k in e))] for e in L]==list(L.values()))({'AB':7,'BC':9,'AC':12},{'XY':9,'YZ':12,'XZ':7}))
P(r'$DE=5$, $EF=8$, $DF=10$. $KL=8$, $LM=5$, $KM=11$. Are the triangles congruent? Why?', r'No. $10\ne11$', sorted([5,8,10])!=sorted([8,5,11]))
P(r'$\triangle ABC≅\triangle DEF$ by SSS needs three pairs. We know $\seg{AB}≅\seg{DE}$ and $\seg{AC}≅\seg{DF}$. What else is needed?', r'$\seg{BC}≅\seg{EF}$', 'hand: SSS')
v=s1(3*x-4-(x+10))
P(r'$AB=DE=8$ and $BC=EF=12$. $AC=3x-4$ and $DF=x+10$. For what $x$ are the triangles congruent?', r'$x=7$', v==7 and 3*v-4==17 and 8+12>17)
a1=((0,0),(3,1),(1,4)); b1=((5,2),(8,3),(6,6))
P(r'$A(0,0)$, $B(3,1)$, $C(1,4)$ and $D(5,2)$, $E(8,3)$, $F(6,6)$. Find $AB$, $DE$, $BC$, $EF$, $AC$, $DF$. Is $\triangle ABC≅\triangle DEF$?', r'Yes. $AB=DE=\sqrt{10}$, $BC=EF=\sqrt{13}$, $AC=DF=\sqrt{17}$', [d2(*p) for p in ((a1[0],a1[1]),(a1[1],a1[2]),(a1[0],a1[2]))]==[10,13,17]==[d2(*p) for p in ((b1[0],b1[1]),(b1[1],b1[2]),(b1[0],b1[2]))])
P(r'$P(0,0)$, $Q(4,0)$, $R(1,2)$ and $S(0,0)$, $T(4,0)$, $U(1,-3)$. Is $\triangle PQR≅\triangle STU$? Show lengths.', r'No. $PR=\sqrt5$ but $SU=\sqrt{10}$, and $\seg{TU}$ is $3\sqrt2$.', sides((0,0),(4,0),(1,2))==[5,13,16] and sides((0,0),(4,0),(1,-3))==[10,16,18])
q=(0j,2.4+0j,3.1+1.3j,.7+1.3j)
P(r'Given: $\seg{WX}≅\seg{YZ}$, $\seg{XY}≅\seg{ZW}$. Prove: $\triangle WXZ≅\triangle YZX$. Write the missing reasons.'+pic(poly(*q),ln(q[1],q[3]),names(q,'WXYZ'),u=.85)+proof([(r'$\seg{WX}≅\seg{YZ}$','_'),(r'$\seg{XY}≅\seg{ZW}$','_'),(r'$\seg{XZ}≅\seg{ZX}$','_'),(r'$\triangle WXZ≅\triangle YZX$','_')]), r'1.~Given \; 2.~Given \; 3.~Reflexive Property \; 4.~SSS', near(abs(q[0]-q[1]),abs(q[2]-q[3])) and near(abs(q[1]-q[2]),abs(q[3]-q[0])))
q=sss(2.8,1.75,1.75)
P(r'Given: $\seg{PQ}≅\seg{PR}$, and $M$ is the midpoint of $\seg{QR}$. Prove: $\triangle PQM≅\triangle PRM$.'+pic(tri((q[0],q[1],q[2]),'QRP'),ln(q[2],mid(q[0],q[1])),dot(mid(q[0],q[1]),'M',270),tk(q[0],q[2]),tk(q[1],q[2]),u=.85)+LINES%4, r'(1)~$\seg{PQ}≅\seg{PR}$ (Given). (2)~$\seg{QM}≅\seg{RM}$ (Definition of midpoint). (3)~$\seg{PM}≅\seg{PM}$ (Reflexive). (4)~$\triangle PQM≅\triangle PRM$ (SSS).', 'hand: proof')
P(r'A four-sided frame has sides 3, 5, 3, 5. Do the four sides fix its shape? Now add one diagonal bar. Does that fix the shape? Why?', r'No, it can lean. Yes, the bar makes two triangles, and SSS fixes each one.', 'hand: words')
M(r'The angles of one triangle are $50°$, $60°$, $70°$. Another triangle has the same angles. A student says that they are congruent. What went wrong?', r'Equal angles do not fix the size. SSS needs three pairs of equal sides.', 50+60+70==180)
W(r'A gate sags into a slanted shape. A worker adds one diagonal board. Why does the gate keep its shape now?', r'The board makes two triangles. By SSS, a triangle with fixed sides has a fixed shape.', 'hand: SSS')
W(r'Two metal triangles have sides 40 cm, 55 cm, 70 cm and 70 cm, 40 cm, 55 cm. Will one fit exactly on the other? Why?', r'Yes, by SSS.', sorted([40,55,70])==sorted([70,40,55]))
X(r'Two triangles share a side. Which property says it is congruent to itself?', r'Reflexive Property', 'hand: a definition')
X(r'Sides 6, 7, 9 and sides 9, 6, 7. Are the two triangles congruent?', r'yes, by SSS', sorted([6,7,9])==sorted([9,6,7]))
X(r'Find the distance from $(1,2)$ to $(6,14)$.', r'13', D((1,2),(6,14))==13)

T('11-067',split=3)
R(r'\textbf{SAS:} two sides and the angle \textbf{between} them. \textbf{HL:} right triangles only, with the hypotenuse and one leg. Two sides and an angle that is not between them (SSA) prove nothing.')
q=(-1.5+0j,1.5+0j); a,b,c,d=-1.45+.75j,1.45-.75j,-1.1-.8j,1.1+.8j
F(side(r'Given: $\seg{AE}≅\seg{BE}$, $\seg{CE}≅\seg{DE}$. \; Prove: $\triangle AEC≅\triangle BED$.',fig(ln(a,b),ln(c,d),ln(a,c),ln(b,d),lb(a,'$A$',120,2),lb(b,'$B$',300,2),lb(c,'$C$',230,2),lb(d,'$D$',50,2),lb(0j,'$E$',90,4),tk(a,0j),tk(0j,b),tk(c,0j,2),tk(0j,d,2))),[
 (r'1.\;\seg{AE}≅\seg{BE},\;\seg{CE}≅\seg{DE}', r'Given'),
 (r'2.\;∠AEC≅∠\blkl', r'\blkl\ angles'),
 (r'3.\;\triangle AEC≅\triangle BED', r'The angle is between the sides: \blkl')], ['BED','Vertical','SAS'])
Z=sss(2.2,1.8,1.5)
P(r'Congruent? Write SAS, HL, or “not enough.”'+pic(two(Z,('','',''),('','',''),by=2.8,flip=True,t=((0,1,1),(0,2,2)),a=((0,1),))), r'SAS', 'hand: marks')
P(r'Congruent? Write SAS, HL, or “not enough.”'+pic(two(Z,('','',''),('','',''),by=2.8,t=((0,2,1),(1,2,2)),a=((0,1),))), r'not enough (SSA)', 'hand: marks')
Rt=(0j,1.9+0j,1.25j)
P(r'Congruent? Write SAS, HL, or “not enough.”'+pic(two(Rt,('','',''),('','',''),by=2.8,flip=True,t=((1,2,1),(0,2,2)),r=(0,))), r'HL', near(an(*Rt),90))
P(r'Congruent? Write SAS, HL, or “not enough.”'+pic(two(Rt,('','',''),('','',''),by=2.8,t=((0,1,1),(0,2,2)),r=(0,))), r'SAS (the right angle is between the legs)', near(an(*Rt),90))
P(r'$\seg{AB}≅\seg{DE}$ and $∠B≅∠E$. Which pair of sides do you need to prove $\triangle ABC≅\triangle DEF$ by SAS?', r'$\seg{BC}≅\seg{EF}$', 'hand: SAS')
P(r'$∠C$ and $∠F$ are right angles. $\seg{AC}≅\seg{DF}$. Which pair of sides do you need to prove $\triangle ABC≅\triangle DEF$ by HL?', r'$\seg{AB}≅\seg{DE}$', 'hand: HL')
v=s1(6*x-9-(4*x+7))
P(r'$∠A≅∠D$, $AB=DE=10$, $AC=6x-9$, $DF=4x+7$. For what $x$ are the triangles congruent by SAS?', r'$x=8$', v==8)
q=(0j,1.5+1.35j,3+0j,1.5+0j)
P(r'Given: $\seg{BD}⊥\seg{AC}$, $\seg{AB}≅\seg{CB}$. Prove: $\triangle ABD≅\triangle CBD$. Write the missing parts.'+pic(tri((q[0],q[2],q[1]),'ACB'),ln(q[1],q[3]),dot(q[3],'D',270),ra(q[3],q[1],q[2]),tk(q[0],q[1]),tk(q[1],q[2]),u=.8)+proof([(r'$∠ADB$, $∠CDB$ are $90°$.','_'),(r'$\seg{AB}≅\seg{CB}$','_'),(r'$\seg{BD}≅\seg{BD}$','_'),(r'$\triangle ABD≅\triangle CBD$','_')]), r'1.~Definition of perpendicular \; 2.~Given \; 3.~Reflexive \; 4.~HL', near(abs(q[0]-q[1]),abs(q[2]-q[1])))
q=(0j,2.3+0j,2.3+1.4j,1.4j)
P(r'Given: $\ray{KM}$ bisects $∠JKL$, $\seg{KJ}≅\seg{KL}$. Prove: $\triangle JKM≅\triangle LKM$.'+pic(*(lambda k,m,j,l:(poly(k,j,m,l),ln(k,m),lb(k,'$K$',180),lb(m,'$M$',0),lb(j,'$J$',90),lb(l,'$L$',270),tk(k,j),tk(k,l),ang(k,j,m,r=.4),ang(k,m,l,r=.46)))(0j,2.9+0j,1.7*cis(32),1.7*cis(-32)),u=.85)+LINES%4, r'(1)~$\seg{KJ}≅\seg{KL}$, $\ray{KM}$ bisects $∠JKL$ (Given). (2)~$∠JKM≅∠LKM$ (Definition of angle bisector). (3)~$\seg{KM}≅\seg{KM}$ (Reflexive). (4)~$\triangle JKM≅\triangle LKM$ (SAS).', 'hand: proof')
P(r'Two right triangles have hypotenuse 13. One has a leg of 5. The other has a leg of 12. Are they congruent? Why?', r'Yes. The other legs are $\sqrt{169-25}=12$ and $\sqrt{169-144}=5$.', 13**2-5**2==12**2)
M(r'$\seg{AB}≅\seg{DE}$, $\seg{BC}≅\seg{EF}$, $∠A≅∠D$. A student writes $\triangle ABC≅\triangle DEF$ by SAS. What went wrong?', r'$∠A$ is not between $\seg{AB}$ and $\seg{BC}$. This is SSA. For SAS we need $∠B≅∠E$.', 'hand: SAS')
W(r'Two ramps are each 15 ft long. A 2 ft post holds up the high end of each. The posts make right angles with the ground. Are the ramp triangles congruent? Why?', r'Yes, by HL.', 'hand: HL')
W(r'A tent has two sloped poles of 6 ft at each end. At both ends the poles meet at $70°$. Why are the two end triangles congruent?', r'SAS: two 6 ft sides and the $70°$ angle between them.', 'hand: SAS')
X(r'Which angle is between $\seg{PQ}$ and $\seg{QR}$?', r'$∠Q$', set('PQ')&set('QR')=={'Q'})
X(r'HL works only for which kind of triangle?', r'right triangles', 'hand: HL')
X(r'Sides $\seg{AB}$ and $\seg{AC}$ are known. Which angle do you need for SAS?', r'$∠A$', set('AB')&set('AC')=={'A'})

T('11-068',split=3)
R(r'\textbf{ASA:} two angles and the side \textbf{between} them. \textbf{AAS:} two angles and a side that is \textbf{not between} them. AAA proves nothing: the size can change.')
Z=asa(2.6,42,63)
q=(0j,2.4+0j,3.1+1.4j,.7+1.4j)
F(side(r'Given: $\seg{PQ}∥\seg{SR}$, $∠PSQ≅∠RQS$. \; Prove: $\triangle PQS≅\triangle RSQ$.',fig(poly(*q),ln(q[1],q[3]),names(q,'PQRS'),pm(q[0],q[1]),pm(q[3],q[2]))),[
 (r'1.\;∠PSQ≅∠RQS', r'Given'),
 (r'2.\;∠PQS≅∠RSQ', r'Alternate \blkl\ angles'),
 (r'3.\;\seg{QS}≅\blkl', r'Reflexive Property'),
 (r'4.\;\triangle PQS≅\triangle RSQ', r'The side is between the angles: \blkl')], ['interior',r'$\seg{SQ}$','ASA'])
Z=asa(2.2,48,62)
P(r'Congruent? Write ASA, AAS, or “not enough.”'+pic(two(Z,('','',''),('','',''),by=2.8,flip=True,t=((0,1,1),),a=((0,1),(1,2)))), r'ASA', 'hand: marks')
P(r'Congruent? Write ASA, AAS, or “not enough.”'+pic(two(Z,('','',''),('','',''),by=2.8,t=((1,2,1),),a=((0,1),(1,2)))), r'AAS', 'hand: marks')
P(r'Congruent? Write ASA, AAS, or “not enough.”'+pic(two(Z,('','',''),('','',''),by=2.8,flip=True,a=((0,1),(1,2),(2,3)))), r'not enough (AAA)', 'hand: marks')
P(r'$∠A≅∠D$ and $∠C≅∠F$. Which pair of sides do you need to prove $\triangle ABC≅\triangle DEF$ by ASA?', r'$\seg{AC}≅\seg{DF}$', 'hand: ASA')
P(r'$∠A≅∠D$ and $∠C≅∠F$. Name one pair of sides that proves $\triangle ABC≅\triangle DEF$ by AAS.', r'$\seg{AB}≅\seg{DE}$ (or $\seg{BC}≅\seg{EF}$)', 'hand: AAS')
P(r'One triangle has angles $40°$ and $75°$ with a 6 cm side between them. Another has angles $75°$ and $65°$ with a 6 cm side opposite the $65°$ angle. Are they congruent? Why?', r'Yes. In both, the third angle is known, and the 6 cm side is opposite $65°$: AAS.', 180-40-75==65 and 180-75-65==40)
q1=(-1.4+.8j,-1.4+0j,0j,1.4+0j,1.4-.8j)
P(r'Given: $∠B$ and $∠D$ are right angles, and $C$ is the midpoint of $\seg{BD}$. Prove: $\triangle ABC≅\triangle EDC$. Write the missing reasons.'+pic(ln(*q1[:2]),ln(q1[1],q1[3]),ln(q1[3],q1[4]),ln(q1[0],q1[4]),lb(q1[0],'$A$',90)+lb(q1[1],'$B$',230)+lb(0j,'$C$',90)+lb(q1[3],'$D$',50)+lb(q1[4],'$E$',270),ra(q1[1],q1[0],0j),ra(q1[3],q1[4],0j),tk(q1[1],0j),tk(0j,q1[3]))+proof([(r'$∠B≅∠D$','_'),(r'$\seg{BC}≅\seg{DC}$','_'),(r'$∠ACB≅∠ECD$','_'),(r'$\triangle ABC≅\triangle EDC$','_')]), r'1.~Right angles are congruent. \; 2.~Definition of midpoint \; 3.~Vertical angles \; 4.~ASA', near(abs(q1[1]),abs(q1[3])))
k,m,j,l=0j,2.9+0j,1.7*cis(32),1.7*cis(-32)
P(r'Given: $∠J≅∠L$, $\ray{MK}$ bisects $∠JML$. Prove: $\triangle JMK≅\triangle LMK$.'+pic(poly(k,j,m,l),ln(k,m),lb(k,'$K$',180),lb(m,'$M$',0),lb(j,'$J$',90),lb(l,'$L$',270),ang(m,j,k,n=1,r=.5),ang(m,k,l,n=1,r=.56),ang(j,k,m,n=2,r=.2),ang(l,k,m,n=2,r=.2),u=.85)+LINES%4, r'(1)~$∠J≅∠L$, $\ray{MK}$ bisects $∠JML$ (Given). (2)~$∠JMK≅∠LMK$ (Definition of angle bisector). (3)~$\seg{MK}≅\seg{MK}$ (Reflexive). (4)~$\triangle JMK≅\triangle LMK$ (AAS).', near(an(j,k,m),an(l,k,m)))
v=s1(5*x+1-(3*x+15))
P(r'$\triangle ABC≅\triangle DEF$ by ASA. $∠A≅∠D$, $∠B≅∠E$, $AB=5x+1$, $DE=3x+15$. Find $x$ and $AB$.', r'$x=7$; $AB=36$', v==7 and 5*v+1==36==3*v+15)
P(r'Name the theorem: SSS, SAS, ASA, AAS, or HL. In $\triangle ABC$ and $\triangle DEF$: \; $∠B≅∠E$, \; $\seg{AB}≅\seg{DE}$, \; $\seg{BC}≅\seg{EF}$.', r'SAS', 'hand: SAS')
M(r'$∠A≅∠D$, $∠B≅∠E$, $\seg{BC}≅\seg{EF}$. A student writes “ASA.” What went wrong? Name the correct theorem.', r'$\seg{BC}$ is not between $∠A$ and $∠B$. It is AAS.', 'hand: AAS')
W(r'Two surveyors stand 500 m apart. Each measures the angle to a tower. They write down two angles and one distance. Why can only one triangle be drawn?', r'ASA: two angles and the side between them fix the triangle.', 'hand: ASA')
W(r'A tailor cuts triangular flags. Each has a $90°$ angle, a $30°$ angle, and a 25 cm side between them. Are all the flags congruent? Why?', r'Yes, by ASA.', 'hand: ASA')
X(r'Which side is between $∠P$ and $∠R$ in $\triangle PQR$?', r'$\seg{PR}$', set('PQR')-{'Q'}=={'P','R'})
X(r'Which one does not prove triangles congruent: AAS, AAA, or ASA?', r'AAA', 'hand: a theorem')
X(r'Two angles are $35°$ and $80°$ in both triangles. Is the third angle equal?', r'yes, both $65°$', 180-35-80==65)

T('11-069',split=3)
R(r'\textbf{CPCTC:} Corresponding parts of congruent triangles are congruent. First prove that the triangles are congruent (SSS, SAS, ASA, AAS, HL). Then use CPCTC for one more pair of parts.')
a,b,c,d=-1.45+.7j,1.45-.7j,-1.1-.8j,1.1+.8j
F(side(r'$\seg{AB}$ and $\seg{CD}$ bisect each other at $E$. $AC=17$. Find $BD$.',fig(ln(a,b),ln(c,d),ln(a,c),ln(b,d),lb(a,'$A$',120,2),lb(b,'$B$',300,2),lb(c,'$C$',230,2),lb(d,'$D$',50,2),lb(0j,'$E$',90,4),tk(a,0j),tk(0j,b),tk(c,0j,2),tk(0j,d,2),sl(a,c,'17',0j))),[
 (r'\seg{AE}≅\seg{BE},\;\seg{CE}≅\seg{DE}', r'“Bisect” means cut in half.'),
 (r'∠AEC≅∠BED', r'\blkl\ angles'),
 (r'\triangle AEC≅\triangle\blkl', r'\blkl'),
 (r'BD=AC=\blk', r'CPCTC')], ['Vertical','BED','SAS','17'])
P(r'$\triangle MNP≅\triangle RST$. $MN=14$ and $m∠P=52°$. Find $RS$ and $m∠T$.', r'$RS=14$, $m∠T=52°$', dict(zip('MNP','RST'))['P']=='T')
v=s1(4*x-3-(2*x+11))
P(r'$\triangle ABC≅\triangle DEF$. $BC=4x-3$ and $EF=2x+11$. Find $x$ and $BC$.', r'$x=7$; $BC=25$', v==7 and 4*v-3==25)
P(r'$\triangle ABC≅\triangle EDC$. $m∠A=(7x+5)°$ and $m∠E=(9x-9)°$. Find $m∠A$.', r'$54°$', s1(7*x+5-(9*x-9))==7 and 7*7+5==54)
P(r'$\triangle GHJ≅\triangle KLM$ by AAS. Which side of $\triangle KLM$ is congruent to $\seg{GJ}$? Why?', r'$\seg{KM}$, by CPCTC', dict(zip('GHJ','KLM'))['J']=='M')
K=(0j,1.9+1j,3.2+0j,1.9-1j)
P(r'Which theorem proves $\triangle ABC≅\triangle ADC$? Then find $m∠D$.'+pic(poly(*K),ln(K[0],K[2]),names(K,'ABCD'),tk(K[0],K[1]),tk(K[0],K[3]),tk(K[1],K[2],2),tk(K[3],K[2],2),ang(K[1],K[0],K[2],r'\footnotesize$%d°$'%round(an(K[1],K[0],K[2])),r=.18,R=.45)), r'SSS; $m∠D=%d°$'%round(an(K[1],K[0],K[2])), near(an(K[1],K[0],K[2]),an(K[3],K[0],K[2])))
k,m,j,l=0j,2.9+0j,1.7*cis(32),1.7*cis(-32)
P(r'$\seg{KJ}≅\seg{KL}$. $JM=2x+9$ and $LM=27$. Find $x$. Name the theorem.'+pic(poly(k,j,m,l),ln(k,m),lb(k,'$K$',180),lb(m,'$M$',0),lb(j,'$J$',90),lb(l,'$L$',270),tk(k,j),tk(k,l),ang(k,m,j,r=.4),ang(k,m,l,r=.46)), r'$x=9$; SAS, then CPCTC', s1(2*x+9-27)==9 and near(abs(j-m),abs(l-m)))
P(r'To prove $∠A≅∠D$ by CPCTC, which two triangles do you prove congruent first? $\seg{AB}≅\seg{DE}$, $\seg{BC}≅\seg{EF}$, $\seg{AC}≅\seg{DF}$. Name the theorem.', r'$\triangle ABC≅\triangle DEF$; SSS', 'hand: SSS')
q=(0j,2.4+0j,3.1+1.3j,.7+1.3j)
P(r'Given: $\seg{PQ}∥\seg{SR}$, $\seg{PQ}≅\seg{SR}$. Prove: $\seg{PS}≅\seg{RQ}$. Write the missing reasons.'+pic(poly(*q),ln(q[1],q[3]),names(q,'PQRS'),pm(q[0],q[1]),pm(q[3],q[2]),u=.85)+proof([(r'$\seg{PQ}≅\seg{RS}$','_'),(r'$∠PQS≅∠RSQ$','_'),(r'$\seg{QS}≅\seg{SQ}$','_'),(r'$\triangle PQS≅\triangle RSQ$','_'),(r'$\seg{PS}≅\seg{RQ}$','_')]), r'1.~Given \; 2.~Alternate interior angles \; 3.~Reflexive \; 4.~SAS \; 5.~CPCTC', near(abs(q[0]-q[3]),abs(q[1]-q[2])))
q=sss(2.8,1.75,1.75); h=mid(q[0],q[1])
P(r'Given: $\seg{PQ}≅\seg{PR}$, $M$ is the midpoint of $\seg{QR}$. Prove: $∠Q≅∠R$. Put the steps in order. Write 1 to 5.\par\smallskip'+r'\newline '.join(r'\rule{.28in}{.4pt}~~'+t for t in (r'$\triangle PQM≅\triangle PRM$ (SSS)',r'$\seg{QM}≅\seg{RM}$ (Definition of midpoint)',r'$∠Q≅∠R$ (CPCTC)',r'$\seg{PQ}≅\seg{PR}$; $M$ is the midpoint (Given)',r'$\seg{PM}≅\seg{PM}$ (Reflexive)')), r'4, 2, 5, 1, 3 (or 4, 3, 5, 1, 2)', 'hand: proof')
q=(0j,2.4+0j,2.4+1.4j,1.4j)
P(r'Given: $∠A$ and $∠C$ are right angles, $\seg{AB}≅\seg{CD}$. Prove: $\seg{AD}≅\seg{CB}$.'+pic(poly(*q),ln(q[1],q[3]),names(q,'ABCD'),ra(q[0],q[1],q[3]),ra(q[2],q[1],q[3]),tk(q[0],q[1]),tk(q[2],q[3]),u=.85)+LINES%4, r'(1)~$∠A$, $∠C$ are right angles, $\seg{AB}≅\seg{CD}$ (Given). (2)~$\seg{BD}≅\seg{DB}$ (Reflexive). (3)~$\triangle ABD≅\triangle CDB$ (HL). (4)~$\seg{AD}≅\seg{CB}$ (CPCTC).', near(abs(q[0]-q[3]),abs(q[1]-q[2])))
M(r'A student starts a proof with “$∠B≅∠E$, CPCTC.” What went wrong?', r'CPCTC comes after the triangles are proved congruent. It cannot be the first step.', 'hand: words')
W(r'Ana wants the distance across a lake, $AB$. Ana walks from $A$ through a post $P$ to $C$ with $PC=PA$, and from $B$ through $P$ to $D$ with $PD=PB$. $CD=85$ m. Find $AB$. Why?', r'85 m. $\triangle APB≅\triangle CPD$ by SAS, then CPCTC.', 'hand: SAS')
W(r'The legs of a folding table cross at the middle of each leg. The feet are 62 cm apart. How far apart are the tops of the legs?', r'62 cm (SAS, then CPCTC)', 'hand: SAS')
X(r'What do the letters CPCTC say about parts of congruent triangles?', r'Corresponding parts are congruent.', 'hand: a definition')
X(r'$\triangle ABC≅\triangle DEF$, $m∠C=4x°$, $m∠F=64°$. Find $x$.', r'$x=16$', 64/4==16)
X(r'$\triangle PQR≅\triangle XYZ$. $PR=21$. Which side of $\triangle XYZ$ is 21?', r'$\seg{XZ}$', dict(zip('PQR','XYZ'))['R']=='Z')

T('11-070',split=3)
R(r'\textbf{Base Angles Theorem:} equal sides have equal angles opposite them. Converse: equal angles have equal sides opposite them. In an equilateral triangle every angle is $60°$.')
def iso(base,top,nm=('','',''),t=True,la='',lb_='',lc='',u=1):          # isosceles triangle: base length, base angle in degrees
    A,B,C=asa(base,top,top)
    return fig(tri((A,B,C),nm),(tk(A,C)+tk(B,C)) if t else '',(ang(A,B,C,la) if la else ''),(ang(B,A,C,lb_) if lb_ else ''),(ang(C,A,B,lc) if lc else ''),u=u)
F(side(r'$\seg{CA}≅\seg{CB}$, \; $m∠A=(3x+4)°$, \; $m∠B=52°$. Find $x$ and $m∠C$.',iso(2.4,52,'ABC',lb_=r'\footnotesize$52°$')),[
 (r'm∠A=m∠\blkl', r'Base Angles Theorem'),
 (r'3x+4=\blk', r'Set them equal.'),
 (r'x=\blk', r'Subtract 4. Divide by 3.'),
 (r'm∠C=180°-2(52°)=\blk°', r'Triangle sum')], ['B','52','16','76'])
P(r'Find $m∠B$ and $m∠C$.'+pic(iso(2.2,66,'ABC',la='$66°$')), r'$66°$, $48°$', 180-132==48)
P(r'Find $m∠A$ and $m∠B$.'+pic(iso(2.8,41,'ABC',lc=r'\footnotesize$98°$')), r'$41°$ each', Q(180-98,2)==41)
P(r'$∠A≅∠B$. $AC=3x+5$ and $BC=5x-9$. Find $x$ and $AC$.', r'$x=7$; $AC=26$', s1(3*x+5-5*x+9)==7 and 3*7+5==26)
P(r'An equilateral triangle has one side $4x-6$ and another side $x+15$. Find $x$ and the perimeter.', r'$x=7$; $66$', s1(4*x-6-x-15)==7 and 3*(7+15)==66)
P(r'$\triangle DEF$ is equilateral. $m∠D=(5y-15)°$. Find $y$.', r'$y=15$', s1(5*x-15-60)==15)
Z=asa(2.8,53,53); H=mid(Z[0],Z[1])
Zt=(0j,12+0j,6+8j)
P(r'$AC=BC=10$ and $AB=12$. Find the height $CD$ and the area.'+pic(tri(tuple(z*.18 for z in Zt)),ln(Zt[2]*.18,1.08+0j,st='densely dashed'),dot(1.08+0j,'D',270),ra(1.08+0j,Zt[1]*.18,Zt[2]*.18),sl(0j,Zt[2]*.18,'10',Zt[1]*.18),sl(Zt[1]*.18,Zt[2]*.18,'10',0j)), r'$CD=8$; area 48 square units', 6*6+8*8==100 and Q(12*8,2)==48)
P(r'An equilateral triangle has sides of 14. Find the height. Give an exact answer.', r'$7\sqrt3$', sp.sqrt(14**2-7**2)==7*sp.sqrt(3))
P(r'One angle of an isosceles triangle is $40°$. Find the other two angles. There are two answers.', r'$40°$ and $100°$, or $70°$ and $70°$', 180-80==100 and Q(140,2)==70)
A,B,C_=asa(1.7,60,60); E_=B+abs(B-A)
P(r'$\triangle ABC$ is equilateral and $\seg{BC}≅\seg{BD}$. Find $m∠CBD$ and $m∠D$.'+pic(tri((A,B,C_)),ln(B,E_),ln(E_,C_),lb(E_,'$D$',315,2),tk(B,E_),tk(B,C_)), r'$120°$, $30°$', 180-60==120 and Q(180-120,2)==30 and near(an(E_,B,C_),30))
P(r'Given: $\seg{CA}≅\seg{CB}$, and $\ray{CD}$ bisects $∠ACB$. Prove: $∠A≅∠B$. Write the missing reasons.'+proof([(r'$\seg{CA}≅\seg{CB}$','_'),(r'$∠ACD≅∠BCD$','_'),(r'$\seg{CD}≅\seg{CD}$','_'),(r'$\triangle ACD≅\triangle BCD$','_'),(r'$∠A≅∠B$','_')]), r'1.~Given \; 2.~Definition of angle bisector \; 3.~Reflexive \; 4.~SAS \; 5.~CPCTC', 'hand: proof')
M(r'In $\triangle ABC$, $AB=AC$ and $m∠A=50°$. A student writes $m∠B=50°$. What went wrong? Find $m∠B$.', r'The equal angles are opposite the equal sides: $∠B$ and $∠C$. $m∠B=\frac{180°-50°}{2}=65°$', Q(180-50,2)==65)
W(r'The two sloped sides of a roof are each 13 ft. The roof is 24 ft wide. How high is the top above the base?', r'5 ft', 13**2-12**2==5**2)
W(r'A road sign is an equilateral triangle with a perimeter of 108 in. Find each side and each angle.', r'36 in., $60°$', 108/3==36)
X(r'An isosceles triangle has a top angle of $72°$. Find each base angle.', r'$54°$', Q(180-72,2)==54)
X(r'The base angles of a triangle are $(2x)°$ and $58°$. Two sides are equal. Find $x$.', r'$x=29$', 58/2==29)
X(r'An equilateral triangle has a perimeter of 51. Find one side.', r'17', 51/3==17)

T('11-071',split=3)
R(r'Slide: $(x,y)\rightarrow(x+a,y+b)$. \, Reflect in $x$-axis: $(x,-y)$; $y$-axis: $(-x,y)$; $y=x$: $(y,x)$. \, Turn about the origin, counterclockwise: $90°$: $(-y,x)$; \, $180°$: $(-x,-y)$; \, $270°$: $(y,-x)$.')
F(r'Triangle $A(1,2)$, $B(4,1)$, $C(3,5)$. Rotate $90°$ counterclockwise about the origin.',[
 (r'(x,y)\rightarrow(-y,x)', r'The rule for $90°$'),
 (r"A(1,2)\rightarrow A'(-2,\blk)", r'Switch. Change the sign of the first number.'),
 (r"B(4,1)\rightarrow B'(\blk,4)", r'Same rule'),
 (r"C(3,5)\rightarrow C'(\blk,\blk)", r'Same rule')], ['1','$-1$','$-5$','3'])
rot90=lambda p:(-p[1],p[0])
P(r'Slide $P(-3,5)$ by $(x,y)\rightarrow(x+7,y-2)$.', r"$P'(4,3)$", (-3+7,5-2)==(4,3))
P(r'Reflect $K(6,-2)$ in the $y$-axis. Then reflect $K(6,-2)$ in the $x$-axis.', r'$(-6,-2)$; $(6,2)$', (-6,-2)==(-1*6,-2) and -(-2)==2)
P(r'Reflect $M(-1,8)$ in the line $y=x$.', r"$M'(8,-1)$", (-1,8)[::-1]==(8,-1))
P(r'Rotate $T(5,-3)$ about the origin, counterclockwise: (a)~$90°$ \; (b)~$180°$ \; (c)~$270°$', r'(a) $(3,5)$ \; (b) $(-5,3)$ \; (c) $(-3,-5)$', rot90((5,-3))==(3,5) and rot90((3,5))==(-5,3) and rot90((-5,3))==(-3,-5))
g1=(1+1j,4+1j,1+3j); g2=tuple(complex(-z.real,z.imag) for z in g1); g3=tuple(z-5-4j for z in g1)
P(r'Name the move from $\triangle 1$ to $\triangle 2$.'+pic(gr(-5,5,-1,4,poly(*g1,st='thick'),poly(*g2,st='thick'),at(2+1.6j,'$1$'),at(-2+1.6j,'$2$'),u=.36)), r'reflection in the $y$-axis', [(-z.real,z.imag) for z in g1]==[(z.real,z.imag) for z in g2])
P(r'Name the move from $\triangle 1$ to $\triangle 2$. Write the rule.'+pic(gr(-5,5,-4,4,poly(*g1,st='thick'),poly(*g3,st='thick'),at(2+1.6j,'$1$'),at(-3-2.4j,'$2$'),u=.32)), r'translation, $(x,y)\rightarrow(x-5,y-4)$', all(near(abs(a-5-4j-b),0) for a,b in zip(g1,g3)))
P(r"Triangle $A(-4,1)$, $B(-1,1)$, $C(-2,4)$. Reflect it in the $x$-axis. Draw both triangles. Write $A'$, $B'$, $C'$."+blank(5,.3), r"$A'(-4,-1)$, $B'(-1,-1)$, $C'(-2,-4)$", [(p[0],-p[1]) for p in ((-4,1),(-1,1),(-2,4))]==[(-4,-1),(-1,-1),(-2,-4)])
P(r"Triangle $D(1,0)$, $E(5,1)$, $F(2,3)$. Rotate it $180°$ about the origin. Draw both triangles. Write $D'$, $E'$, $F'$."+blank(5,.3), r"$D'(-1,0)$, $E'(-5,-1)$, $F'(-2,-3)$", [rot90(rot90(p)) for p in ((1,0),(5,1),(2,3))]==[(-1,0),(-5,-1),(-2,-3)])
P(r'Move $Q(2,7)$ twice: first reflect in the $x$-axis, then slide 4 left and 3 up. Find the last point.', r'$(-2,-4)$', (2-4,-7+3)==(-2,-4))
P(r"$\triangle ABC$ has $AB=6$ and $m∠C=71°$. It is slid and then reflected. Find $A'B'$ and $m∠C'$. Why?", r"$A'B'=6$, $m∠C'=71°$. These moves keep lengths and angles.", 'hand: congruence transformations')
M(r'A student rotates $(3,4)$ by $90°$ counterclockwise and writes $(4,-3)$. What went wrong? Write the correct point.', r'The student turned clockwise ($270°$). The rule is $(-y,x)$: $(-4,3)$.', rot90((3,4))==(-4,3) and rot90(rot90(rot90((3,4))))==(4,-3))
W(r'On a video game screen, a ship at $(12,5)$ moves by $(x,y)\rightarrow(x-8,y+6)$. It does this move two times. Where is the ship?', r'$(-4,17)$', (12-16,5+12)==(-4,17))
W(r'A wall tile pattern slides 15 cm right each time. The first tile starts at 0 cm. Where does the 9th tile start?', r'120 cm', 15*8==120)
X(r'Reflect $(-7,2)$ in the $x$-axis.', r'$(-7,-2)$', -(2)==-2)
X(r'Rotate $(6,1)$ by $90°$ counterclockwise about the origin.', r'$(-1,6)$', rot90((6,1))==(-1,6))
X(r'Slide $(4,-9)$ by $(x,y)\rightarrow(x-5,y+3)$.', r'$(-1,-6)$', (4-5,-9+3)==(-1,-6))
