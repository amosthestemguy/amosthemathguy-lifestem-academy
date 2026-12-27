from api import *

# pictures and small helpers for this chapter
D = Q  # D('0.35') is an exact decimal
def fig(s): return r'\par\vspace{7pt}' + s + r'\par'
def tz(s, o=''): return r'\begin{tikzpicture}[font=\small,baseline=(current bounding box.center)%s]' % (',' + o if o else '') + s + r'\end{tikzpicture}'
def parts(n, k, top='', bot='', txt='', w=.62, h=.7):
    """bar of n equal parts, the first k shaded"""
    s = ''.join(r'\draw[thick,fill=%s] (%.3f,0) rectangle ++(%.3f,%.2f) node[midway]{%s};' % ('black!22' if i < k else 'white', i * w, w, h, txt) for i in range(n))
    if top: s += r'\draw[decorate,decoration={brace,amplitude=5pt}] (0,%.2f)--(%.3f,%.2f) node[midway,above=5pt]{%s};' % (h + .08, n * w, h + .08, top)
    if bot: s += r'\node[below] at (%.3f,-.02) {%s};' % (n * w / 2, bot)
    return tz(s)
def db(n, top, marks, low, W=4.7):
    """two number lines, one over the other; marks = [(place, upper label, lower label)]"""
    s = ''.join(r'\draw[black!50,densely dotted] (%.3f,0)--(%.3f,-1);\draw[thick] (%.3f,.1)--(%.3f,-.1) (%.3f,-.9)--(%.3f,-1.1);\node[above] at (%.3f,.1) {%s};\node[below] at (%.3f,-1.1) {%s};' % ((p * W / n,) * 7 + (a, p * W / n, b)) for p, a, b in marks)
    return tz(s + r'\draw[very thick] (0,0)--(%.2f,0) (0,-1)--(%.2f,-1);\node[left] at (-.1,0) {%s};\node[left] at (-.1,-1) {%s};' % (W, W, top, low))
def paper(w, h, extra='', s=1, o=''):
    """squared paper, w by h squares of s cm"""
    return tz(r'\draw[black!45,thin] (0,0) grid[step=1] (%s,%s);' % (w, h) + extra, f'x={s}cm,y={s}cm' + o)

T('08-01')
R(r'Keep the order of the words. Use the same unit. Then divide both parts by the same number.')
F(r'A class has 16 boys and 24 girls. Write boys to girls in simplest form.', [
 (r'16:\blk', 'Boys come first.'),
 (r'16\div 8=\blk', 'Divide both parts by 8.'),
 (r'24\div 8=\blk', ''),
 (r'16:24=\blk:\blk', 'Write the ratio.')], ['24', '2', '3', '2', '3'])
P(r'Write the ratio of grey dots to white dots.' + fig(r'\cnt{5}{7}{black!35}\par\vspace{5pt}\cnt{2}{7}{white}'), r'$5:2$', 'hand: count of dots, 5 grey and 2 white')
P(r'Shade some boxes so that shaded to white is $1:3$.' + fig(parts(8, 0, w=.8)), '2 boxes shaded, 6 white', Q(2, 8 - 2) == Q(1, 3))
P(r'Simplify $14:35$.', r'$2:5$', Q(14, 35) == Q(2, 5))
P(r'Simplify $36:27$.', r'$4:3$', Q(36, 27) == Q(4, 3))
P(r'Simplify 30 cm : 1 m.', r'$3:10$', Q(30, 100) == Q(3, 10))
P(r'\lineskiplimit=2pt\lineskip=5pt Simplify $\dfrac{1}{4}:\dfrac{2}{3}$. Multiply both by 12.', r'$3:8$', Q(1, 4) / Q(2, 3) == Q(3, 8) and Q(1, 4) * 12 == 3)
P(r'Find the missing number:\par\vspace{8pt}$4:5=12:\blk$', '15', Q(4, 5) == Q(12, 15))
P(r'Big to small beads is $3:7$. What fraction of the beads are big?' + fig(parts(10, 3, 'all the beads', 'grey is big')), r'$\frac{3}{10}$', Q(3, 3 + 7) == Q(3, 10))
M(r'\lineskiplimit=2pt\lineskip=5pt Boys to girls is $3:5$. Dele says, ``$\dfrac{3}{5}$ of the class are boys.\kern1pt\textquotedblright\ What went wrong? Write the correct fraction.', r'There are $3+5=8$ parts in all. $\frac{3}{8}$ are boys.', Q(3, 3 + 5) == Q(3, 8))
W(r'Cement to sand is $1:4$. A builder has 12 buckets of sand. How many buckets of cement?', '3 buckets', Q(12, 4) == 3)
W(r'A drink for a child with a running stomach has 6 level teaspoons of sugar and $\frac{1}{2}$ level teaspoon of salt in 1 liter of clean water. Write sugar to salt in whole numbers.', r'$12:1$', Q(6) / Q(1, 2) == 12)
X(r'Simplify $20:50$.', r'$2:5$', Q(20, 50) == Q(2, 5))
X(r'Find the missing number: $2:3=14:\,?$', '21', Q(2, 3) == Q(14, 21))
X(r'Simplify 500 g : 2 kg.', r'$1:4$', Q(500, 2000) == Q(1, 4))

