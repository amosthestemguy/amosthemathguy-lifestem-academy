from api import *
def sol(l,r,*v): return sorted(solve(l-r,x))==sorted(v)
def same(p,q): return expand(p-q)==0
def ng(p,q): return r'\ifng{%s}{%s}'%(p,q)
def nl(p,q,w=.5): return r'\par\vspace{16pt}\hspace*{.6em}\numline[%g]{%d}{%d}{1}'%(w,p,q)
def iq(rel,s): return sp.solveset(rel,x,S.Reals)==s
I,oo=sp.Interval,sp.oo

T('03-01',split=3)
R(r"``5 less than $n$'' is $n-5$. Start with the amount that comes after ``less than'' or ``more than.''")
F(r'A bike costs \ifng{\naira 500}{\$5} to rent, plus \ifng{\naira 300}{\$3} for each hour. Write the cost of $h$ hours. Then find the cost of 4 hours.',[
 (r'\blk\,h',r'The amount that changes gets the variable.'),
 (r'\ifng{300}{3}h+\blk',r'Add the amount that is paid once.'),
 (r'\ifng{300}{3}(\blk)+\ifng{500}{5}=\blk',r'Put 4 in place of $h$. Write the money sign with the answer.')],[ng('300','3'),ng('500','5'),'4',ng(r'\naira 1,700',r'\$17')])
P(r'Write as an expression: eleven more than $y$',r'$y+11$','hand: start with y, add 11')
P(r'Write as an expression: eight less than $m$',r'$m-8$','hand: start with m, take away 8')
P(r'Write as an expression: the product of 12 and $k$',r'$12k$','hand: product means multiply')
P(r'Write as an expression: the quotient of $t$ and 9',r'$\dfrac{t}{9}$','hand: quotient means divide, first number on top')
P(r'Write as an expression: ten less than triple $n$',r'$3n-10$','hand: triple n is 3n, then subtract 10')
P(r'Write as an expression: six more than the square of $a$',r'$a^2+6$','hand: square first, then add 6')
P(r'Write as an expression: five times the sum of $c$ and 3',r'$5(c+3)$','hand: 5 times the whole sum')
P(r'Write in words: \; $4x-7$',r'seven less than four times $x$','hand: multiply first, then subtract 7')
P(r'Write in words: \; $2(b+9)$',r'two times the sum of $b$ and 9','hand: name the sum as one amount')
P(r'Write the number of days in $w$ weeks and $d$ days. Then find it for 3 weeks and 4 days.',r'$7w+d$; 25 days',7*3+4==25)
M(r"Jonas wrote ``9 less than $p$'' as $9-p$. What went wrong? Write the correct expression.",r'Start with the amount after ``less than\textquotedblright: start with $p$, then take away 9. $p-9$',20-9==11 and 9-20!=11)
W(r'A candle is 24 cm tall. It burns down 2 cm each hour. Write its height after $h$ hours. Then find the height after 5 hours.',r'$24-2h$; 14 cm',24-2*5==14)
W(ng(r'A phone plan costs \naira 2,000 a month plus \naira 150 for each GB of data. Write the cost of $g$ GB. Then find the cost of 12 GB.',r'A phone plan costs \$20 a month plus \$3 for each GB of data. Write the cost of $g$ GB. Then find the cost of 12 GB.'),ng(r'$150g+2{,}000$; \naira 3,800',r'$3g+20$; \$56'),(150*12+2000,3*12+20)==(3800,56))
X(r'Write as an expression: four less than $r$',r'$r-4$','hand: start with r, take away 4')
X(r'Write as an expression: two times the sum of $n$ and 7',r'$2(n+7)$','hand: 2 times the whole sum')
X(r'Write as an expression: one more than triple $k$',r'$3k+1$','hand: triple k, then add 1')

T('03-02',split=3)
R(r'Replace each variable with its value in parentheses. Then follow PEMDAS.')
F(r'Evaluate $2x^2-5y$ when $x=-3$ and $y=4$.',[
 (r'2(\blk)^2-5(\blk)',r'Replace both variables. Use parentheses.'),
 (r'=2(\blk)-5(4)',r'Exponent first'),
 (r'=18-\blk',r'Multiply.'),
 (r'=\blk',r'Subtract.')],['$-3$','4','9','20','$-2$'])
