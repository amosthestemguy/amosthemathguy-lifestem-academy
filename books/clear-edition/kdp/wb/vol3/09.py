from api import *
exec(open('kdp/wb/vol3/08.py').read().split('#--END TOOLS--')[0].split('\n',1)[1])   # figure tools

def rec(f,a,n):
    L=list(a)
    while len(L)<n: L.append(f(L))
    return L
T('09-051',split=3)
R(r'Compare each term with the next one. What do you add? What do you multiply by? Then do it again. A conjecture is a prediction, not a proof. One counterexample proves a statement false.')
F(r'Find the next two numbers: \; $2,\;7,\;14,\;23,\;34,\;\ldots$',[
 (r'\text{Add }5,\ 7,\ \blk,\ 11', r'What do you add each time?'),
 (r'34+\blk=\blk', r'Add the next odd number.'),
 (r'47+\blk=\blk', r'And the next one.')], ['9','13','47','15','62'])
P(r'Find the next two numbers: \; $7,\;14,\;28,\;56,\;\ldots$', r'112, 224', rec(lambda L:2*L[-1],[7],6)==[7,14,28,56,112,224])
P(r'Find the next two numbers: \; $61,\;53,\;45,\;37,\;\ldots$', r'29, 21', rec(lambda L:L[-1]-8,[61],6)==[61,53,45,37,29,21])
P(r'Find the next two numbers: \; $4,\;5,\;7,\;10,\;14,\;\ldots$', r'19, 25', rec(lambda L:L[-1]+len(L),[4],7)==[4,5,7,10,14,19,25])
P(r'Find the next two numbers: \; $2,\;5,\;7,\;12,\;19,\;\ldots$', r'31, 50', rec(lambda L:L[-1]+L[-2],[2,5],7)==[2,5,7,12,19,31,50])
P(r'Find the next two numbers: \; $2,\;7,\;22,\;67,\;\ldots$', r'202, 607 (multiply by 3, then add 1)', rec(lambda L:3*L[-1]+1,[2],6)==[2,7,22,67,202,607])
sq=''.join(''.join(r'\fill (%.2f,%.2f) circle(2pt);'%(o+.32*i,.32*j) for i in range(n+2) for j in range(n)) for n,o in ((1,0),(2,1.6),(3,3.5)))
P(r'Here are figures 1, 2, and 3. How many dots are in figure 5?'+pic(sq), r'35 \; ($1\cdot3,\ 2\cdot4,\ 3\cdot5,\ 4\cdot6,\ 5\cdot7$)', [n*(n+2) for n in range(1,6)]==[3,8,15,24,35])
P(r'Try three examples. Make a conjecture: the sum of an odd number and an even number is \blkl.', r'odd', all((a+b)%2 for a in range(1,20,2) for b in range(0,20,2)))
P(r'Try $2+3+4$, \; $5+6+7$, \; $10+11+12$. Make a conjecture about the sum of three consecutive whole numbers.', r'The sum is 3 times the middle number.', all(n-1+n+n+1==3*n for n in range(1,50)))
P(r'Find a counterexample: “Every multiple of 5 ends in 5.”', r'10 (or 20, 30, \ldots)', 10%5==0 and 10%10!=5)
P(r'Find a counterexample: “The square of a number is always greater than the number.”', r'$\frac12$, because $\left(\frac12\right)^2=\frac14$ (or 0, or 1)', Q(1,2)**2<Q(1,2))
M(r'A student sees $1,\,2,\,4,\,\ldots$ and says, “The next number must be 8.” What went wrong? Write another number that can come next, with its pattern.', r'Three terms are not a proof. Another pattern adds 1, then 2, then 3: $1,2,4,7$.', rec(lambda L:L[-1]+len(L),[1],4)==[1,2,4,7])
W(r'A nurse counts bacteria in a dish each hour: 150, 300, 600, 1,200. The pattern continues. How many are there 2 hours after the last count?', r'4,800', rec(lambda L:2*L[-1],[150],6)[:4]==[150,300,600,1200] and rec(lambda L:2*L[-1],[150],6)[5]==4800)
W(r'A ball drops from 80 cm. Each bounce reaches half the height before it. How high is the 4th bounce?', r'5 cm \; ($40, 20, 10, 5$)', Q(80,2**4)==5)
X(r'Find the next two numbers: $3,\;10,\;17,\;24,\;\ldots$', r'31, 38', [3+7*i for i in range(6)]==[3,10,17,24,31,38])
X(r'Find a counterexample: “Every even number is a multiple of 4.”', r'6 (or 2, 10, \ldots)', 6%2==0 and 6%4!=0)
X(r'Find the next number: $1,\;5,\;25,\;125,\;\ldots$', r'625', 125*5==625)