T('08-02')
R(r'Add the parts. Divide to find \textbf{1 part}. Multiply to find each share.')
F(r'Share 42 in the ratio $2:5$.', [
 (r'2+5=\blk', 'Add the parts.'),
 (r'42\div\blk=\blk', 'Find 1 part.'),
 (r'2\times\blk=\blk', 'First share'),
 (r'5\times\blk=\blk', 'Second share. Check: the shares add to 42.')], ['7', '7', '6', '6', '12', '6', '30'])
P(r'Share 28 in the ratio $3:1$. Write a number in each box.' + fig(parts(4, 3, '28', w=1.6)), '21 and 7 (each box is 7)', 28 * Q(3, 4) == 21 and 28 * Q(1, 4) == 7)
P(r'Share 20 in the ratio $1:4$. Shade the first share.' + fig(parts(5, 0, '20', w=1.25)), '4 and 16 (1 box shaded)', 20 * Q(1, 5) == 4 and 20 * Q(4, 5) == 16)
P(r'Share \naira 900 in the ratio $4:5$.', r'\naira 400 and \naira 500', 900 * Q(4, 9) == 400 and 900 * Q(5, 9) == 500)
P(r'Share 64 kg in the ratio $3:5$.', '24 kg and 40 kg', 64 * Q(3, 8) == 24 and 64 * Q(5, 8) == 40)
P(r'Share \naira 12,000 in the ratio $1:2:3$.', r'\naira 2,000, \naira 4,000 and \naira 6,000', [12000 * Q(k, 6) for k in (1, 2, 3)] == [2000, 4000, 6000])
P(r'Beans are shared in the ratio $3:4$. The smaller share is 21. Find the larger share.' + fig(parts(3, 3, '21', w=.95) + r'\par\vspace{5pt}' + parts(4, 0, '', '?', w=.95)), '28', Q(21, 3) * 4 == 28)
P(r'Increase 50 in the ratio $6:5$.', '60', 50 * Q(6, 5) == 60)
P(r'Decrease 48 in the ratio $3:4$.', '36', 48 * Q(3, 4) == 36)
M(r'Share 30 in the ratio $2:3$. Lola wrote $30\div 2=15$ and $30\div 3=10$. What went wrong? Write the correct shares.', r'Add the parts first: $2+3=5$ and $30\div 5=6$. The shares are 12 and 18.', 30 * Q(2, 5) == 12 and 30 * Q(3, 5) == 18 and 15 + 10 != 30)
W(r'One kind of brass is copper and zinc in the ratio $7:3$. How much copper is in 50 kg of this brass?', '35 kg', 50 * Q(7, 10) == 35)
W(r'Ada works 3 days. Obi works 5 days. They share \naira 40,000 in the ratio of their days. How much does each get?', r'Ada \naira 15,000, Obi \naira 25,000', 40000 * Q(3, 8) == 15000 and 40000 * Q(5, 8) == 25000)
X(r'Share 18 in the ratio $1:2$.', '6 and 12', 18 * Q(1, 3) == 6 and 18 * Q(2, 3) == 12)
X(r'Share 40 in the ratio $3:5$.', '15 and 25', 40 * Q(3, 8) == 15 and 40 * Q(5, 8) == 25)
X(r'Share 27 oranges in the ratio $4:5$.', '12 and 15', 27 * Q(4, 9) == 12 and 27 * Q(5, 9) == 15)