P(r'Evaluate $5x-8$ when $x=6$.',r'22',5*6-8==22)
P(r'Evaluate $9-4n$ when $n=-3$.',r'21',9-4*-3==21)
P(r'Evaluate $6(y+5)$ when $y=-7$.',r'$-12$',6*(-7+5)==-12)
P(r'Evaluate $n^2$ when $n=-8$. Then evaluate $-n^2$ when $n=8$.',r'64 and $-64$',((-8)**2,-8**2)==(64,-64))
P(r'Evaluate $2x^2-x+3$ when $x=-4$.',r'39',2*(-4)**2+4+3==39)
P(r'Evaluate $4a-3b$ when $a=2$ and $b=5$.',r'$-7$',4*2-3*5==-7)
P(r'Evaluate $\dfrac{x-y}{4}$ when $x=7$ and $y=-5$.',r'3',Q(7+5,4)==3)
P(r'Evaluate $\dfrac{(a+b)^2}{a-b}$ when $a=1$ and $b=-7$.',r'$\dfrac{36}{8}=\dfrac92$',Q((1-7)**2,1+7)==Q(9,2))
P(r'Use $P=2l+2w$. Find $P$ when $l=25$ m and $w=11$ m.',r'72 m',2*25+2*11==72)
P(r'Use $A=\dfrac{bh}{2}$. Find $A$ when $b=16$ cm and $h=9$ cm.',r'$72\text{ cm}^2$',Q(16*9,2)==72)
M(r'Rosa evaluated $x^2$ when $x=-6$ and wrote $-6^2=-36$. What went wrong? Write the correct answer.',r'Put $-6$ in parentheses: $(-6)^2=(-6)(-6)=36$.',(-6)**2==36 and -6**2==-36)
W(r'Use $F=\dfrac{9C}{5}+32$. The body temperature of a healthy person is about $37^\circ$C. Find it in degrees Fahrenheit.',r'$98.6^\circ$F',Q(9*37,5)+32==Q('98.6'))
W(r'Use $d=rt$. A train travels at 85 kilometers per hour. How far does it go in 4 hours?',r'340 kilometers',85*4==340)
X(r'Evaluate $7x+2$ when $x=-3$.',r'$-19$',7*-3+2==-19)
X(r'Evaluate $a^2-b$ when $a=-5$ and $b=9$.',r'16',(-5)**2-9==16)
X(r'Evaluate $3(n-4)$ when $n=10$.',r'18',3*(10-4)==18)

T('03-03',split=3)
R(r'The number outside the parentheses multiplies every term inside, signs included. A minus sign in front means multiply by $-1$.')
F(r'Simplify $-3(2x-5)+4x$.',[
 (r'(-3)(2x)+(-3)(-5)+4x',r'$-3$ multiplies both terms.'),
 (r'=\blk\,x+\blk+4x',r'$(-3)(-5)$ is positive.'),
 (r'=\blk\,x+15',r'Add the $x$ terms.')],['$-6$','15','$-2$'])
P(r'Simplify $9(4n)$.',r'$36n$',same(9*(4*x),36*x))
P(r'Simplify $(-7)(6y)$.',r'$-42y$',same(-7*6*y,-42*y))
P(r'Simplify $(-4a)(-2b)(5)$.',r'$40ab$',same((-4*a_)*(-2*b_)*5,40*a_*b_))
P(r'Simplify $(8k)(-3k)$.',r'$-24k^2$',same(8*x*-3*x,-24*x**2))
P(r'Simplify $5(x+9)$.',r'$5x+45$',same(5*(x+9),5*x+45))
P(r'Simplify $-6(3m-4)$.',r'$-18m+24$',same(-6*(3*x-4),-18*x+24))
P(r'Simplify $-(4a-7b+1)$.',r'$-4a+7b-1$',same(-(4*a_-7*b_+1),-4*a_+7*b_-1))
P(r'Simplify $4(2x+3)+3(x-5)$.',r'$11x-3$',same(4*(2*x+3)+3*(x-5),11*x-3))
P(r'Simplify $6(a-1)-(2a-9)$.',r'$4a+3$',same(6*(a_-1)-(2*a_-9),4*a_+3))
P(r'Simplify $2\left[4(x-3)+7\right]$.',r'$8x-10$',same(2*(4*(x-3)+7),8*x-10))
M(r'Karim wrote: \; $5(x+8)=5x+8$. What went wrong? Write the correct answer.',r'5 must multiply every term inside. $5\times 8=40$, so the answer is $5x+40$.',same(5*(x+8),5*x+40) and not same(5*(x+8),5*x+8))
W(r'A wall is $h$ meters high. One part is brick and is 6 meters long. The other part is glass and is 3 meters long. Write the total area with parentheses. Then simplify.',r'$h(6+3)=6h+3h=9h$ square meters',same(x*(6+3),9*x) and same(6*x+3*x,9*x))
W(r"A lab kit has $x$ test tubes and 4 clips. A teacher buys 15 kits. Write the total number of items with parentheses. Simplify. Then find the total when $x=6$.",r'$15(x+4)=15x+60$; 150 items',same(15*(x+4),15*x+60) and 15*6+60==150)
X(r'Simplify $-8(x+2)$.',r'$-8x-16$',same(-8*(x+2),-8*x-16))
X(r'Simplify $-(3n-11)$.',r'$-3n+11$',same(-(3*x-11),-3*x+11))
X(r'Simplify $7(2y-3)$.',r'$14y-21$',same(7*(2*y-3),14*y-21))

T('03-04',split=3)
R(r'Like terms have the same letters with the same exponents. Add or subtract the coefficients. Keep the variable part the same.')
F(r'Simplify $9x-4+3y-2x+10$.',[
 (r'9x-2x+3y-4+10',r'Put like terms together. Move each sign with its term.'),
 (r'9x-2x=\blk\,x',r'Subtract the coefficients.'),
 (r'-4+10=\blk',r'Add the plain numbers.'),
 (r'=7x+\blk\,y+\blk',r'$3y$ has no like term.')],['7','6','3','6'])