T('09-052',split=3)
R(r'Conditional: If $p$, then $q$. \textbf{Converse:} switch. \textbf{Inverse:} put “not” in both parts. \textbf{Contrapositive:} switch and put “not” in both parts. A conditional and its contrapositive are both true or both false.')
F(r'“If a number is divisible by 4, then it is even.” Write the converse, inverse, and contrapositive. True or false?',[
 (r'\text{Converse: If it is \blkl,}', r'then it is divisible by 4. False: 6 is a counterexample.'),
 (r'\text{Inverse: If it is not \blkl,}', r'then it is not even. False: 6.'),
 (r'\text{Contrapositive: If it is \blkl,}', r'then it is not divisible by 4. \blkl')], ['even','divisible by 4','not even','True'])
P(r'Rewrite in if-then form: “All cubes have six faces.”', r'If a figure is a cube, then it has six faces.', 'hand: words')
P(r'Name the hypothesis and the conclusion: “If $x>10$, then $x>4$.”', r'Hypothesis: $x>10$. Conclusion: $x>4$.', all(n>4 for n in range(100) if n>10))
P(r'Rewrite in if-then form: “The alarm rings when the door opens.”', r'If the door opens, then the alarm rings.', 'hand: words')
P(r'Write the converse: “If a polygon has 3 sides, then it is a triangle.” True or false?', r'If a polygon is a triangle, then it has 3 sides. True.', 'hand: a definition')
P(r'Write the inverse: “If it is Saturday, then the bank is closed.”', r'If it is not Saturday, then the bank is not closed.', 'hand: words')
P(r'Write the contrapositive: “If an animal is a whale, then it is a mammal.” True or false?', r'If an animal is not a mammal, then it is not a whale. True.', 'hand: words')
P(r'“If $x=-5$, then $x^2=25$.” Write the converse. True or false? Give a counterexample if it is false.', r'If $x^2=25$, then $x=-5$. False: $x=5$.', 5**2==25)
P(r'“If a number is divisible by 9, then it is divisible by 3.” Write the converse. True or false?', r'If a number is divisible by 3, then it is divisible by 9. False: 6 (or 3, 12, \ldots).', 6%3==0 and 6%9!=0)
P(r'Write as a biconditional: “An angle is acute if its measure is between $0°$ and $90°$.”', r'An angle is acute if and only if its measure is between $0°$ and $90°$.', 'hand: words')
P(r'Is this true? “$x^2=16$ if and only if $x=4$.” Explain.', r'False. If $x^2=16$, $x$ could be $-4$.', (-4)**2==16)
M(r'“If a figure is a square, then it has 4 sides.” A student writes the converse: “If a figure does not have 4 sides, then it is not a square.” What went wrong? Write the converse.', r'The student wrote the contrapositive. Converse: If a figure has 4 sides, then it is a square.', 'hand: words')
W(r'A label says, “If the light is red, then the battery is low.” The battery is not low. What do you know about the light? Which statement tells you?', r'The light is not red. The contrapositive tells you.', 'hand: words')
W(r'A rule says, “You may ride if and only if you are at least 48 inches tall.” Mei is 48 inches tall. Omar is 47 inches tall. Who may ride?', r'Mei may ride. Omar may not.', 48>=48 and not 47>=48)
X(r'Write the converse: “If $x=2$, then $5x=10$.”', r'If $5x=10$, then $x=2$.', s1(5*x-10)==2)
X(r'Write the inverse: “If it is hot, then the fan is on.”', r'If it is not hot, then the fan is not on.', 'hand: words')
X(r'Write the contrapositive: “If it is ice, then it is cold.”', r'If it is not cold, then it is not ice.', 'hand: words')

