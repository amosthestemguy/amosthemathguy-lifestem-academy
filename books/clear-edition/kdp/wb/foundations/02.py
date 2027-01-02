from api import *
def nl(p,q,w=.42): return r'\numline[%g]{%d}{%d}{1}'%(w,p,q)
def sol(l,r,v): return solve(l-r,x)==[v]

T('02-01',split=3)
R(r'Numbers get greater to the right and less to the left. $\lvert x\rvert$ is the distance from 0. It is never negative.')
F(r'Order from least to greatest: \; $2,\; -\lvert 5\rvert,\; -3,\; \lvert -4\rvert$',[
 (r'-\lvert 5\rvert=\blk',r'Absolute value first. Then take the opposite.'),
 (r'\lvert -4\rvert=\blk',r'$-4$ is 4 units from 0.'),
 (r'\blk,\;-3,\;\blk,\;4',r'Read from left to right on a number line.')],['$-5$','4','$-5$','2'])
P(r'Simplify: \; $\lvert -37\rvert$',r'37',abs(-37)==37)
P(r'Simplify: \; $-(-28)$',r'28',-(-28)==28)
P(r'Simplify: \; $-\lvert -9\rvert$',r'$-9$',-abs(-9)==-9)
P(r'Simplify: \; $\lvert -11\rvert-\lvert 6\rvert$',r'5',abs(-11)-abs(6)==5)
P(r'Write $<$ or $>$: \; $-8\;\blank\;{-}6$',r'$<$',-8<-6)
P(r'Write $<$ or $>$: \; $-12\;\blank\;{-}17$',r'$>$',-12>-17)
P(r'Write $<$ or $>$: \; $-\lvert -4\rvert\;\blank\;\lvert -1\rvert$',r'$<$',-abs(-4)<abs(-1))
P(r'Mark the points $-5$, $-1$, $0$ and $4$.\par\vspace{12pt}\hspace*{.6em}'+nl(-6,6,.5),r'$-5$ is 5 units left of 0, $-1$ is 1 unit left, $4$ is 4 units right.',(abs(-5),abs(-1),abs(4))==(5,1,4) and -5<-1<0<4)
P(r'Order from least to greatest: \newline $7,\; -2,\; -13,\; 0,\; -9$',r'$-13, -9, -2, 0, 7$',sorted([7,-2,-13,0,-9])==[-13,-9,-2,0,7])
P(r'List every integer between $-5$ and 1.',r'$-4, -3, -2, -1, 0$',list(range(-4,1))==[-4,-3,-2,-1,0])
M(r'Noor wrote $-15>-6$ because 15 is greater than 6. What went wrong? Write the correct answer.',r'$-15$ is farther to the left on the number line, so it is less. $-15<-6$',-15<-6)
W(r'Water freezes at $0^\circ$C. Four cities are at $-7^\circ$C, $3^\circ$C, $-12^\circ$C and $-1^\circ$C. Which is coldest? In which cities does water freeze?',r'$-12^\circ$C is coldest; the cities at $-7$, $-12$ and $-1$',min(-7,3,-12,-1)==-12 and [i for i in (-7,3,-12,-1) if i<0]==[-7,-12,-1])
W(r'The Dead Sea shore is about 430 meters below sea level. Write its height as an integer. How far is it from sea level?',r'$-430$; 430 meters',abs(-430)==430)
X(r'Simplify: \; $-\lvert 14\rvert$',r'$-14$',-abs(14)==-14)
X(r'Order from least to greatest: \; $-6, 3, -10, 1$',r'$-10, -6, 1, 3$',sorted([-6,3,-10,1])==[-10,-6,1,3])
X(r'Write the opposite of $-45$.',r'45',-(-45)==45)

T('02-02',split=3)
R(r'Same signs: add the absolute values and keep the sign. \\ Different signs: subtract the absolute values. Use the sign of the number with the greater absolute value.')
F(r'Add: \; $-12+7+(-9)+6$',[
 (r'7+6=\blk',r'Add the positive numbers.'),
 (r'-12+(-9)=\blk',r'Add the negative numbers. Keep the sign.'),
 (r'13+(-21)=\blk',r'Different signs: $21-13=8$. $-21$ has the greater absolute value.')],['13','$-21$','$-8$'])