P(r'Simplify $8x+7x$.',r'$15x$',same(8*x+7*x,15*x))
P(r'Simplify $11n-6n+n$.',r'$6n$',same(11*x-6*x+x,6*x))
P(r'Simplify $-5c+2c-9c$.',r'$-12c$',same(-5*x+2*x-9*x,-12*x))
P(r'Simplify $13y^2-8y^2$.',r'$5y^2$',same(13*y**2-8*y**2,5*y**2))
P(r'Simplify $4x+9-7x-3$.',r'$-3x+6$',same(4*x+9-7*x-3,-3*x+6))
P(r'Simplify $6a+5b-2a-8b$.',r'$4a-3b$',same(6*a_+5*b_-2*a_-8*b_,4*a_-3*b_))
P(r'Simplify $2a^2+7a-5+a^2-9a$.',r'$3a^2-2a-5$',same(2*a_**2+7*a_-5+a_**2-9*a_,3*a_**2-2*a_-5))
P(r'Simplify $4(x+2)+3(x-6)$.',r'$7x-10$',same(4*(x+2)+3*(x-6),7*x-10))
P(r'Simplify $5(2y-1)-3(y-4)$.',r'$7y+7$',same(5*(2*y-1)-3*(y-4),7*y+7))
P(r'Simplify $3(x^2-x)-(x^2+4x-8)$.',r'$2x^2-7x+8$',same(3*(x**2-x)-(x**2+4*x-8),2*x**2-7*x+8))
M(r'Sana wrote: \; $5a+3b=8ab$. What went wrong? What is the correct answer?',r'$5a$ and $3b$ are unlike terms. They cannot be combined. $5a+3b$ is already in its shortest form.',5*2+3*1!=8*2*1 and not same(5*a_+3*b_,8*a_*b_))
W(r'Find the perimeter of this plot of land. Simplify. Then find it when $x=10$.\par\vspace{4pt}\hspace*{1.9em}\begin{tikzpicture}[x=.42cm,y=.42cm,font=\small]\draw[thick] (0,0) rectangle (6,3);\node[above] at (3,3){$2x+5$ meters};\node[right] at (6,1.5){$x$ meters};\end{tikzpicture}',r'$6x+10$; 70 meters',same(2*(2*x+5)+2*x,6*x+10) and 6*10+10==70)
W(r'A drum of water holds $5w$ liters. In the morning $2w+3$ liters are used. In the evening $w+4$ liters are used. Write and simplify what is left.',r'$5w-(2w+3)-(w+4)=2w-7$ liters',same(5*x-(2*x+3)-(x+4),2*x-7))
X(r'Simplify $10m-14m$.',r'$-4m$',same(10*x-14*x,-4*x))
X(r'Simplify $3x+8-x-12$.',r'$2x-4$',same(3*x+8-x-12,2*x-4))
X(r'Simplify $2(n+5)-6n$.',r'$-4n+10$',same(2*(x+5)-6*x,-4*x+10))

T('03-05',split=3)
R(r'Remove parentheses. Combine like terms. Move the variable to one side. Undo in reverse order: SADMEP. Check.')
F(r'Solve $7x-4=3x+20$.',[
 (r'7x-\blk\,x-4=20',r'Subtract $3x$ from both sides.'),
 (r'4x=\blk',r'Add 4 to both sides.'),
 (r'x=\blk',r'Divide both sides by 4.'),
 (r'7(6)-4=\blk=3(6)+20',r'Check. Both sides are equal.')],['3','24','6','38'])
P(r'Solve $4x+7=31$.',r'$x=6$',sol(4*x+7,31,6))
P(r'Solve $-5x+6=-29$.',r'$x=7$',sol(-5*x+6,-29,7))
P(r'Solve $\dfrac{x}{6}+4=1$.',r'$x=-18$',sol(x/6+4,1,-18))
P(r'Solve $9x=4x+45$.',r'$x=9$',sol(9*x,4*x+45,9))
P(r'Solve $6x-5=2x+19$.',r'$x=6$',sol(6*x-5,2*x+19,6))
P(r'Solve $-4x+13=3x-8$.',r'$x=3$',sol(-4*x+13,3*x-8,3))
P(r'Solve $4(x-3)=2(x+5)$.',r'$x=11$',sol(4*(x-3),2*(x+5),11))
P(r'Solve $7-3(x-1)=2x-15$.',r'$x=5$',sol(7-3*(x-1),2*x-15,5))
P(r'Solve $2(4x-3)=8x+1$.',r'no solution',solve(2*(4*x-3)-8*x-1,x)==[] and same(2*(4*x-3)-8*x-1,-7))
P(r'Solve $5(x-2)=5x-10$.',r'every number is a solution',same(5*(x-2),5*x-10))
M(r'Leila solved $2(x+3)=16$ like this: \; $2x+3=16$, \; $2x=13$, \; $x=6.5$. What went wrong? Write the correct answer.',r'2 must multiply the 3 as well: $2x+6=16$. Then $2x=10$ and $x=5$.',sol(2*(x+3),16,5) and sol(2*x+3,16,Rational(13,2)))
W(r'Tank A has 200 liters and gains 15 liters a minute. Tank B has 480 liters and loses 20 liters a minute. After how many minutes are they equal?',r'$200+15t=480-20t$; 8 minutes',sol(200+15*x,480-20*x,8))
W(ng(r'Gym A costs \naira 5,000 to join and \naira 2,000 a visit. Gym B is \naira 3,000 a visit. After how many visits is the cost the same?',r'Gym A costs \$30 to join and \$4 a visit. Gym B is \$10 a visit. After how many visits is the cost the same?'),ng(r'$5{,}000+2{,}000v=3{,}000v$; 5 visits',r'$30+4v=10v$; 5 visits'),sol(5000+2000*x,3000*x,5) and sol(30+4*x,10*x,5))
X(r'Solve $8x-5=43$.',r'$x=6$',sol(8*x-5,43,6))
X(r'Solve $5x=2x-21$.',r'$x=-7$',sol(5*x,2*x-21,-7))
X(r'Solve $4(x-1)=28$.',r'$x=8$',sol(4*(x-1),28,8))