T('09-053',split=3)
R(r'\textbf{Detachment:} the rule is $p\rightarrow q$. You know $p$. So $q$ is true. If you know only $q$, nothing follows. \textbf{Syllogism:} $p\rightarrow q$ and $q\rightarrow r$ make $p\rightarrow r$.')
F(r'If a number is divisible by 15, then it is divisible by 5. If a number is divisible by 5, then it ends in 0 or 5. What follows for 135?',[
 (r'\text{divisible by 15}\rightarrow\text{divisible by }\blk\rightarrow\text{ends in 0 or 5}', r'Make the chain. The middle part is the same.'),
 (r'\text{If a number is divisible by }\blk,', r'then it ends in 0 or 5. Law of Syllogism'),
 (r'135\div 15=\blk', r'The hypothesis is true.'),
 (r'\text{135 ends in 0 or 5.}', r'Law of \blkl')], ['5','15','9','Detachment'])
P(r'If a number is divisible by 8, then it is even. 56 is divisible by 8. What follows?', r'56 is even.', 56%8==0 and 56%2==0)
P(r'If two angles are vertical, then they are congruent. $∠5$ and $∠7$ are vertical. What follows?', r'$∠5≅∠7$', 'hand: Law of Detachment')
P(r'If a plant gets no water, then it dies. The plant in the window died. What follows? Why?', r'Nothing. We know $q$, not $p$. It could die for another reason.', 'hand: words')
P(r'If $x>6$, then $x>2$. We know $x=4$. What follows from the rule?', r'Nothing. 4 is not more than 6, so $p$ is not true.', not 4>6)
P(r'If the power goes out, then the freezer stops. If the freezer stops, then the food melts. Write the new rule.', r'If the power goes out, then the food melts.', 'hand: Law of Syllogism')
P(r'If $2x=14$, then $x=7$. If $x=7$, then $x-9=-2$. Write the new rule.', r'If $2x=14$, then $x-9=-2$.', s1(2*x-14)==7 and 7-9==-2)
P(r'If a figure is a rhombus, then it has four sides. If a figure is a trapezoid, then it has four sides. Is there a new rule? Why?', r'No. The end of the first rule is not the start of the second.', 'hand: words')
P(r'If a train is late, then Amir misses the bus. If Amir misses the bus, then Amir walks. The train is late today. What follows?', r'Amir misses the bus and walks.', 'hand: both laws')
P(r'Inductive or deductive? “A cook tasted 5 spoons of soup from a pot. Each was salty. So all the soup is salty.”', r'inductive', 'hand: a definition')
P(r'Inductive or deductive? “All prime numbers greater than 2 are odd. 97 is prime. So 97 is odd.”', r'deductive', sp.isprime(97) and 97%2==1)
M(r'All squares have four equal sides. Figure $PQRS$ has four equal sides. A student writes, “So $PQRS$ is a square.” What went wrong?', r'The student knows $q$, not $p$. $PQRS$ could be a rhombus with no right angle.', 'hand: words')
W(r'If a fever is $103°$F or more, then the clinic calls a doctor. If the clinic calls a doctor, then the patient stays. Lena has a fever of $103.4°$F. What follows? Name the laws.', r'Lena stays. Syllogism, then Detachment.', 103.4>=103)
W(r'A store rule: if an order is at least \$75, then delivery is free. Kofi’s order is \$48 plus \$29. What follows?', r'$48+29=77$, so delivery is free.', 48+29==77>=75)
X(r'Rule: if $n$ ends in 0, then $n$ is even. $n=70$. What follows?', r'70 is even.', 70%2==0)
X(r'$p\rightarrow q$ and $q\rightarrow r$ are true. Write the new rule.', r'$p\rightarrow r$', 'hand: Law of Syllogism')
X(r'Which law says: $p\rightarrow q$ is true, $p$ is true, so $q$ is true?', r'Law of Detachment', 'hand: a definition')