P(r'Use the number line to add: \; $-2+(-3)$\par\vspace{16pt}\hspace*{.6em}'+nl(-7,3,.56),r'$-5$',-2+-3==-5)
P(r'Use the number line to add: \; $-4+7$\par\vspace{16pt}\hspace*{.6em}'+nl(-5,5,.56),r'3',-4+7==3)
P(r'Add: \; $-14+(-19)$',r'$-33$',-14+-19==-33)
P(r'Add: \; $-7+(-8)+(-6)$',r'$-21$',-7-8-6==-21)
P(r'Add: \; $-13+5$',r'$-8$',-13+5==-8)
P(r'Add: \; $41+(-24)$',r'17',41-24==17)
P(r'Add: \; $-58+90$',r'32',-58+90==32)
P(r'Add: \; $18+(-7)+(-25)$',r'$-14$',18-7-25==-14)
P(r'Add: \; $-30+12+(-9)+27$',r'0',-30+12-9+27==0)
P(r'Fill the blank: \; $-20+\blank=-6$',r'14',-6+20==14)
M(r'Diego wrote $-9+4=-13$. What went wrong? Write the correct answer.',r'The signs are different, so subtract: $9-4=5$. $-9$ has the greater absolute value, so the answer is $-5$.',-9+4==-5)
W(r'The temperature on Mars is $-60^\circ$C before sunrise. It rises 45 degrees by noon. What is the temperature at noon?',r'$-15^\circ$C',-60+45==-15)
W(r'A football team gains 8 yards, loses 13 yards, then gains 9 yards. Write a sum of integers. How many yards is it ahead or behind?',r'$8+(-13)+9=4$; 4 yards ahead',8-13+9==4)
X(r'Add: \; $-26+(-17)$',r'$-43$',-26-17==-43)
X(r'Add: \; $-35+19$',r'$-16$',-35+19==-16)
X(r'Add: \; $-8+15+(-4)$',r'3',-8+15-4==3)

T('02-03',split=3)
R(r'Keep the first number. Change $-$ to $+$. Change the second number to its opposite. Then add. \; Distance $=\lvert a-b\rvert$')
F(r'Subtract: \; $-6-(-14)$',[
 (r'=-6+\blk',r'Keep $-6$. Add the opposite of $-14$.'),
 (r'14-6=\blk',r'Different signs: subtract.'),
 (r'-6-(-14)=\blk',r'14 has the greater absolute value, so the answer is positive.')],['14','8','8'])
P(r'Subtract: \; $4-13$',r'$-9$',4-13==-9)
P(r'Subtract: \; $-7-12$',r'$-19$',-7-12==-19)
P(r'Subtract: \; $0-36$',r'$-36$',0-36==-36)
P(r'Subtract: \; $11-(-8)$',r'19',11+8==19)
P(r'Subtract: \; $-5-(-17)$',r'12',-5+17==12)
P(r'Subtract: \; $-41-(-16)$',r'$-25$',-41+16==-25)
P(r'Work out: \; $-3-(-9)-14$',r'$-8$',-3+9-14==-8)
P(r'Work out: \; $12-20+(-5)-(-6)$',r'$-7$',12-20-5+6==-7)
P(r'Find the distance between $-4$ and 6. Mark the two points.\par\vspace{16pt}\hspace*{.6em}'+nl(-6,7,.5),r'10 units',abs(-4-6)==10)
P(r'Find the distance between $-42$ and $-15$.',r'27 units',abs(-42+15)==27)
M(r'Sofia wrote: \; $-8-(-3)=8+3=11$. What went wrong? Write the correct answer.',r'Only the second number changes. The $-8$ stays: $-8+3=-5$.',-8-(-3)==-5)
W(r'The Moon gets as hot as $120^\circ$C in the day and as cold as $-130^\circ$C at night. How many degrees apart are they?',r'250 degrees',120-(-130)==250)
W(r'A diver is at $-18$ meters. A shipwreck is at $-47$ meters. How much deeper is the shipwreck than the diver?',r'29 meters',abs(-18-(-47))==29)
X(r'Subtract: \; $-9-15$',r'$-24$',-9-15==-24)
X(r'Subtract: \; $6-(-19)$',r'25',6+19==25)
X(r'Find the distance between $-8$ and 13.',r'21 units',abs(-8-13)==21)