T('03-06',split=3)
R(r'One fraction = one fraction: cross multiply. More fractions: multiply \textbf{every} term by the LCM of the denominators.')
F(r'Solve $\dfrac{x}{2}+\dfrac{x}{3}=10$.',[
 (r'\text{LCM of 2 and 3}=\blk',r'Find the LCM of the bottoms.'),
 (r'\blk\,x+2x=60',r'Multiply every term by 6, the 10 too.'),
 (r'\blk\,x=60',r'Combine like terms.'),
 (r'x=\blk',r'Divide both sides.')],['6','3','5','12'])
P(r'Solve $\dfrac{x}{15}=\dfrac{4}{10}$.',r'$x=6$',sol(x/15,Rational(4,10),6))
P(r'Solve $\dfrac{9}{x}=\dfrac{27}{12}$.',r'$x=4$',sol(9*12,27*x,4))
P(r'Solve $\dfrac{x-2}{5}=3$.',r'$x=17$',sol((x-2)/5,3,17))
P(r'Solve $\dfrac{x+5}{4}=\dfrac{x+1}{2}$.',r'$x=3$',sol((x+5)/4,(x+1)/2,3))
P(r'Solve $2(5x-1)-3(2x+3)=9$.',r'$x=5$',sol(2*(5*x-1)-3*(2*x+3),9,5))
P(r'Solve $\dfrac{x}{4}-\dfrac{x}{12}=3$.',r'$x=18$',sol(x/4-x/12,3,18))
P(r'Solve $\dfrac{3x}{4}-5=\dfrac{x}{8}$.',r'$x=8$',sol(3*x/4-5,x/8,8))
P(r'Solve $\dfrac{x+3}{2}-\dfrac{x-2}{3}=4$.',r'$x=11$',sol((x+3)/2-(x-2)/3,4,11))
P(r'Solve $0.7x-1.5=0.4x+0.9$.',r'$x=8$',sol(Rational(7,10)*x-Rational(3,2),Rational(4,10)*x+Rational(9,10),8))
P(r'Solve $\dfrac{x}{5}=\dfrac{20}{x}$.',r'$x=10$ or $x=-10$',sol(x*x,5*20,10,-10))
M(r'Musa solved $\dfrac{x}{3}+\dfrac{x}{6}=4$ like this: \; $2x+x=4$. What went wrong? Write the correct answer.',r'Every term must be multiplied by 6, the 4 too. $2x+x=24$, so $x=8$.',sol(x/3+x/6,4,8))
W(r'Four sevenths of the plants in a garden are beans. There are 36 bean plants. How many plants are in the garden? Use $\dfrac47=\dfrac{36}{x}$.',r'63 plants',sol(4*x,7*36,63))
W(r'A cyclist rides a road at 20 km/h and comes back at 30 km/h. The two rides take 5 hours in all. Solve $\dfrac{d}{20}+\dfrac{d}{30}=5$ to find the length of the road.',r'$d=60$; 60 km',sol(x/20+x/30,5,60))
X(r'Solve $\dfrac{x}{8}=\dfrac{9}{12}$.',r'$x=6$',sol(x/8,Rational(9,12),6))
X(r'Solve $\dfrac{x+4}{3}=5$.',r'$x=11$',sol((x+4)/3,5,11))
X(r'Solve $\dfrac{x}{2}-\dfrac{x}{7}=5$.',r'$x=14$',sol(x/2-x/7,5,14))

T('03-07',split=3)
R(r'Let a letter stand for the unknown. Turn the words into an equation. Solve it. Answer the question in words with units.')
F(r'Ken is 6 years older than Ruth. Their ages add up to 34. Find both ages.',[
 (r'r+(r+\blk)=34',r'Ruth is $r$. Ken is 6 years older.'),
 (r'2r=\blk',r'Combine. Subtract 6.'),
 (r'r=\blk',r'Divide by 2. This is Ruth\textquoteright s age.'),
 (r'14+6=\blk',r'This is Ken\textquoteright s age.')],['6','28','14','20'])
