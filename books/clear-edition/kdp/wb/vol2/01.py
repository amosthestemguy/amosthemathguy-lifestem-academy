from api import *
# ---- read the printed LaTeX and solve it, so the check uses the problem itself ----
import re
x,y=symbols('x y',real=True)
def rd(s):
    for u,v in ((r'\dfrac',r'\frac'),(r'\tfrac',r'\frac'),(r'\left',''),(r'\right',''),(r'\cdot','*'),('{,}',''),(r'\ell','l'),(r'\pi','p'),(r'\,',''),(r'\;',''),('{-','{ -')): s=s.replace(u,v)
    s=s.replace(' ',''); s=re.sub(r'\|([^|]*)\|',r'@(\1)',s)
    while re.search(r'\\frac\{[^{}]*\}\{[^{}]*\}',s): s=re.sub(r'\\frac\{([^{}]*)\}\{([^{}]*)\}',r'((\1)/(\2))',s)
    s=re.sub(r'\\sqrt\{([^{}]*)\}',r'#(\1)',s).replace('{','(').replace('}',')').replace('^','**')
    s=re.sub(r'(?<=[0-9a-zA-Z)])(?=[a-zA-Z(@#])','*',s).replace('@','Abs').replace('#','sqrt')
    return sp.sympify(s,locals={c:symbols(c,real=True) for c in 'abcdefghijklmnopqrstuvwxyzABCDEFGHIKLMNOPQRSTUVWXYZ'},rational=True)
def sols(eq,v='x'):
    l,r=map(rd,eq.split('=')); d=sp.simplify(l-r)
    if d==0: return 'all'
    return sorted(solve(l-r,symbols(v,real=True)))
def tx(v): return re.sub(r'- \\dfrac',r'-\\dfrac',sp.latex(sp.nsimplify(v)).replace(r'\frac',r'\dfrac'))
def sv(k,eq,*r,v='x',pre='',post='',ans=None):
    """k = P or X; r = my own solutions, worked by hand; they must match what the printed equation gives"""
    g=sols(eq,v); want='all' if r==('all',) else sorted(map(sp.nsimplify,r))
    a=ans or ('all real numbers' if g=='all' else ' or '.join(f'${v}={tx(u)}$' for u in g) or 'no solution')
    if k is X: pre='Solve '; post='.'
    k(f'{pre}${eq}${post}',a,g==want)
def fm(k,eq,v,ans,note=''):
    g=sols(eq,v); k(f'Solve ${eq}$ for ${v}$.{note}',f'${v}={ans}$',len(g)==1 and simplify(g[0]-rd(ans))==0)

T('01-001',split=3)
R(r'Get the variable alone. Do the inverse to \textbf{both sides}. Then check the answer in the original equation.')
F(r'Solve: \; $x+17=9$', [
 (r'x+17-\blk=9-\blk', r'Undo $+17$ on both sides.'),
 (r'x=\blk', r'Work out the right side.'),
 (r'\blk+17=9', r'Check: put your answer in place of $x$.')], ['17','17','$-8$','$-8$'])
sv(P,r'x+15=6',-9)
sv(P,r'y-7=-12',-5,v='y')
sv(P,r'-20=n+4',-24,v='n')
sv(P,r'x+\dfrac{1}{4}=\dfrac{5}{8}',Q(3,8))
sv(P,r'6n=-54',-9,v='n')
sv(P,r'84=-7k',-12,v='k')
sv(P,r'\dfrac{m}{4}=-13',-52,v='m')
sv(P,r'-x=23',-23)
sv(P,r'\dfrac{3}{5}x=-\dfrac{9}{10}',Q(-3,2))
P(r'If $\dfrac{x}{5}=-4$, find the value of $x+30$.', r'10', sols(r'\dfrac{x}{5}=-4')[0]+30==10)
M(r'Ravi solved $\dfrac{n}{-6}=12$ like this: \; $12\div(-6)=-2$, so $n=-2$. What went wrong? Write the correct answer.', r'$n$ is divided by $-6$, so multiply both sides by $-6$. Ravi divided. $n=-72$', sols(r'\dfrac{n}{-6}=12','n')==[-72])
W(r'A freezer warms up by $14\degree$C in a power cut. It is now $-4\degree$C. Write an equation. What was the temperature before the power cut?', r'$t+14=-4$; $-18\degree$C', sols('t+14=-4','t')==[-18])
W(r'A runner covers 0.25 mile on each lap of a track. Write an equation. How many laps make 3 miles?', r'$0.25n=3$; 12 laps', sols('0.25n=3','n')==[12])
sv(X,r'x-19=-6',13)
sv(X,r'-8n=56',-7,v='n')
sv(X,r'\dfrac{3}{4}x=-15',-20)