T('08-03')
R(r'Divide to find the amount for \textbf{1}. Then multiply by how many you want.')
F(r'4 cups cost \naira 1,200. What do 7 cups cost?', [
 (r'1{,}200\div 4=\blk', 'Find 1 cup first.'),
 (r'7\times\blk=\blk', 'Then find 7 cups.'),
 (r'2{,}100\div 7=\blk', 'Check: this is the price of 1 cup.')], ['300', '300', '2,100', '300'])
P(r'Fill in the missing numbers.' + fig(db(7, 'oranges', [(0, 0, 0), (1, 1, '?'), (3, 3, 240), (7, 7, '?')], r'\naira')), r'1 orange: \naira 80. 7 oranges: \naira 560', Q(240, 3) == 80 and 7 * 80 == 560)
P(r'Fill in the missing numbers.' + fig(db(9, ' liters', [(0, 0, 0), (1, 1, '?'), (4, 4, 48), (9, 9, '?')], 'km')), '1 liter: 12 km. 9 liters: 108 km', Q(48, 4) == 12 and 9 * 12 == 108)
P(r'6 eggs cost \naira 900. What do 10 eggs cost?', r'\naira 1,500', Q(900, 6) * 10 == 1500)
P(r'A car goes 84 km on 7 liters. How far does it go on 12 liters?', '144 km', Q(84, 7) * 12 == 144)
P(r'A machine packs 90 boxes in 5 minutes. How many does it pack in 8 minutes?', '144 boxes', Q(90, 5) * 8 == 144)
P(r'Bisi earns \naira 18,000 for 4 days. How much does Bisi earn for 7 days?', r'\naira 31,500', Q(18000, 4) * 7 == 31500)
P(r'5 pens cost \naira 600. How many pens can you buy with \naira 1,560?', '13 pens', Q(1560) / Q(600, 5) == 13)
P(r'Soup for 5 people uses 300 g of beans. How much is needed for 8 people?', '480 g', Q(300, 5) * 8 == 480)
M(r'3 pens cost \naira 360. What do 5 pens cost? Femi says, ``2 more pens, so add 2. It is \naira 362.\kern1pt\textquotedblright\ What went wrong? Write the correct answer.', r'Each pen costs $360\div 3=120$ naira. 5 pens cost \naira 600.', Q(360, 3) * 5 == 600)
W(r'A nurse counts 20 heartbeats in 15 seconds. How many is that in 60 seconds?', '80 heartbeats', Q(20, 15) * 60 == 80)
W(r'3 m of roof sheet costs \naira 7,500. What does 8 m cost?', r'\naira 20,000', Q(7500, 3) * 8 == 20000)
X(r'2 pens cost \naira 300. What do 5 pens cost?', r'\naira 750', Q(300, 2) * 5 == 750)
X(r'4 kg of salt costs \naira 1,000. Find the cost of 1 kg.', r'\naira 250', Q(1000, 4) == 250)
X(r'6 books make a pile 12 cm high. How high are 9 books?', '18 cm', Q(12, 6) * 9 == 18)

T('08-04')
R(r'More workers, less time. \textbf{Multiply} to find the whole job. Then \textbf{divide}.')
F(r'5 men dig a pit in 12 days. How long do 6 men take?', [
 (r'5\times 12=\blk', 'The whole job in worker-days'),
 (r'\blk\div 6=\blk', 'Share it by 6 men.'),
 (r'\blk<12', 'Check: more men take fewer days.')], ['60', '60', '10', '10'])