T('02-04',split=3)
R(r'Same signs: positive answer. Different signs: negative answer. \\ $(-3)^2=(-3)(-3)=9$, but $-3^2=-(3\cdot 3)=-9$.')
F(r'Evaluate: \; $\dfrac{(-6)(-10)}{-4}$',[
 (r'(-6)(-10)=\blk',r'Same signs: positive'),
 (r'60\div 4=\blk',r'Divide the absolute values.'),
 (r'\dfrac{60}{-4}=\blk',r'Different signs: negative')],['60','15','$-15$'])
P(r'Multiply: \; $(-7)(9)$',r'$-63$',-7*9==-63)
P(r'Multiply: \; $(-8)(-12)$',r'96',-8*-12==96)
P(r'Multiply: \; $(-2)(-5)(-9)$',r'$-90$',-2*-5*-9==-90)
P(r'Multiply: \; $(-3)(2)(-4)(5)$',r'120',-3*2*-4*5==120)
P(r'Divide: \; $-72\div 8$',r'$-9$',Q(-72,8)==-9)
P(r'Divide: \; $\dfrac{-91}{-7}$',r'13',Q(-91,-7)==13)
P(r'Evaluate: \; $\dfrac{(-9)(8)}{-6}$',r'12',Q(-9*8,-6)==12)
P(r'Evaluate: \; $(-6)^2$ and $-6^2$',r'36 and $-36$',((-6)**2,-6**2)==(36,-36))
P(r'Evaluate: \; $(-5)^3$',r'$-125$',(-5)**3==-125)
P(r'Evaluate: \; $(-2)^4\cdot(-1)^7$',r'$-16$',(-2)**4*(-1)**7==-16)
M(r'Ming wrote $-8^2=64$. What went wrong? Write the correct answer.',r'The base is 8, not $-8$. Find $8^2=64$ first. Then take the opposite: $-64$.',-8**2==-64 and (-8)**2==64)
W(r'A submarine goes down 35 meters every minute. Write the change as an integer. Where is it after 6 minutes, if it starts at the surface?',r'$-35$; $6(-35)=-210$ meters',6*-35==-210)
W(r'Over 5 nights the temperature changes by $-20$ degrees in all. The change is the same each night. What is the change each night?',r'$-20\div 5=-4$ degrees',Q(-20,5)==-4)
X(r'Multiply: \; $(-11)(-6)$',r'66',-11*-6==66)
X(r'Evaluate: \; $-9^2$',r'$-81$',-9**2==-81)
X(r'Divide: \; $-132\div 11$',r'$-12$',Q(-132,11)==-12)

T('02-05',split=3)
R(r'PEMDAS: parentheses, exponents, multiply and divide (left to right), add and subtract (left to right). Keep the negative sign with its number.')
F(r'Evaluate: \; $7-4(2-5)^2$',[
 (r'=7-4(\blk)^2',r'Parentheses'),
 (r'=7-4(\blk)',r'Exponent. Same signs: positive.'),
 (r'=7-\blk',r'Multiply before you subtract.'),
 (r'=\blk',r'$7+(-36)$')],['$-3$','9','36','$-29$'])