T('09-054',split=3)
R(r'Two points: one line. Three noncollinear points: one plane. Two lines that meet: one point. Two planes that meet: one line. In a picture, \textbf{trust the marks, not the look}.')
A,B,C,D=0j,2.4+0j,1.2+1.5j,1.2+0j
F(side(r'What may we say from this picture? Write \emph{yes} or \emph{no}.',fig(ln(-.6,3,st='<->'),ln(1.2-.9j,1.2+1.6j,st='<->'),dot(0j,'P',90),dot(2.4+0j,'Q',90),dot(1.2+0j,'M',50),dot(1.2+1.2j,'R',0),tk(0j,1.2+0j),tk(1.2+0j,2.4+0j))),[
 (r'M\text{ is between }P\text{ and }Q\text{: }\blk', r'The picture shows the order.'),
 (r'M\text{ is the midpoint of }\seg{PQ}\text{: }\blk', r'The tick marks match.'),
 (r'\lin{RM}⊥\lin{PQ}\text{: }\blk', r'Look for a square mark.')], ['yes','yes','no'])
P(r'Two different lines cross. How many points do they share?', r'exactly 1', 'hand: a postulate')
P(r'Points $G$, $H$, and $K$ are not on one line. How many planes contain all three?', r'exactly 1', 'hand: a postulate')
P(r'Which of Euclid’s postulates lets us draw the segment from $J$ to $K$?', r'Postulate 1', 'hand: Euclid')
P(r'Which of Euclid’s postulates says that two right angles are equal, even on different pages?', r'Postulate 4', 'hand: Euclid')
P(r'True or false: Two different planes can meet in exactly one point.', r'False. Planes that meet share a line.', 'hand: a postulate')
P(r'Points $C$ and $D$ of line $n$ are in plane $T$. Is all of line $n$ in plane $T$?', r'yes', 'hand: a postulate')
a1,b1=1.4j,0j; da,db=270+95,90-78                       # directions of a and b, so the inside angles on the right are 95 and 78
P(r'Line $t$ crosses lines $a$ and $b$. Do lines $a$ and $b$ meet? On which side of $t$?'+pic(ln(a1-1.4*cis(da),a1+2.6*cis(da)),lb(a1-1.4*cis(da),'$a$',180),ln(-1.4*cis(db),2.6*cis(db)),lb(-1.4*cis(db),'$b$',180),ln(-.6j,2j),lb(2j,'$t$',90),ang(a1,b1,a1+cis(da),r'\footnotesize$95°$',r=.2,R=.5),ang(b1,a1,b1+cis(db),r'\footnotesize$78°$',r=.25,R=.58)), r'$95+78=173<180$. They meet on the right side (Postulate 5).', near(an(a1,b1,a1+cis(da))+an(b1,a1,b1+cis(db)),173))
Z=(0j,2.6+0j,1.3+1.5j)
P(r'Which are true from the marks? (a)~$\seg{AC}≅\seg{BC}$ \; (b)~$\seg{AB}≅\seg{AC}$ \; (c)~$∠C$ is a right angle'+pic(tri(Z),tk(Z[0],Z[2]),tk(Z[1],Z[2])), r'Only (a).', near(abs(Z[2]-Z[0]),abs(Z[2]-Z[1])))
P(r'May we say that $∠1$ and $∠2$ are vertical angles? May we say that they are congruent?'+pic(cross(56,['$1$','','$2$',''])), r'Yes and yes. Vertical angles are always congruent.', 'hand: a theorem')
P(r'May we say that $\ray{BD}$ bisects $∠ABC$?'+pic(split(80,40)), r'No. There are no angle marks.', 'hand: reading marks')
M(r'A student looks at this picture and writes, “$∠1$ is a right angle.” What went wrong? What may the student say?'+pic(lp(90,'$1$','$2$')), r'There is no square mark. The student may say that $∠1$ and $∠2$ are a linear pair.', 'hand: reading marks')
W(r'A builder pulls a string tight between two nails to lay a straight row of bricks. Which postulate says that there is only one such row?', r'Through any two points there is exactly one line.', 'hand: a postulate')
W(r'A door has two hinges on one side. It can swing to many positions. A third point, the lock, holds it still. Use “plane” to explain.', r'Many planes contain the line through the hinges. The hinges and the lock are three noncollinear points, so they fix exactly one plane.', 'hand: a postulate')
X(r'Two different planes meet. What do they share?', r'a line', 'hand: a postulate')
X(r'How many lines go through two given points?', r'exactly 1', 'hand: a postulate')
X(r'No tick marks. May we say that two segments are congruent?', r'no', 'hand: reading marks')