P(r'Each square is 1 worker for 1 day. How many days do 4 workers take?' + fig(paper(8, 3, r'\node[left] at (0,1.5) {3 workers};\node[below] at (4,0) {8 days};', .55)), '6 days', Q(3 * 8, 4) == 6)
P(r'A job takes 3 workers 4 days. Shade the same job for 2 workers.' + fig(paper(10, 2, r'\node[left] at (0,1) {2 workers};', .5)) + r'\vspace{5pt}\blk\;days', '6 days (2 rows of 6 squares)', Q(3 * 4, 2) == 6)
P(r'8 men paint a school in 5 days. How long do 10 men take?', '4 days', Q(8 * 5, 10) == 4)
P(r'A bag of corn lasts 12 hens for 10 days. How long does it last 8 hens?', '15 days', Q(12 * 10, 8) == 15)
P(r'A trip takes 4 hours at 60 km/h. How long does it take at 80 km/h?', '3 hours', Q(60 * 4, 80) == 3)
P(r'6 women weed a farm in 8 days. How many women can weed it in 4 days?', '12 women', Q(6 * 8, 4) == 12)
P(r'3 tins of milk cost \naira 2,100. What do 5 tins cost? Is this direct or inverse?', r'\naira 3,500; direct', Q(2100, 3) * 5 == 3500)
P(r'Which is the better buy?' + fig(tz(r'\draw[thick,fill=black!10,rounded corners=3pt] (0,0) rectangle (1.6,1.1) node[midway]{2 liters};\node[below] at (.8,0) {\naira 3,600};\draw[thick,fill=black!10,rounded corners=3pt] (3.2,0) rectangle (5.4,1.7) node[midway]{5 liters};\node[below] at (4.3,0) {\naira 8,500};')), r'5 liters: \naira 1,700 for 1 liter, not \naira 1,800', Q(3600, 2) == 1800 and Q(8500, 5) == 1700)
M(r'4 men build a wall in 6 days. How long do 8 men take? Tobi says 12 days. What went wrong? Write the correct answer.', r'More men take less time. $4\times 6=24$ and $24\div 8=3$ days', Q(4 * 6, 8) == 3)
W(r'8 builders can finish a house in 15 days. After 5 days, 3 builders leave. How many more days do the others need?', '16 days', Q(8 * 15 - 8 * 5, 8 - 3) == 16)
W(r'One pump fills a tank in 6 hours. How long do 3 of these pumps take together?', '2 hours', Q(1 * 6, 3) == 2)
X(r'3 men do a job in 10 days. How long do 5 men take?', '6 days', Q(3 * 10, 5) == 6)
X(r'A trip takes 2 h at 90 km/h. How long at 60 km/h?', '3 hours', Q(2 * 90, 60) == 3)
X(r'Which is cheaper for 1: 4 for \naira 200 or 6 for \naira 270?', r'6 for \naira 270 (\naira 45 each)', Q(270, 6) == 45 < Q(200, 4))

T('08-05')
R(r'Write what \textbf{1} is worth. Multiply to go one way. Divide to go back.\\ 1 km = 100,000 cm \qquad 5 miles = 8 km')
F(r'A map scale is $1:50{,}000$. How many km do 8 cm show?', [
 (r'8\times 50{,}000=400{,}000', 'Real distance in cm'),
 (r'400{,}000\div 100=\blk', 'Change cm to m.'),
 (r'\blk\div 1{,}000=\blk', 'Change m to km.')], ['4,000', '4,000', '4'])
P(r'1 cm on this map shows 3 km. How far is it from A to B?' + fig(paper(6, 1, r'\draw[line width=2pt] (0,.5)--(5,.5);\fill (0,.5) circle (.1) node[above right]{A} (5,.5) circle (.1) node[above right]{B};')), '15 km', 5 * 3 == 15)
P(r'1 cm shows 2 km. Draw a road 12 km long from the dot.' + fig(paper(7, 1, r'\fill (0,.5) circle (.1);')), 'The line is 6 cm long (6 squares).', Q(12, 2) == 6)
P(r'A map scale is $1:100{,}000$. How many km do 7 cm show?', '7 km', Q(7 * 100000, 100000) == 7)
P(r'A map scale is $1:25{,}000$. How many km do 12 cm show?', '3 km', Q(12 * 25000, 100000) == 3)
P(r'A map scale is $1:50{,}000$. A real road is 4 km long. How long is it on the map?', '8 cm', Q(4 * 100000, 50000) == 8)
P(r'Use 1 dollar = 1,500 naira. Change \$24 to naira.', r'\naira 36,000', 24 * 1500 == 36000)
P(r'Use 1 dollar = 1,500 naira. Change \naira 75,000 to dollars.', r'\$50', Q(75000, 1500) == 50)
P(r'Use 5 miles = 8 km.\par\vspace{8pt}30 miles $=$ \blk\ km\par\vspace{10pt}64 km $=$ \blk\ miles', '48 km; 40 miles', Q(30, 5) * 8 == 48 and Q(64, 8) * 5 == 40)
M(r'A map scale is $1:20{,}000$. Two towns are 5 cm apart. Uche wrote: $5\times 20{,}000=100{,}000$, so 100,000 km. What went wrong? Write the correct answer.', r'100,000 is in cm. Change it: 100,000 cm = 1,000 m = 1 km', Q(5 * 20000, 100000) == 1)
W(r'A plan of a house has a scale of $1:100$. A room is 4.5 cm long on the plan. How long is the real room in meters?', '4.5 m', D('4.5') * 100 / 100 == D('4.5'))
W(r'A wood screw is 2 inches long. Use 1 inch = 2.54 cm. How long is it in cm?', '5.08 cm', 2 * D('2.54') == D('5.08'))
X(r'A map scale is $1:100{,}000$. How many km do 3 cm show?', '3 km', Q(3 * 100000, 100000) == 3)
X(r'Use 1 dollar = 1,500 naira. Change \$6 to naira.', r'\naira 9,000', 6 * 1500 == 9000)
X(r'Use 5 miles = 8 km. Change 15 miles to km.', '24 km', Q(15, 5) * 8 == 24)