P(r'I think of a number, multiply it by 5 and subtract 8. The result is 37. Find the number.',r'9',sol(5*x-8,37,9))
P(r'A third of a number, added to 7, gives 15. Find the number.',r'24',sol(x/3+7,15,24))
P(ng(r'Four rulers and a bag cost \naira 5,800. The bag costs \naira 5,000. Find the cost of one ruler.',r'Four rulers and a bag cost \$31. The bag costs \$23. Find the cost of one ruler.'),ng(r'\naira 200',r'\$2'),sol(4*x+5000,5800,200) and sol(4*x+23,31,2))
P(r'A wire 72 cm long is cut into two pieces. One piece is 14 cm longer than the other. Find both lengths.',r'29 cm and 43 cm',sol(x+x+14,72,29) and 29+14==43)
P(r'The length of a rectangle is 7 cm more than its width. Its perimeter is 54 cm. Find its length and width.',r'length 17 cm, width 10 cm',sol(2*(x+x+7),54,10) and 10+7==17)
P(r'Three consecutive whole numbers add up to 93. Find them.',r'30, 31, 32',sol(x+x+1+x+2,93,30))
P(r'Three consecutive odd numbers add up to 57. Find them.',r'17, 19, 21',sol(x+x+2+x+4,57,17))
P(r'The angles of a triangle are $x^\circ$, $(x+15)^\circ$ and $(x+30)^\circ$. Find them.',r'$45^\circ$, $60^\circ$, $75^\circ$',sol(x+x+15+x+30,180,45))
P(r'A mother is 5 times as old as her son. In 4 years their ages will add up to 50. Find their ages now.',r'son 7, mother 35',sol(x+4+5*x+4,50,7) and 5*7==35)
P(ng(r'Hauwa has 15 notes. Some are \naira 200 notes. The rest are \naira 500 notes. They are worth \naira 5,100. How many of each are there?',r'Hana has 15 bills. Some are \$5 bills. The rest are \$10 bills. They are worth \$110. How many of each are there?'),ng(r'eight \naira 200 notes and seven \naira 500 notes',r'eight \$5 bills and seven \$10 bills'),sol(200*x+500*(15-x),5100,8) and sol(5*x+10*(15-x),110,8))
M(r'Two numbers add up to 40. One is 3 times the other. Mia wrote $x+3=40$. What went wrong? Write the correct equation and find the numbers.',r"``3 times'' means multiply. The numbers are $x$ and $3x$: \; $x+3x=40$, so $x=10$. They are 10 and 30.",sol(x+3*x,40,10))
W(r'A nurse mixes 750 mL of drink. It has 4 times as much water as juice. How much juice and how much water are needed?',r'$j+4j=750$; 150 mL of juice and 600 mL of water',sol(x+4*x,750,150) and 4*150==600)
W(r'Diophantus of Alexandria wrote about number problems long ago. Here is one like his: two numbers add up to 100 and their difference is 40. Find them.',r'$n+(n+40)=100$; 30 and 70',sol(x+x+40,100,30))
X(r'Twice a number, plus 9, is 41. Find the number.',r'16',sol(2*x+9,41,16))
X(r'Two consecutive whole numbers add up to 67. Find them.',r'33 and 34',sol(x+x+1,67,33))
X(r'A number and 4 times the number add up to 60. Find the number.',r'12',sol(x+4*x,60,12))

def fits(f,L): return all(f(i+1)==v for i,v in enumerate(L))
T('03-08',split=3)
R(r'Repeating pattern: divide the position by the size of the unit. Look at the remainder. \\ Add the same number $d$ each time: the $n$th term begins with $dn$.')
F(r'Find the $n$th term of $6,\;10,\;14,\;18,\ldots$ Then find the 30th term.',[
 (r'\blk\,n',r'The terms go up by the same number.'),
 (r'4(1)=4,\quad 6-4=\blk',r'Test $n=1$. The first term is 6.'),
 (r'4n+\blk',r'This is the $n$th term.'),
 (r'4(30)+2=\blk',r'Put $n=30$.')],['4','2','2','122'])