T('09-055',split=3)
R(r'Do one step on each line. Write the property for each step. Reflexive: $a=a$. Symmetric: the sides switch. Transitive: $a=b$ and $b=c$ give $a=c$. Substitution: one takes the place of an equal one.')
F(r'Solve $4(x+2)=36$. Write the missing numbers and reasons.',[
 (r'4(x+2)=36', r'Given'),
 (r'4x+\blk=36', r'Distributive Property'),
 (r'4x=\blk', r'\blkl\ Property'),
 (r'x=\blk', r'\blkl\ Property')], ['8','28','Subtraction','7','Division'])
P(r'Name the property: If $12=y$, then $y=12$.', r'Symmetric', 'hand: a definition')
P(r'Name the property: If $m∠P=m∠Q$ and $m∠Q=m∠R$, then $m∠P=m∠R$.', r'Transitive', 'hand: a definition')
P(r'Name the property: If $x-9=4$, then $x=13$.', r'Addition', s1(x-9-4)==13)
P(r'Name the property: $7(x+3)=7x+21$', r'Distributive', expand(7*(x+3)-(7*x+21))==0)
P(r'Name the property: If $EF=9$ and $GH=EF+4$, then $GH=9+4$.', r'Substitution', 'hand: a definition')
P(r'Solve $5x+8=43$. Give a reason for each step.', r'$5x=35$ (Subtraction); $x=7$ (Division)', s1(5*x+8-43)==7)
P(r'Solve $\dfrac{x-4}{3}=6$. Give a reason for each step.', r'$x-4=18$ (Multiplication); $x=22$ (Addition)', s1((x-4)/3-6)==22)
P(r'Solve $7x-10=3x+18$. Give a reason for each step.', r'$4x-10=18$ (Subtraction); $4x=28$ (Addition); $x=7$ (Division)', s1(7*x-10-(3*x+18))==7)
P(r'Solve $V=\ell wh$ for $h$. Give reasons.', r'$\frac{V}{\ell w}=h$ (Division); $h=\frac{V}{\ell w}$ (Symmetric)', simplify(solve(Eq(a_,b_*c_*x),x)[0]-a_/(b_*c_))==0)
v=s1(3*x+(2*x-1)-44)
P(r'$AC=44$. Find $x$ and $AB$. Give reasons.'+pic(ln(0,4.8),dot(0j,'A'),dot(4.8*27/44+0j,'B'),dot(4.8+0j,'C'),lb(4.8*13.5/44,'$3x$',270),lb(4.8*35.5/44,'$2x-1$',270)), r'$AB+BC=AC$ (Segment Addition); $3x+2x-1=44$ (Substitution); $5x=45$ (Addition); $x=9$ (Division); $AB=27$', v==9 and 3*v==27)
M(r'From $6(x-2)=18$ a student writes $6x-2=18$. What went wrong? Solve the equation.', r'6 multiplies both terms: $6x-12=18$ (Distributive), $6x=30$, $x=5$.', s1(6*(x-2)-18)==5)
W(r'An electrician charges $C=65h+90$ dollars for $h$ hours. Solve for $h$ with reasons. How many hours cost \$350?', r'$C-90=65h$ (Subtraction); $\frac{C-90}{65}=h$ (Division); 4 hours', Q(350-90,65)==4)
W(r'The formula $F=\frac95C+32$ changes Celsius to Fahrenheit. Solve for $C$. Then find $C$ when $F=86$.', r'$C=\frac59(F-32)$; $30°$C', Q(5,9)*(86-32)==30 and Q(9,5)*30+32==86)
X(r'Name the property: $XY=XY$', r'Reflexive', 'hand: a definition')
X(r'Name the property: If $8x=56$, then $x=7$.', r'Division', s1(8*x-56)==7)
X(r'Solve $2(x-5)=14$.', r'$x=12$', s1(2*(x-5)-14)==12)