T('08-06')
TRI = tz(r'\draw[thick,fill=black!6] (0,0)--(3,0)--(1.5,1.9)--cycle;\draw[thick] (.66,.84)--(2.34,.84) (1.5,.84)--(1.5,0);\node at (1.5,1.22) {D};\node at (.95,.4) {S};\node at (2.05,.4) {T};')
R(r'Speed = distance $\div$ time. \; Distance = speed $\times$ time. \; Time = distance $\div$ speed.')
F(r'A bus goes 180 km in 4 hours. Find its speed.\hfill ' + TRI + r'\hspace*{2em}', [
 (r'S=D\div T', 'Cover S in the triangle. D over T is left.'),
 (r'\blk\div\blk=\blk', 'Put in the numbers.'),
 (r'\blk\text{ km/h}', 'Write the unit.')], ['180', '4', '45', '45'])
P(r'Each box is 1 hour. Fill the boxes. Find the speed.' + fig(parts(3, 0, '210 km', w=2.1)), '70 km/h (each box is 70 km)', Q(210, 3) == 70)
P(r'Zainab runs 48 m in 8 seconds. Find the speed.', '6 m/s', Q(48, 8) == 6)
P(r'A truck goes at 55 km/h for 4 hours. How far does it go?', '220 km', 55 * 4 == 220)
P(r'A bus goes at 50 km/h for $2\frac{1}{2}$ hours. How far does it go?', '125 km', 50 * Q(5, 2) == 125)
P(r'How long does it take to go 320 km at 80 km/h?', '4 hours', Q(320, 80) == 4)
P(r'How long does it take to go 60 km at 40 km/h? Give hours and minutes.', '1 h 30 min', Q(60, 40) * 60 == 90)
P(r'A cyclist rides 36 km in 2 h 15 min. Find the speed.', '16 km/h', 36 / Q(135, 60) == 16)
P(r'A bus leaves at 7:30 and arrives at 10:00. Draw both times. It goes 150 km. Find its speed.' + fig(r'\newcommand{\bcl}{\begin{tikzpicture}\draw[very thick] (0,0) circle (1.25);\foreach \h in {1,...,12}\node[font=\sffamily\scriptsize\bfseries] at ({90-30*\h}:1) {\h};\foreach \m in {1,...,60}\draw[thin] ({6*\m}:1.18)--({6*\m}:1.25);\fill (0,0) circle (.06);\end{tikzpicture}}\bcl\quad\bcl\par\vspace{3pt}\small\hspace*{.75cm}leaves\hspace{1.75cm}arrives'), r'2.5 h; 60 km/h. Clocks: 7:30 and 10:00', 150 / Q(5, 2) == 60)
M(r'A car goes 78 km in 1 h 30 min. Ike wrote: $78\div 1.3=60$ km/h. What went wrong? Write the correct answer.', r'30 minutes is half an hour, so the time is 1.5 h. $78\div 1.5=52$ km/h', 78 / D('1.5') == 52 and 78 / D('1.3') == 60)
W(r'Sound goes about 340 m in 1 second. You hear thunder 5 seconds after you see the lightning. About how far away is it?', 'About 1,700 m', 340 * 5 == 1700)
W(r'Musa walks 2 km to school at 4 km/h. How many minutes does it take?', '30 minutes', Q(2, 4) * 60 == 30)
X(r'A car goes 140 km in 2 hours. Find its speed.', '70 km/h', Q(140, 2) == 70)
X(r'How far does a car go in 3 hours at 60 km/h?', '180 km', 60 * 3 == 180)
X(r'How long does it take to go 90 km at 45 km/h?', '2 hours', Q(90, 45) == 2)