T('01-002',split=3)
R(r'To solve $ax+b=c$, use SADMEP. First undo the addition or subtraction. Then undo the multiplication or division.')
F(r'Solve: \; $11-4x=35$', [
 (r'11-\blk-4x=35-\blk', r'Undo the 11 on both sides.'),
 (r'-4x=\blk', r'The minus sign stays with $4x$.'),
 (r'x=\blk', r'Divide both sides by $-4$.'),
 (r'11-4(\blk)=35', r'Check your answer.')], ['11','11','24','$-6$','$-6$'])
sv(P,r'3x+5=26',7)
sv(P,r'4x-9=-33',-6)
sv(P,r'8x+3=15',Q(3,2))
sv(P,r'0.3x-1.2=2.4',12)
sv(P,r'-5x+2=37',-7)
sv(P,r'14-3n=-4',6,v='n')
sv(P,r'\dfrac{x}{6}+4=1',-18)
sv(P,r'5=\dfrac{n}{-2}-3',-16,v='n')
sv(P,r'\dfrac{5x-1}{3}=8',5)
sv(P,r'\dfrac{9-x}{4}=6',-15)
M(r'Mei solved $\dfrac{x}{3}+5=11$ like this: \; $x+5=33$, so $x=28$. What went wrong? Write the correct answer.', r'Mei multiplied $\frac{x}{3}$ and 11 by 3, but not the 5. Subtract 5 first: $\frac{x}{3}=6$, so $x=18$.', sols(r'\dfrac{x}{3}+5=11')==[18])
W(r'A plumber charges \$65 to visit and \$48 for each hour of work. A bill is \$233. Write an equation. How many hours did the plumber work?', r'$48h+65=233$; 3.5 hours', sols('48h+65=233','h')==[Q(7,2)])
W(r'A diver is at $-30$ meters. The diver rises 6 meters every minute. Write an equation. After how many minutes is the diver at $-12$ meters?', r'$-30+6t=-12$; 3 minutes', sols('-30+6t=-12','t')==[3])
sv(X,r'7x+4=-24',-4)
sv(X,r'10-3x=31',-7)
sv(X,r'\dfrac{x+7}{2}=9',11)

T('01-003',split=3)
R(r'\textbf{1.} Distribute. \textbf{2.} Combine like terms on each side. \textbf{3.} Put the variables on one side and the constants on the other. \textbf{4.} Divide by the coefficient.')
F(r'Solve: \; $4(x-3)=x+9$', [
 (r'4x-\blk=x+9', r'Distribute the 4 to both terms.'),
 (r'\blk x-12=9', r'Subtract $x$ from both sides.'),
 (r'3x=\blk', r'Add 12 to both sides.'),
 (r'x=\blk', r'Divide by 3.')], ['12','3','21','7'])
sv(P,r'7x-3=4x+18',7)
sv(P,r'2x+9=6x-7',4)
sv(P,r'3-5x=2x-25',4)
sv(P,r'5(x+2)=35',5)
sv(P,r'3(3x-2)=7x+10',8)
sv(P,r'6x-(x-4)=29',5)
sv(P,r'4(x-1)-3(x+2)=8-x',9)
sv(P,r'5(x+2)=5x+6')
sv(P,r'7x-(2x-8)=5x+8','all')
P(r'For what value of $k$ is every real number a solution of $4(x+k)=4x+24$?', r'$k=6$', sols('4k=24','k')==[6] and sols('4(x+6)=4x+24')=='all')
M(r'Omar solved $9-3(x-2)=6$ like this: \; $9-3x-6=6$, so $3-3x=6$ and $x=-1$. What went wrong? Write the correct answer.', r'$-3$ times $-2$ is $+6$, not $-6$. So $15-3x=6$ and $x=3$.', sols('9-3(x-2)=6')==[3])
W(r'Gym A costs \$25 to join and \$30 each month. Gym B costs \$70 to join and \$21 each month. Write an equation. After how many months is the total cost the same?', r'$25+30m=70+21m$; 5 months', sols('25+30m=70+21m','m')==[5])
W(r'Tank A holds 180 liters and loses 6 liters every minute. Tank B holds 60 liters and gains 4 liters every minute. When do the tanks hold the same amount?', r'$180-6t=60+4t$; after 12 minutes', sols('180-6t=60+4t','t')==[12])
sv(X,r'8x-5=3x+20',5)
sv(X,r'2(x+7)=5x-1',5)
sv(X,r'6x-1=3(2x+4)')