T('09-056',split=3)
R(r'Start with the \textbf{given}. Write one step on each line, with its reason. End with what you want to \textbf{prove}. $\seg{AB}≅\seg{CD}$ and $AB=CD$ say the same thing.')
F(side(r'Given: $\seg{AC}$ with $AB=14$ and $AC=40$. \; Prove: $BC=26$. Write the missing parts.',fig(ln(0,4.4),dot(0j,'A'),dot(4.4*14/40+0j,'B'),dot(4.4+0j,'C'),lb(.77+0j,'14',270))),[
 (r'1.\;AB=14,\;AC=\blk', r'\blkl'),
 (r'2.\;AB+BC=AC', r'Segment Addition Postulate'),
 (r'3.\;14+BC=40', r'\blkl'),
 (r'4.\;BC=\blk', r'Subtraction Property')], ['40','Given','Substitution','26'])
P(r'Name the property: If $∠X≅∠Y$ and $∠Y≅∠Z$, then $∠X≅∠Z$.', r'Transitive', 'hand: a definition')
P(r'Name the reason: $\ray{QS}$ bisects $∠PQR$, so $m∠PQS=m∠SQR$.', r'Definition of angle bisector', 'hand: a definition')
P(r'Name the reason: $∠3≅∠8$, so $m∠3=m∠8$.', r'Definition of congruent angles', 'hand: a definition')
v=s1(4*x-7-(2*x+9))
P(r'$M$ is the midpoint of $\seg{RS}$. $RM=4x-7$ and $MS=2x+9$. Find $RS$. Name the reason for the first step.', r'$x=8$; $RS=50$. Definition of midpoint', v==8 and 4*v-7==25==2*v+9)
P(r'Given: $\ray{BD}$ bisects $∠ABC$, $m∠ABD=31°$. Prove: $m∠ABC=62°$. Write the missing reasons.'+proof([(r'$m∠ABD=31°$','Given'),(r'$m∠DBC=31°$','_'),(r'$m∠ABC=31°+31°$','_'),(r'$m∠ABC=62°$','Add.')]), r'2.~Definition of angle bisector \; 3.~Angle Addition Postulate', 31+31==62)
P(r'Given: $PQ=RS$. Prove: $PR=QS$. Write the missing parts.'+pic(ln(0,4.6),dot(0j,'P'),dot(1.4+0j,'Q'),dot(3.2+0j,'R'),dot(4.6+0j,'S'))+proof([(r'$PQ=RS$','_'),(r'$PQ+QR=RS+QR$','_'),(r'$PR=PQ+QR$','_'),(r'$QS=QR+RS$','Segment Addition Post.'),(r'$PR=QS$','_')]), r'1.~Given \; 2.~Addition Property \; 3.~Segment Addition Postulate \; 5.~Substitution', near(4.6-3.2,1.4))
P(r'Given: $m∠1=m∠2$ and $m∠2=48°$. Prove: $m∠1=48°$.', r'(1)~$m∠1=m∠2$, $m∠2=48°$ (Given). (2)~$m∠1=48°$ (Substitution, or Transitive Property).', 'hand: proof')
P(r'Given: $K$ is the midpoint of $\seg{JL}$ and $JK=11$. Prove: $JL=22$.'+LINES%4, r'(1)~$JK=11$ (Given). (2)~$KL=11$ (Definition of midpoint). (3)~$JL=JK+KL$ (Segment Addition Postulate). (4)~$JL=22$ (Substitution).', 11+11==22)
P(r'Put the steps in order. Write 1, 2, 3, 4.\par\smallskip \rule{.28in}{.4pt}~~$m∠1=90°$ (Division)\newline \rule{.28in}{.4pt}~~$m∠1+m∠2=180°$, $m∠1=m∠2$ (Given)\newline \rule{.28in}{.4pt}~~$2(m∠1)=180°$ (Combine like terms)\newline \rule{.28in}{.4pt}~~$m∠1+m∠1=180°$ (Substitution)', r'4, 1, 3, 2', Q(180,2)==90)
P(r'Given: $m∠AOB=m∠COD$. Prove: $m∠AOC=m∠BOD$.'+pic(*[ray(0j,2.1*cis(d),6) for d in (0,42,95,137)],*[lb(2.3*cis(d),'$%s$'%s,d,3) for d,s in ((0,'D'),(42,'C'),(95,'B'),(137,'A'))],lb(0j,'$O$',250),ang(0j,cis(95),cis(137),r=.5),ang(0j,cis(0),cis(42),r=.5),u=.85)+LINES%3, r'(1)~$m∠AOB=m∠COD$ (Given). (2)~$m∠AOB+m∠BOC=m∠COD+m∠BOC$ (Addition Property). (3)~$m∠AOC=m∠AOB+m∠BOC$, $m∠BOD=m∠BOC+m∠COD$ (Angle Addition Postulate). (4)~$m∠AOC=m∠BOD$ (Substitution).', 137-95==42 and 137-42==95-0)
M(r'$M$ is on $\seg{AB}$, and $AM=9$. A student writes “$MB=9$, Definition of midpoint.” What went wrong?', r'The problem does not say that $M$ is the midpoint. So we cannot say that $MB=9$.', 'hand: words')
W(r'Two boards have the same length. A carpenter cuts 7 inches off each one. Which property says that the two pieces left are equal?', r'Subtraction Property', 'hand: a definition')
X(r'Name the property: If $\seg{PQ}≅\seg{RS}$, then $\seg{RS}≅\seg{PQ}$.', r'Symmetric', 'hand: a definition')
X(r'$M$ is the midpoint of $\seg{AB}$. $AM=2x$, $MB=18$. Find $x$.', r'$x=9$', s1(2*x-18)==9)
X(r'What is always the reason for the first line of a proof?', r'Given', 'hand: a definition')