T('08-07')
R(r'Average speed = \textbf{total} distance $\div$ \textbf{total} time. Count the stops.\\ km/h to m/s: $\div 18$, $\times 5$. \qquad m/s to km/h: $\div 5$, $\times 18$.')
F(r'A car goes 80 km in 1 hour. Then it goes 100 km in 2 hours. Find the average speed.', [
 (r'80+100=\blk', 'Total distance'),
 (r'1+2=\blk', 'Total time'),
 (r'\blk\div\blk=\blk\text{ km/h}', 'Divide.')], ['180', '3', '180', '3', '60'])
P(r'Find the average speed for the whole trip.' + fig(tz(r'\draw[thick,fill=black!20] (0,0) rectangle (3.2,.7) node[midway]{90 km};\draw[thick] (3.2,0) rectangle (6.4,.7) node[midway]{110 km};\foreach \i in {0,...,4}\draw (1.6*\i,0)--++(0,-.12) node[below]{\i\ h};')), '50 km/h', Q(90 + 110, 4) == 50)
P(r'How long is the stop? Find the average speed for the whole trip.' + fig(tz(r'\draw[black!40,thin] (0,0) grid[xstep=1,ystep=60] (4,180);\draw[semithick,->] (0,0)--(4.4,0);\draw[semithick,->] (0,0)--(0,205) node[right]{km};\foreach \i in {1,...,4}\node[below] at (\i,0) {\i\ h};\foreach \y in {60,120,180}\node[left] at (0,\y) {\y};\draw[line width=1.6pt] (0,0)--(1,60)--(2,60)--(4,180);', 'x=1.3cm,y=.016cm,>=Stealth')), '1 hour; 45 km/h', Q(180, 4) == 45 and 2 - 1 == 1)
P(r'A bus goes 130 km in 2 hours. Then it goes 110 km in 1 hour. Find the average speed.', '80 km/h', Q(130 + 110, 3) == 80)
P(r'A car goes for 2 hours at 70 km/h. Then it goes for 1 hour at 40 km/h. Find the average speed.', '60 km/h', Q(2 * 70 + 40, 3) == 60)
P(r'A cyclist rides 30 km at 15 km/h. Then the cyclist rides 30 km at 30 km/h. Find the total time and the average speed.', '3 hours; 20 km/h', Q(30, 15) + Q(30, 30) == 3 and Q(60, 3) == 20)
P(r'Change 144 km/h to m/s.', '40 m/s', Q(144, 18) * 5 == 40)
P(r'Change 10 m/s to km/h.', '36 km/h', Q(10, 5) * 18 == 36)
P(r'A bus goes at 48 km/h. How many meters does it go in 1 minute?', '800 m', Q(48 * 1000, 60) == 800)
M(r'A car goes 60 km at 20 km/h. Then it goes 60 km at 30 km/h. Sola says, ``The average speed is 25 km/h.\kern1pt\textquotedblright\ What went wrong? Write the correct answer.', r'Do not find the middle of the speeds. The times are 3 h and 2 h. $120\div 5=24$ km/h', 120 / (Q(60, 20) + Q(60, 30)) == 24)
W(r'A cheetah can run about 30 m/s. What is that in km/h?', '108 km/h', Q(30, 5) * 18 == 108)
W(r'A family drives 150 km in 2 hours. They rest for 30 minutes. Then they drive 90 km in 1 h 30 min. Find the average speed.', '60 km/h', 240 / (2 + Q(1, 2) + Q(3, 2)) == 60)
X(r'Change 180 km/h to m/s.', '50 m/s', Q(180, 18) * 5 == 50)
X(r'Change 20 m/s to km/h.', '72 km/h', Q(20, 5) * 18 == 72)
X(r'A car goes 100 km in 1 h, then 60 km in 1 h. Average speed?', '80 km/h', Q(160, 2) == 80)