T('01-004',split=3)
R(r'Multiply \textbf{every term} on both sides by the LCD. The fractions disappear. Then solve. Keep a top with two terms in parentheses.')
F(r'Solve: \; $\dfrac{x+1}{2}-\dfrac{x-2}{5}=3$', [
 (r'\text{LCD}=\blk', r'Find the LCM of 2 and 5.'),
 (r'5(x+1)-\blk(x-2)=\blk', r'Multiply every term by the LCD.'),
 (r'5x+5-2x+\blk=30', r'$-2$ times $-2$'),
 (r'3x+9=30', r'Combine like terms.'),
 (r'x=\blk', r'Subtract 9. Divide by 3.')], ['10','2','30','4','7'])
sv(P,r'\dfrac{x}{3}+\dfrac{x}{6}=4',8)
sv(P,r'\dfrac{x}{10}+\dfrac{2}{5}=1',6)
sv(P,r'\dfrac{x}{6}=\dfrac{10}{12}',5)
sv(P,r'\dfrac{3}{4}x-2=7',12)
sv(P,r'\dfrac{5}{6}x-\dfrac{1}{3}=\dfrac{1}{2}',1)
sv(P,r'\dfrac{x}{3}-\dfrac{x}{5}=2',15)
sv(P,r'\dfrac{3x}{4}-5=\dfrac{x}{3}',12)
sv(P,r'\dfrac{x+2}{3}+\dfrac{x-1}{6}=4',7)
sv(P,r'\dfrac{x+7}{4}-\dfrac{x-1}{8}=3',9)
sv(P,r'\dfrac{x+5}{2}=\dfrac{2x-1}{3}',17)
M(r'Lucia solved $\dfrac{x}{2}+\dfrac{x}{6}=8$ like this: \; $3x+x=8$, so $x=2$. What went wrong? Write the correct answer.', r'The 8 must be multiplied by 6 too. $3x+x=48$, so $x=12$.', sols(r'\dfrac{x}{2}+\dfrac{x}{6}=8')==[12])
W(r'The Rhind Papyrus was copied in Egypt about 3,500 years ago. One problem says: a quantity and its quarter, added together, make 15. Write an equation and find the quantity.', r'$x+\dfrac{x}{4}=15$; $x=12$', sols(r'x+\dfrac{x}{4}=15')==[12])
W(r'A hiker walks $\dfrac{1}{3}$ of a trail before lunch and $\dfrac{2}{5}$ of it after lunch. That is 11 miles in all. Write an equation. How long is the trail?', r'$\dfrac{1}{3}x+\dfrac{2}{5}x=11$; 15 miles', sols(r'\dfrac{1}{3}x+\dfrac{2}{5}x=11')==[15])
sv(X,r'\dfrac{x}{4}+\dfrac{x}{6}=5',12)
sv(X,r'\dfrac{2}{5}x-1=3',10)
sv(X,r'\dfrac{x+1}{4}=\dfrac{x-3}{2}',7)

T('01-005',split=3)
R(r'Solve for a letter with the same steps as with numbers. Treat every other letter as a number. Undo the operations in SADMEP order.')
F(r'Solve $P=2a+b$ for $a$. \; Then find $a$ when $P=31$ and $b=9$.', [
 (r'P-\blk=2a', r'Subtract the term without $a$.'),
 (r'a=\dfrac{P-b}{\blk}\rule[-17pt]{0pt}{42pt}', r'Divide the \textbf{whole} side.'),
 (r'a=\dfrac{31-\blk}{2}=\blk\rule[-17pt]{0pt}{42pt}', r'Put in the numbers.')], ['$b$','2','9','11'])