T('09-057',split=3)
R(r'Vertical angles are congruent: set them equal. A linear pair is supplementary: add to $180°$. All right angles are congruent. Two angles supplementary (or complementary) to the same angle are congruent.')
F(side(r'Find $m∠1$, $m∠2$, and $m∠3$. Name the theorem.',cross(57,['$57°$','$1$','$2$','$3$'])),[
 (r'm∠2=\blk°', r'Vertical Angles Congruence Theorem'),
 (r'm∠1+57°=\blk°', r'\blkl\ Postulate'),
 (r'm∠1=\blk°,\quad m∠3=\blk°', r'Subtract. $∠1$ and $∠3$ are vertical.')], ['57','180','Linear Pair','123','123'])
P(r'Find $m∠1$, $m∠2$, and $m∠3$.'+pic(cross(78,['$78°$','$1$','$2$','$3$'])), r'$102°$, $78°$, $102°$', 180-78==102)
P(r'Two lines cross. One angle is $129°$. Find the other three.', r'$51°$, $129°$, $51°$', 180-129==51)
P(r'$∠A$ and $∠C$ are both complementary to $∠B$. $m∠B=36°$. Find $m∠A$ and $m∠C$. Name the theorem that says they are congruent.', r'$54°$ and $54°$; Congruent Complements Theorem', 90-36==54)
v=s1(6*x-11-(4*x+19))
P(r'Find $x$ and both angles.'+pic(cross(79,[r'\footnotesize$(6x-11)°$','',r'\footnotesize$(4x+19)°$',''],1.15)), r'$x=15$; both $79°$', v==15 and 6*v-11==79)
v=s1((5*x+9)+(4*x)-180)
P(r'Find $x$ and both angles.'+pic(lp(76,r'\scriptsize$(4x)°$',r'\scriptsize$(5x+9)°$')), r'$x=19$; $76°$ and $104°$', v==19 and 4*v==76 and 5*v+9==104)
v=s1(3*x+14-(5*x-22))
P(r'$∠A$ and $∠C$ are both supplementary to $∠B$. $m∠A=(3x+14)°$ and $m∠C=(5x-22)°$. Find all three.', r'$x=18$; $m∠A=m∠C=68°$, $m∠B=112°$', v==18 and 3*v+14==68 and 180-68==112)
P(r'Two lines cross. Prove: $∠2≅∠4$. Write the missing reasons.'+pic(cross(64,['$1$','$2$','$3$','$4$'],.8))+proof([(r'$m∠2+m∠1=180°$','_'),(r'$m∠4+m∠1=180°$','_'),(r'$∠2≅∠4$','_')]), r'1.~Linear Pair Postulate \; 2.~Linear Pair Postulate \; 3.~Congruent Supplements Theorem', 'hand: proof')
P(r'Given: $∠1$ and $∠2$ are complementary, $m∠1=90°-m∠3$. Prove: $m∠2=m∠3$. Write the missing parts.'+proof([(r'$m∠1+m∠2=90°$','_'),(r'$m∠1=90°-m∠3$','_'),(r'$90°-m∠3+m∠2=90°$','_'),(r'$m∠2=m∠3$','Add $m∠3$. Subtract $90°$.')]), r'1.~Definition of complementary \; 2.~Given \; 3.~Substitution', s1(90-y+x-90)==y)
P(r'Given: $∠1$ and $∠2$ are vertical, and $∠2≅∠3$. Prove: $∠1≅∠3$.'+LINES%3, r'(1)~$∠1$ and $∠2$ are vertical (Given). (2)~$∠1≅∠2$ (Vertical Angles Congruence Theorem). (3)~$∠2≅∠3$ (Given). (4)~$∠1≅∠3$ (Transitive Property).', 'hand: proof')
P(r'Given: $∠1$ and $∠2$ are a linear pair, $m∠1=117°$. Prove: $∠2$ is acute.'+LINES%3, r'(1)~$m∠1+m∠2=180°$ (Linear Pair Postulate). (2)~$117°+m∠2=180°$ (Substitution). (3)~$m∠2=63°$ (Subtraction Property). (4)~$63°<90°$, so $∠2$ is acute (Definition of acute angle).', 180-117==63<90)
M(r'$∠1$ and $∠2$ are both supplementary to $∠3$. A student writes $m∠1+m∠2=180°$. What went wrong? What is true?', r'$∠1$ and $∠2$ are congruent. They are supplementary only if both are $90°$. True: $m∠1=m∠2$.', 'hand: words')
W(r'Two straight roads cross. One corner measures $66°$. A sign maker needs the other three corners. Find them.', r'$114°$, $66°$, $114°$', 180-66==114)
W(r'A pair of pliers opens so that the jaws make a $24°$ angle. Two straight bars cross at the pin. What is the angle between the handles? Name the theorem.', r'$24°$; Vertical Angles Congruence Theorem', 'hand: a theorem')
X(r'Two lines cross. One angle is $37°$. Find the other three.', r'$143°$, $37°$, $143°$', 180-37==143)
X(r'A linear pair measures $(2x)°$ and $(7x)°$. Find $x$.', r'$x=20$', s1(9*x-180)==20)
X(r'Vertical angles measure $(5x)°$ and $(2x+36)°$. Find $x$.', r'$x=12$', s1(5*x-2*x-36)==12)