P(r'Draw the next three shapes.\par\vspace{6pt}\hspace*{1.9em}\begin{tikzpicture}[scale=.55]'+''.join({'c':r'\draw[thick] (%g,.3) circle (.3);','s':r'\draw[thick] (%g-.3,0) rectangle ++(.6,.6);','t':r'\draw[thick] (%g-.33,0)--++(.66,0)--++(-.33,.6)--cycle;'}[s]%i for i,s in enumerate('cstcst'))+r'\end{tikzpicture}',r'circle, square, triangle',[('cst'*4)[i] for i in (6,7,8)]==list('cst'))
P(r'Beads repeat red, blue, blue, green, green. What color is the 34th bead?',r'green',['red','blue','blue','green','green'][(34-1)%5]=='green')
P(r'Find the next two terms of $7,\;13,\;19,\;25,\ldots$',r'31, 37',fits(lambda n:6*n+1,[7,13,19,25,31,37]))
P(r'Find the next two terms of $60,\;52,\;44,\;36,\ldots$',r'28, 20',fits(lambda n:68-8*n,[60,52,44,36,28,20]))
P(r'Find the next two terms of $5,\;10,\;20,\;40,\ldots$',r'80, 160',fits(lambda n:5*2**(n-1),[5,10,20,40,80,160]))
P(r'Find the next two terms of $3,\;4,\;6,\;9,\;13,\ldots$',r'18, 24',[3+n*(n-1)//2 for n in range(1,8)]==[3,4,6,9,13,18,24])
P(r'The $n$th term is $6n-5$. Write the first three terms and the 20th term.',r'1, 7, 13; 115',[6*n-5 for n in (1,2,3,20)]==[1,7,13,115])
P(r'Find the $n$th term of $9,\;16,\;23,\;30,\ldots$',r'$7n+2$',fits(lambda n:7*n+2,[9,16,23,30]))
P(r'Find the $n$th term of $40,\;37,\;34,\;31,\ldots$ Then find the 12th term.',r'$43-3n$; 7',fits(lambda n:43-3*n,[40,37,34,31]) and 43-36==7)
P(r'The $n$th term is $5n+4$. Which term is 129?',r'the 25th term',sol(5*x+4,129,25))
M(r'For $3,\;8,\;13,\;18,\ldots$ Tim wrote the $n$th term as $n+5$. What went wrong? Write the correct $n$th term.',r'The terms go up by 5, so the rule begins with $5n$, not $n+5$. $5(1)=5$ and the first term is 3, so it is $5n-2$.',fits(lambda n:5*n-2,[3,8,13,18]) and 2+5!=8)
W(r'A theater has 18 seats in row 1, 21 in row 2 and 24 in row 3. The pattern goes on. Write the $n$th term. How many seats are in row 14?',r'$3n+15$; 57 seats',fits(lambda n:3*n+15,[18,21,24]) and 3*14+15==57)
W(r'One cell splits into 2 every 20 minutes. There are 3 cells at first. Then there are 6, then 12. How many cells are there after 2 hours?',r'192 cells (2 hours is 6 splits)',120//20==6 and 3*2**6==192)
X(r'Find the next two terms of $11,\;20,\;29,\;38,\ldots$',r'47, 56',fits(lambda n:9*n+2,[11,20,29,38,47,56]))
X(r'Find the $n$th term of $5,\;11,\;17,\;23,\ldots$',r'$6n-1$',fits(lambda n:6*n-1,[5,11,17,23]))
X(r'The $n$th term is $3n+8$. Find the 15th term.',r'53',3*15+8==53)

def rule(f,ex,q,a): return all(f(*(k if isinstance(k,tuple) else (k,)))==v for k,v in ex) and f(*(q if isinstance(q,tuple) else (q,)))==a
T('03-09',split=3)
R(r'Think of a rule that fits the first example. Test it on \textbf{every} other example. If it fails once, throw it away. Then use the rule that works.')
F(r'$3\to 8$, \; $5\to 14$, \; $9\to 26$. \; Find $12\to{?}$',[
 (r'3\times 3-\blk=8',r'Try ``multiply by 3, then subtract.\textquotedblright'),
 (r'5\times 3-1=\blk',r'Test the rule on the second example.'),
 (r'9\times 3-1=\blk',r'It works every time.'),
 (r'12\times 3-1=\blk',r'Use the rule.')],['1','14','26','35'])
P(r'$4\to 11$, $6\to 13$, $15\to 22$. Find $30\to{?}$',r'37',rule(lambda i:i+7,[(4,11),(6,13),(15,22)],30,37))
P(r'$3\to 12$, $5\to 20$, $9\to 36$. Find $11\to{?}$',r'44',rule(lambda i:4*i,[(3,12),(5,20),(9,36)],11,44))
P(r'$2\to 7$, $4\to 11$, $8\to 19$. Find $9\to{?}$',r'21',rule(lambda i:2*i+3,[(2,7),(4,11),(8,19)],9,21))
P(r'$8\to 2$, $14\to 5$, $22\to 9$. Find $40\to{?}$',r'18',rule(lambda i:Q(i,2)-2,[(8,2),(14,5),(22,9)],40,18))
P(r'$2\to 5$, $4\to 17$, $7\to 50$. Find $10\to{?}$',r'101',rule(lambda i:i*i+1,[(2,5),(4,17),(7,50)],10,101))
P(r'$(4,6)\to 24$, $(3,9)\to 27$. Find $(8,7)\to{?}$',r'56',rule(lambda i,j:i*j,[((4,6),24),((3,9),27)],(8,7),56))
P(r'$(2,3)\to 15$, $(4,1)\to 15$, $(5,2)\to 21$. Find $(6,3)\to{?}$',r'27',rule(lambda i,j:3*(i+j),[((2,3),15),((4,1),15),((5,2),21)],(6,3),27))
P(r'$(3,2)\to 8$, $(5,4)\to 24$, $(6,3)\to 21$. Find $(7,5)\to{?}$ \newline (Multiply first. Then what must you add?)',r'40 (multiply, then add the second number)',rule(lambda i,j:i*j+j,[((3,2),8),((5,4),24),((6,3),21)],(7,5),40))
P(r'The sign $\triangle$ means ``multiply the two numbers and subtract 4.\textquotedblright\ Find $6\,\triangle\,9$.',r'50',6*9-4==50)
P(r'A machine doubles a number and then adds 7. The answer is 31. What number went in?',r'12',sol(2*x+7,31,12))
M(r'$3\to 9$, \; $5\to 25$, \; $6\to 36$. Eva tried ``multiply by 3\textquotedblright\ on the first example. Eva says $8\to 24$. What went wrong? Write the correct answer.',r'Eva tested only one example. $5\times 3=15$, not 25. The rule is ``square the number\textquotedblright, so $8\to 64$.',rule(lambda i:i*i,[(3,9),(5,25),(6,36)],8,64) and 5*3!=25)
W(r'A scientist hangs weights on a spring. With 2 kg it is 14 cm long, with 3 kg it is 16 cm, and with 6 kg it is 22 cm. Find the rule. How long is it with 8 kg?',r'double, add 10; 26 cm',rule(lambda i:2*i+10,[(2,14),(3,16),(6,22)],8,26))
W(r'A cricket chirps more when it is warm. A table shows $10^\circ$C: 20 chirps, $15^\circ$C: 55 chirps, $20^\circ$C: 90 chirps. Find how much the count goes up for each degree. Then find it for $18^\circ$C.',r'7 for each degree; 76 chirps',rule(lambda i:20+7*(i-10),[(10,20),(15,55),(20,90)],18,76))
X(r'$2\to 9$, $5\to 18$, $6\to 21$. Find $10\to{?}$',r'33',rule(lambda i:3*i+3,[(2,9),(5,18),(6,21)],10,33))
X(r'$6\to 3$, $18\to 9$, $24\to 12$. Find $70\to{?}$',r'35',rule(lambda i:Q(i,2),[(6,3),(18,9),(24,12)],70,35))
X(r'$1\to 4$, $3\to 12$, $4\to 19$. Find $6\to{?}$',r'39',rule(lambda i:i*i+3,[(1,4),(3,12),(4,19)],6,39))

p_=lambda s: sp.symbols(s,positive=True)
def subj(lhs,rhs,v,ans):
    """the new formula, put back into the old one, makes it true"""
    return simplify(lhs.subs(v,ans)-rhs.subs(v,ans))==0
A_,B_,C_,H_,V_,P_,U_,L_,M_,D_,E_,G_,K_,W_=p_('A B C H V P U L M D E G K W')
y_=p_('y'); q_=p_('q')
T('03-10',split=3)
R(r'Work as if you were solving for the new subject. Treat every other letter like a number. Undo in reverse order (SADMEP).')
F(r'Make $t$ the subject of $s=5t+k$. \; Then find $t$ when $s=38$ and $k=3$.',[
 (r's-\blk=5t',r'Subtract $k$ from both sides.'),
 (r't=(s-k)\div\blk',r'Divide the whole of $s-k$.'),
 (r't=\dfrac{38-3}{5}=\blk',r'Put in the numbers.')],['$k$','5','7'])
P(r'Make $h$ the subject of $V=Ah$.',r'$h=\dfrac{V}{A}$',subj(V_,A_*H_,H_,V_/A_))
P(r'Make $d$ the subject of $C=\pi d$.',r'$d=\dfrac{C}{\pi}$',subj(C_,sp.pi*D_,D_,C_/sp.pi))
P(r'Make $x$ the subject of $y=6x+1$.',r'$x=\dfrac{y-1}{6}$',subj(y_,6*K_+1,K_,(y_-1)/6))
P(r'Make $a$ the subject of $p=3a-b$.',r'$a=\dfrac{p+b}{3}$',subj(P_,3*A_-B_,A_,(P_+B_)/3))
P(r'Make $b$ the subject of $A=\dfrac12bh$.',r'$b=\dfrac{2A}{h}$',subj(A_,B_*H_/2,B_,2*A_/H_))
P(r'Make $w$ the subject of $P=2(l+w)$. Then find $w$ when $P=46$ and $l=15$.',r'$w=\dfrac{P}{2}-l$; \; $w=8$',subj(P_,2*(L_+W_),W_,P_/2-L_) and Q(46,2)-15==8)
P(r'Make $v$ the subject of $E=\dfrac12mv^2$. \newline ($v$ is a speed.)',r'$v=\sqrt{\dfrac{2E}{m}}$',subj(E_,M_*V_**2/2,V_,sp.sqrt(2*E_/M_)))
P(r'Make $x$ the subject of $y=\sqrt{x-4}$.',r'$x=y^2+4$',subj(y_,sp.sqrt(K_-4),K_,y_**2+4))
P(r'Make $x$ the subject of $mx=k+nx$.',r'$x=\dfrac{k}{m-n}$',simplify((M_*x-K_-L_*x).subs(x,K_/(M_-L_)))==0)
P(r'Make $x$ the subject of $y=\dfrac{2x+5}{x-3}$.',r'$x=\dfrac{3y+5}{y-2}$',simplify(((2*x+5)/(x-3)).subs(x,(3*y+5)/(y-2))-y)==0)
M(r'Yusuf made $x$ the subject of $y=4x+8$ and wrote $x=\dfrac{y}{4}-8$. What went wrong? Write the correct answer.',r'Undo the 8 first, then divide the whole side by 4. $x=\dfrac{y-8}{4}$, or $\dfrac{y}{4}-2$.',subj(y_,4*K_+8,K_,(y_-8)/4) and same((y-8)/4,y/4-2))
W(r'Ohm\textquoteright s law is $V=IR$. $V$ is in volts, $I$ is in amps and $R$ is in ohms. Make $R$ the subject. A 12-volt battery gives 3 amps. Find $R$.',r'$R=\dfrac{V}{I}$; 4 ohms',subj(V_,A_*K_,K_,V_/A_) and Q(12,3)==4)
W(r'Density is $D=\dfrac{m}{V}$. Make $m$ the subject. Gold has a density of 19.3 grams per cm$^3$. Find the mass of 10 cm$^3$ of gold.',r'$m=DV$; 193 grams',subj(D_,M_/V_,M_,D_*V_) and Q('19.3')*10==193)
X(r'Make $r$ the subject of $d=rt$.',r'$r=\dfrac{d}{t}$',subj(D_,K_*A_,K_,D_/A_))
X(r'Make $x$ the subject of $y=5x-9$.',r'$x=\dfrac{y+9}{5}$',subj(y_,5*K_-9,K_,(y_+9)/5))
X(r'Make $c$ the subject of $p=a+b+c$.',r'$c=p-a-b$',same((a_+b_+c_).subs(c_,z-a_-b_),z))

T('03-11',split=3)
R(r'Solve an inequality like an equation. When you multiply or divide both sides by a \textbf{negative} number, turn the sign around. Open circle: $<$ or $>$. Closed circle: $\leq$ or $\geq$.')
F(r'Solve $9-4x\leq 21$.',[
 (r'-4x\leq\blk',r'Subtract 9 from both sides.'),
 (r'x\;\blk\;{-3}',r'Divide by $-4$. Turn the sign around.'),
 (r'9-4(0)=\blk\leq 21',r'Test 0. It is true.')],['12',r'$\geq$','9'])
P(r'Solve $x+6>8$. Draw the answer.'+nl(-3,6,.62),r'$x>2$; open circle at 2, arrow to the right',iq(x+6>8,I.open(2,oo)))
P(r'Solve $3x\leq -9$. Draw the answer.'+nl(-6,3,.62),r'$x\leq -3$; closed circle at $-3$, arrow to the left',iq(3*x<=-9,I(-oo,-3)))
P(r'Solve $5x-4\geq 21$.',r'$x\geq 5$',iq(5*x-4>=21,I(5,oo)))
P(r'Solve $-6x<18$.',r'$x>-3$',iq(-6*x<18,I.open(-3,oo)))
P(r'Solve $\dfrac{x}{-2}\geq 5$.',r'$x\leq -10$',iq(x/-2>=5,I(-oo,-10)))
P(r'Solve $10-3x>-2$.',r'$x<4$',iq(10-3*x>-2,I.open(-oo,4)))
P(r'Solve $4(x+1)\geq 6x-10$.',r'$x\leq 7$',iq(4*(x+1)>=6*x-10,I(-oo,7)))
P(r'Write the inequality. Then write it as an interval.\par\vspace{3pt}\hspace*{1.2em}\begin{tikzpicture}[font=\scriptsize,x=.56cm]\draw[semithick,<->,>=Stealth] (-4.6,0)--(4.6,0);\foreach \i in {-4,...,4}\draw[semithick] (\i,.1)--(\i,-.1) node[below]{$\i$};\draw[line width=2pt,-Stealth] (-1,.38)--(4.7,.38);\filldraw[draw=black,fill=black,thick] (-1,.38) circle[radius=2.7pt];\end{tikzpicture}',r'$x\geq -1$; $[-1,\infty)$','hand: closed circle at -1, arrow to the right')
P(r'List the whole numbers that make $2x+3<13$ true.',r'0, 1, 2, 3, 4',[i for i in range(50) if 2*i+3<13]==[0,1,2,3,4])
P(r'List the integers that make $-7<3x-1\leq 8$ true.',r'$-1$, 0, 1, 2, 3',[i for i in range(-50,50) if -7<3*i-1<=8]==[-1,0,1,2,3])
M(r'Ife solved $-2x>8$ and wrote $x>-4$. Test $x=0$ in $-2x>8$. What went wrong? Write the correct answer.',r'$-2(0)=0$ is not more than 8. Dividing by $-2$ turns the sign around: $x<-4$.',iq(-2*x>8,I.open(-oo,-4)) and not -2*0>8)
W(r'An elevator can carry at most 600 kg. The operator weighs 75 kg. Each box weighs 35 kg. Write an inequality. What is the greatest number of boxes?',r'$75+35b\leq 600$; 15 boxes',(600-75)//35==15 and iq(75+35*x<=600,I(-oo,15)))
W(r'A vaccine must stay at $2^\circ$C or more, and at $8^\circ$C or less. Write this as one inequality for the temperature $t$. Which of these are safe: \; $1.5$, \; $2$, \; $7.9$, \; $8.4$?',r'$2\leq t\leq 8$; $2$ and $7.9$ are safe',[i for i in (1.5,2,7.9,8.4) if 2<=i<=8]==[2,7.9])
X(r'Solve $x-9<-2$.',r'$x<7$',iq(x-9<-2,I.open(-oo,7)))
X(r'Solve $-5x\geq 30$.',r'$x\leq -6$',iq(-5*x>=30,I(-oo,-6)))
X(r'Solve $2x+7>1$.',r'$x>-3$',iq(2*x+7>1,I.open(-3,oo)))

# small fractions in the answer list; more line space for fractions inside running text
for t in TOPICS:
    if t['key'][:3]=='03-':
        for k in 'PMWX': t[k]=[(q.replace(r'\dfrac',r'\rule[-10pt]{0pt}{25pt}\dfrac') if k in 'MW' else q,a.replace(r'\dfrac',r'\frac'),h) for q,a,h in t[k]]