fm(P,r'F=ma','a',r'\dfrac{F}{m}')
fm(P,r'V=\pi r^2h','h',r'\dfrac{V}{\pi r^2}')
fm(P,r'E=\dfrac{1}{4}cd','d',r'\dfrac{4E}{c}')
fm(P,r'C=5n+f','n',r'\dfrac{C-f}{5}')
fm(P,r'7x-2y=14','y',r'\dfrac{7}{2}x-7')
fm(P,r'T=\dfrac{2}{3}s-10','s',r'\dfrac{3}{2}(T+10)')
fm(P,r'M=\dfrac{1}{3}g(p+q)','g',r'\dfrac{3M}{p+q}')
fm(P,r'px-q=rx+s','x',r'\dfrac{q+s}{p-r}',r' \; ($p\neq r$)')
P(r'Use $E=mgh$. Find $h$ when $E=294$, $m=5$, and $g=9.8$.', r'$h=6$', sols('294=5*9.8h','h')==[6])
P(r'Use $I=Prt$. Find $t$ in years when $I=\$96$, $P=\$800$, and $r=4\%$.', r'$t=3$ years', sols('96=800*0.04t','t')==[3])
M(r'Kofi solved $y=4x+20$ for $x$ and wrote $x=\dfrac{y}{4}-20$. What went wrong? Write the correct answer.', r'The 20 must be divided by 4 too. $x=\dfrac{y-20}{4}=\dfrac{y}{4}-5$', simplify(sols('y=4x+20')[0]-(y/4-5))==0)
W(r'Density is mass divided by volume: $D=\dfrac{m}{V}$. Aluminum has a density of 2.7 g/cm$^3$. Solve for $m$. Then find the mass of 50 cm$^3$ of aluminum.', r'$m=DV$; 135 g', sols('2.7=\\frac{m}{50}','m')==[135])
W(r'Ohm\textquotesingle s law is $V=IR$: volts equal amps times ohms. Solve for $R$. A lamp uses 0.5 amp at 120 volts. Find $R$.', r'$R=\dfrac{V}{I}$; 240 ohms', sols('120=0.5R','R')==[240])
fm(X,r'W=Fd','d',r'\dfrac{W}{F}')
fm(X,r'4x+5y=20','y',r'-\dfrac{4}{5}x+4')
fm(X,r'A=\dfrac{1}{2}pn','p',r'\dfrac{2A}{n}')

T('01-006',split=3)
R(r'First get $|X|$ alone, so that $|X|=a$. If $a>0$, solve $X=a$ and $X=-a$. If $a=0$, solve $X=0$. If $a<0$, there is no solution.')
F(r'Solve: \; $2|x-3|+1=9$', [
 (r'2|x-3|=\blk', r'Subtract 1 from both sides.'),
 (r'|x-3|=\blk', r'Divide by 2. Now $|x-3|$ is alone.'),
 (r'x-3=4 \;\text{ or }\; x-3=\blk', r'Write two equations.'),
 (r'x=\blk \;\text{ or }\; x=\blk', r'Add 3.')], ['8','4','$-4$','7','$-1$'])
sv(P,r'|x|=15',15,-15)
sv(P,r'|x-3|=8',11,-5)
sv(P,r'|x+6|=0',-6)
sv(P,r'|x-9|=-4')
sv(P,r'|2x+3|=13',5,-8)
sv(P,r'|x|+7=12',5,-5)
sv(P,r'3|x-2|-4=11',7,-3)
sv(P,r'8-|x+1|=9')
sv(P,r'|2x-1|=|x+7|',8,-2)
sv(P,r'|x+2|=|x-8|',3)
M(r'Ingrid solved $|x-5|=3$ like this: \; $x-5=3$, so $x=8$. What went wrong? Write the correct answer.', r'There are two numbers 3 units from 5. Ingrid left out $x-5=-3$. $x=8$ or $x=2$', sols('|x-5|=3')==[2,8])
W(r'A bolt must be 12 mm wide. The limits are given by $|w-12|=0.04$. Find the smallest width and the largest width.', r'11.96 mm and 12.04 mm', sols('|w-12|=0.04','w')==[Q(1196,100),Q(1204,100)])
W(r'A jar holds exactly 400 beans. A guess $g$ was wrong by 35 beans. Write an absolute value equation for $g$. Find both values of $g$.', r'$|g-400|=35$; $g=435$ or $g=365$', sols('|g-400|=35','g')==[365,435])
sv(X,r'|x-4|=6',10,-2)
sv(X,r'5|x|-3=17',4,-4)
sv(X,r'|x+2|+8=5')