P(r'Evaluate: \; $-7+4(-3)$',r'$-19$',-7+4*-3==-19)
P(r'Evaluate: \; $-30\div(-6)+8$',r'13',Q(-30,-6)+8==13)
P(r'Evaluate: \; $9-2(-8)$',r'25',9-2*-8==25)
P(r'Evaluate: \; $-5+6(3-7)$',r'$-29$',-5+6*(3-7)==-29)
P(r'Evaluate: \; $(-7)^2-60$',r'$-11$',(-7)**2-60==-11)
P(r'Evaluate: \; $-4^2+5(-1)^3$',r'$-21$',-4**2+5*(-1)**3==-21)
P(r'Evaluate: \; $\lvert -9+4\rvert-\lvert 3-11\rvert$',r'$-3$',abs(-9+4)-abs(3-11)==-3)
P(r'Evaluate: \; $-4[6-(-3)]\div 6$',r'$-6$',Q(-4*(6+3),6)==-6)
P(r'Evaluate: \; $8-3[-1-(2-5)^2]$',r'38',8-3*(-1-(2-5)**2)==38)
P(r'Evaluate: \; $\dfrac{(-5)^2-3(-1)}{-4}$',r'$-7$',Q((-5)**2-3*-1,-4)==-7)
M(r'Tomas wrote: \; $10-3(-2)=7(-2)=-14$. What went wrong? Write the correct answer.',r'Multiply before you subtract. $3(-2)=-6$, and $10-(-6)=16$.',10-3*-2==16 and (10-3)*-2==-14)
W(r'A freezer is at $4^\circ$C. It cools 3 degrees each hour for 7 hours. Then the door is left open and it warms 5 degrees. Write one expression and evaluate it.',r'$4+7(-3)+5=-12$; $-12^\circ$C',4+7*-3+5==-12)
W(r'A test gives 4 points for a right answer and $-1$ point for a wrong one. Lin has 13 right and 7 wrong. Write one expression and find the score.',r'$13(4)+7(-1)=45$ points',13*4+7*-1==45)
X(r'Evaluate: \; $-6+2(-9)$',r'$-24$',-6+2*-9==-24)
X(r'Evaluate: \; $(-3-4)^2$',r'49',(-3-4)**2==49)
X(r'Evaluate: \; $12-5(-2)$',r'22',12-5*-2==22)

T('02-06',split=3)
R(r'SADMEP is the order to undo. First undo subtraction and addition. Then undo division and multiplication. Do the same thing to both sides.')
F(r'Solve: \; $-3x+8=26$',[
 (r'-3x+8-\blk=26-\blk',r'Undo the addition first.'),
 (r'-3x=\blk',r'Simplify.'),
 (r'x=\blk',r'Divide both sides by $-3$. Different signs: negative.'),
 (r'-3(\blk)+8=26',r'Check.')],['8','8','18','$-6$','$-6$'])
P(r'Solve: \; $x+17=9$',r'$x=-8$',sol(x+17,9,-8))
P(r'Solve: \; $y-11=-4$',r'$y=7$',sol(x-11,-4,7))
P(r'Solve: \; $-25=n+6$',r'$n=-31$',sol(x+6,-25,-31))
P(r'Solve: \; $-8x=56$',r'$x=-7$',sol(-8*x,56,-7))
P(r'Solve: \; $\dfrac{k}{-6}=-9$',r'$k=54$',sol(x/-6,-9,54))
P(r'Solve: \; $4x+9=-15$',r'$x=-6$',sol(4*x+9,-15,-6))
P(r'Solve: \; $-7x-3=32$',r'$x=-5$',sol(-7*x-3,32,-5))
P(r'Solve: \; $6-2x=30$',r'$x=-12$',sol(6-2*x,30,-12))
P(r'Solve: \; $\dfrac{x}{4}-5=-8$',r'$x=-12$',sol(x/4-5,-8,-12))
P(r'Solve: \; $\dfrac{m}{-3}+7=2$',r'$m=15$',sol(x/-3+7,2,15))
M(r'Aisha solved $5-3x=20$ like this: \; $3x=15$, so $x=5$. What went wrong? Write the correct answer.',r'The minus sign stays with $3x$: $-3x=15$. Divide both sides by $-3$: $x=-5$.',sol(5-3*x,20,-5) and 5-3*5!=20)
W(r'The air at the foot of a mountain is $12^\circ$C. It cools 6 degrees for each kilometer up. At the top it is $-18^\circ$C. How high is the climb? Solve $12-6k=-18$.',r'$k=5$; 5 kilometers',sol(12-6*x,-18,5))
W(r'A shop owes \ifng{\naira 90,000}{\$900}. It pays back \ifng{\naira 15,000}{\$150} each week. Its balance starts at \ifng{$-90{,}000$}{$-900$}. Write an equation for the number of weeks $w$ until the balance is 0. Solve it.',r'\ifng{$-90{,}000+15{,}000w=0$}{$-900+150w=0$}; $w=6$ weeks',sol(-90000+15000*x,0,6) and sol(-900+150*x,0,6))
X(r'Solve $x+30=12$.',r'$x=-18$',sol(x+30,12,-18))
X(r'Solve $-4n=-68$.',r'$n=17$',sol(-4*x,-68,17))
X(r'Solve $2x+11=-7$.',r'$x=-9$',sol(2*x+11,-7,-9))