T('01-007',split=3)
R(r'Direct: $y=kx$, so $k=\frac{y}{x}$. \; Inverse: $y=\frac{k}{x}$, so $k=xy$. \; Find $k$ from the given pair, write the equation, then use it.')
F(r'$y$ varies inversely with $x$. $y=14$ when $x=3$. Find $y$ when $x=7$.', [
 (r'k=xy=3(\blk)=\blk', r'Inverse: multiply the pair to find $k$.'),
 (r'y=\dfrac{\blk}{x}\rule[-17pt]{0pt}{42pt}', r'Write the equation.'),
 (r'y=\dfrac{42}{\blk}=\blk\rule[-17pt]{0pt}{42pt}', r'Put in $x=7$.')], ['14','42','42','7','6'])
def dv(p,q,r,k=1): return Q(q)/Q(p)**k*Q(r)**k
P(r'Direct or inverse variation?\\[2pt]\hspace*{1.9em}(a) $y=\dfrac{8}{x}$ \quad (b) $y=\dfrac{x}{6}$ \quad (c) $xy=45$', r'(a) inverse; (b) direct; (c) inverse', all(simplify(f)==g for f,g in((x*(8/x),8),((x/6)/x,Q(1,6)),(x*(45/x),45))))
P(r'$y$ varies directly with $x$. $y=32$ when $x=4$. Find $k$.', r'$k=8$', Q(32,4)==8)
P(r'$y$ varies directly with $x$. $y=24$ when $x=6$. Find $y$ when $x=11$.', r'$y=44$', dv(6,24,11)==44)
P(r'$y$ varies directly with $x$. $y=12.5$ when $x=5$. Find $x$ when $y=20$.', r'$x=8$', 20/(12.5/5)==8)
P(r'Does $y$ vary directly with $x$? \; $(3,12)$, $(5,20)$, $(8,30)$', r'no; $\frac{12}{3}=4$ and $\frac{20}{5}=4$, but $\frac{30}{8}=3.75$', Q(12,3)==Q(20,5)==4 and 30/8==3.75)
P(r'$y$ varies inversely with $x$. $y=9$ when $x=8$. Find $y$ when $x=12$.', r'$y=6$', Q(8*9,12)==6)
P(r'$y$ varies inversely with $x$. $y=5$ when $x=14$. Find $x$ when $y=2$.', r'$x=35$', Q(14*5,2)==35)
P(r'Eight painters finish a job in 6 days. How long do 3 painters take at the same speed of work?', r'16 days', Q(8*6,3)==16)
P(r'$y$ varies directly with the square of $x$. $y=45$ when $x=3$. Find $y$ when $x=4$.', r'$y=80$', dv(3,45,4,2)==80)
P(r'$y$ varies directly with the square of $x$. $y=28$ when $x=2$. Find the positive value of $x$ when $y=175$.', r'$x=5$', dv(2,28,5,2)==175)
M(r'$y$ varies directly with the square of $x$. $y=12$ when $x=2$. Priya wrote $k=6$, so $y=30$ when $x=5$. What went wrong? Write the correct answer.', r'Priya used $y=kx$. Use $y=kx^2$: $12=4k$, so $k=3$ and $y=3(5)^2=75$.', dv(2,12,5,2)==75)
W(r'Hooke\textquotesingle s law: the stretch of a spring varies directly with the force on it. A force of 8 N stretches a spring 5 cm. How far does a force of 20 N stretch it?', r'12.5 cm', dv(8,5,20)==Q(25,2))
W(r'Boyle\textquotesingle s law: at a steady temperature, the volume of a gas varies inversely with its pressure. A balloon holds 6 liters at 100 kPa. Find its volume at 150 kPa.', r'4 liters', Q(6*100,150)==4)
X(r'$y$ varies directly with $x$. $y=21$ when $x=3$. Find $y$ when $x=8$.', r'$y=56$', dv(3,21,8)==56)
X(r'$y$ varies inversely with $x$. $y=6$ when $x=9$. Find $y$ when $x=2$.', r'$y=27$', Q(54,2)==27)
X(r'Direct or inverse variation: $xy=16$?', r'inverse', simplify(x*(16/x))==16)

T('01-008',split=3)
R(r'$d=rt \quad r=\frac{d}{t} \quad t=\frac{d}{r}$. \; The units must match. \; Opposite or toward each other: \textbf{add} the distances. \; Catching up: the distances are \textbf{equal}.')
F(r'A truck leaves at 40 mph. One hour later a car leaves the same place at 50 mph on the same road. How long does the car take to catch the truck?', [
 (r'50t=40(t+\blk)', r'$t$ is the car\textquotesingle s time. The truck has 1 more hour.'),
 (r'50t=40t+\blk', r'Distribute.'),
 (r'\blk t=40', r'Subtract $40t$.'),
 (r't=\blk\text{ hours}', r'Divide.')], ['1','40','10','4'])
P(r'Find $d$ when $r=52$ mph and $t=3.5$ hours.', r'182 miles', 52*3.5==182)
P(r'Find $r$ when $d=280$ km and $t=3.5$ hours.', r'80 km/h', 280/3.5==80)
P(r'A train travels 72 mph for 25 minutes. How far does it go?', r'30 miles', 72*Q(25,60)==30)
P(r'A driver goes 3 hours at 62 mph, then 1 hour at 50 mph. Find the average speed.', r'59 mph', Q(3*62+50,4)==59)
P(r'Two buses leave the same place in opposite directions at 48 mph and 52 mph. When are they 250 miles apart?', r'after 2.5 hours', sols('48t+52t=250','t')==[Q(5,2)])
P(r'Two cyclists are 45 miles apart. They ride toward each other at 14 mph and 16 mph. When do they meet?', r'after 1.5 hours', sols('14t+16t=45','t')==[Q(3,2)])
P(r'Noah walks at 3 mph. Two hours later, Aisha bikes after Noah at 15 mph. How long does Aisha take to catch Noah?', r'0.5 hour (30 minutes)', sols('15t=3(t+2)','t')==[Q(1,2)])
P(r'A boat goes 16 mph in still water. The current is 4 mph. How long does it take to go 60 miles upstream and come back?', r'8 hours', Q(60,12)+Q(60,20)==8)
P(r'A boat goes 40 miles downstream in 2 hours. It returns upstream in 2.5 hours. Find the speed of the boat in still water and of the current.', r'boat 18 mph, current 2 mph', solve([x+y-Q(40,2),x-y-40/Q(5,2)],[x,y])=={x:18,y:2})
P(r'A plane flies 1,100 miles with a 25 mph wind. In the same time it flies 1,000 miles against the wind. Find its speed in still air.', r'525 mph', sols(r'\dfrac{1100}{p+25}=\dfrac{1000}{p-25}','p')==[525])
M(r'Elena drives 90 miles at 45 mph and comes back at 30 mph. Elena says the average speed is $\dfrac{45+30}{2}=37.5$ mph. What went wrong? Write the correct answer.', r'The two times are not equal. Use total distance divided by total time: $\dfrac{180}{2+3}=36$ mph.', 180/(Q(90,45)+Q(90,30))==36)
W(r'A ship sends a sound straight down. The echo comes back after 4 seconds. Sound travels about 1,500 meters per second in sea water. How deep is the water? (The sound goes down and back up.)', r'about 3,000 m', Q(1500*4,2)==3000)
W(r'Storm chasers see a storm 60 miles away. It moves toward them at 35 mph. They drive toward it at 45 mph. When do they reach the storm?', r'after 0.75 hour (45 minutes)', sols('35t+45t=60','t')==[Q(3,4)] and Q(3,4)*60==45)
X(r'Find $t$ when $d=195$ miles and $r=65$ mph.', r'3 hours', Q(195,65)==3)
X(r'A car travels 48 mph for 45 minutes. How far does it go?', r'36 miles', 48*Q(45,60)==36)
X(r'Two cars drive apart at 40 mph and 50 mph. When are they 270 miles apart?', r'after 3 hours', sols('40t+50t=270','t')==[3])
