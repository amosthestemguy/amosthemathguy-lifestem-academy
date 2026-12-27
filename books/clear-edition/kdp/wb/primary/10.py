from api import *

# pictures and small helpers for this chapter
def fig(s): return r'\par\vspace{7pt}' + s + r'\par'
def tz(s, o=''): return r'\begin{tikzpicture}[font=\small,baseline=(current bounding box.center)%s]' % (',' + o if o else '') + s + r'\end{tikzpicture}'
def parts(n, k, top='', bot='', txt='', w=.62, h=.7):
    """bar of n equal parts, the first k shaded"""
    s = ''.join(r'\draw[thick,fill=%s] (%.3f,0) rectangle ++(%.3f,%.2f) node[midway]{%s};' % ('black!22' if i < k else 'white', i * w, w, h, txt) for i in range(n))
    if top: s += r'\draw[decorate,decoration={brace,amplitude=5pt}] (0,%.2f)--(%.3f,%.2f) node[midway,above=5pt]{%s};' % (h + .08, n * w, h + .08, top)
    if bot: s += r'\node[below] at (%.3f,-.02) {%s};' % (n * w / 2, bot)
    return tz(s)
def tiles(s, c=.66):
    """'nn11' : letter tiles are grey, number tiles are white"""
    return tz(''.join(r'\draw[thick,fill=%s,rounded corners=2pt] (%.2f,0) rectangle ++(%.2f,.62) node[midway]{$%s$};' % ('white' if ch.isdigit() else 'black!18', i * c, c - .07, ch) for i, ch in enumerate(s)))
def mach(a, f, g, z):
    """number machine: in, step, step, out"""
    n = r'\node[draw,thick,circle,minimum size=.85cm,inner sep=1pt] (%s) at (%s,0) {%s};'; b = r'\node[draw,thick,fill=black!12,rounded corners=2pt,minimum width=1.15cm,minimum height=.85cm] (%s) at (%s,0) {%s};'
    return tz(n % ('a', 0, a) + b % ('b', 1.75, f) + b % ('c', 3.65, g) + n % ('d', 5.4, z) + r'\draw[thick,->] (a)--(b);\draw[thick,->] (b)--(c);\draw[thick,->] (c)--(d);', '>=Stealth')
def bal(bl, ol, br, dr, v='x'):
    """level balance: bags and ones on the left, bags and ones on the right"""
    s = r'\draw[line width=2pt] (-3,0)--(3,0);\draw[thick,fill=black!10] (0,0)--(-.4,-.85)--(.4,-.85)--cycle;\fill (0,0) circle (.08);'
    for m, b, o in ((-1.75, bl, ol), (1.75, br, dr)):
        q = -(-o // 4); w = b * .55 + (.12 if b and o else 0) + q * .27; X = m - w / 2
        s += r'\draw[thick] (%.2f,.12)--(%.2f,.12) (%.2f,.12)--(%.2f,0);' % (m - 1.2, m + 1.2, m, m)
        s += ''.join(r'\draw[thick,fill=black!18,rounded corners=2.5pt] (%.3f,.15) rectangle ++(.5,.66) node[midway]{$%s$};' % (X + .55 * i + .02, v) for i in range(b))
        s += ''.join(r'\draw[fill=white] (%.3f,%.3f) rectangle ++(.24,.24);' % (X + w - q * .27 + (i // 4) * .27, .15 + (i % 4) * .27) for i in range(o))
    return tz(s)
def area(a, b, h, p, q):
    """rectangle cut in two: widths a and b, height h, areas p and q"""
    return tz(r'\draw[thick,fill=black!12] (0,0) rectangle (3,1.5) node[midway]{%s};\draw[thick] (3,0) rectangle (5.2,1.5) node[midway]{%s};\node[above] at (1.5,1.5) {%s};\node[above] at (4.1,1.5) {%s};\node[left] at (0,.75) {%s};' % (p, q, a, b, h))
def E(expr, eq):
    """solve expr = eq for its one letter"""
    return sp.solve(sp.Eq(expr, eq))[0]

T('10-01')
R(r'To find the box $\square$, \textbf{undo} what was done to it. Then put your answer in the box and check.')
F(r'Find the missing number: \; $5\times\square+8=43$', [
 (r'5\times\square=43-\blk=\blk', 'Undo the last thing first: take away 8.'),
 (r'\square=\blk\div 5=\blk', 'Then undo times 5.'),
 (r'5\times\blk+8=43', 'Check.')], ['8', '35', '35', '7', '7'])
P(r'Find the missing part.' + fig(tz(r'\draw[thick,fill=black!18] (0,0) rectangle (3.9,.75) node[midway]{?};\draw[thick] (3.9,0) rectangle (6.5,.75) node[midway]{12};\draw[decorate,decoration={brace,amplitude=5pt}] (0,.83)--(6.5,.83) node[midway,above=5pt]{30};')), '18', 30 - 12 == 18)
P(r'Find $\square$: \; $\square+17=50$', '33', 33 + 17 == 50)
P(r'Find $\square$: \; $\square-14=23$', '37', 37 - 14 == 23)
P(r'Find $\square$: \; $45-\square=28$', '17', 45 - 17 == 28)
P(r'Find $\square$: \; $9\times\square=72$', '8', 9 * 8 == 72)
P(r'Find $\square$: \; $\square\div 6=7$', '42', 42 / 6 == 7)
P(r'Find $\square$: \; $6\times\square+5=41$', '6', 6 * 6 + 5 == 41)
P(r'Find $\square$: \; $4\times\square-3=25$', '7', 4 * 7 - 3 == 25)
M(r'Sani solved $\square-12=20$ like this: \; $20-12=8$, so $\square=8$. What went wrong? Write the correct answer.', r'12 was taken away, so add it back: $20+12=32$. Check: $32-12=20$', 32 - 12 == 20 and 8 - 12 != 20)
W(r'A bus has 32 people. Some get off. Now 19 are left. Write it with a box. How many got off?', r'$32-\square=19$; 13 people', 32 - 13 == 19)
W(r'A tailor cuts 24 m of cloth into 8 equal pieces. Write it with a box. How long is one piece?', r'$8\times\square=24$; 3 m', 8 * 3 == 24)
X(r'Find $\square$: \; $\square+8=21$', '13', 13 + 8 == 21)
X(r'Find $\square$: \; $7\times\square=49$', '7', 7 * 7 == 49)
X(r'Find $\square$: \; $\square\div 3=9$', '27', 27 / 3 == 9)

T('10-02')
R(r'$3a$ means $3\times a$. Add or subtract \textbf{like terms} only. Letters go with letters. Numbers go with numbers.')
F(r'Simplify: \; $5a+4+2a+1$\par\vspace{6pt}\hspace*{1.2em}' + tiles('aaaaa1111') + r'\quad' + tiles('aa1'), [
 (r'5a+\blk a+4+\blk', 'Put like terms side by side.'),
 (r'=\blk a+4+1', 'Add the letters.'),
 (r'=7a+\blk', 'Add the numbers.')], ['2', '1', '7', '5'])
P(r'Write an expression.' + fig(tiles('nnnn11')), '$4n+2$', expand(sum([n_] * 4) + 1 + 1 - (4 * n_ + 2)) == 0)
P(r'Draw tiles for $3a+4$.', '3 tiles with $a$ and 4 tiles with 1', 'hand: a drawing, 3 letter tiles and 4 ones')
P(r'Write an expression.\par\vspace{8pt}6 less than $k$: \blkl\par\vspace{14pt}12 eggs at $e$ naira each: \blkl', r'$k-6$; \; $12e$', (x - 6).subs(x, 10) == 4 and expand(sum([x] * 12) - 12 * x) == 0)
P(r'Simplify: \; $4x+5x$', '$9x$', expand(4 * x + 5 * x - 9 * x) == 0)
P(r'Simplify: \; $10y-3y$', '$7y$', expand(10 * y - 3 * y - 7 * y) == 0)
P(r'Simplify: \; $6a+3+a+5$', '$7a+8$', expand(6 * a_ + 3 + a_ + 5 - (7 * a_ + 8)) == 0)
P(r'Simplify: \; $7m+4n-2m+n$', '$5m+5n$', expand(7 * x + 4 * y - 2 * x + y - (5 * x + 5 * y)) == 0)
P(r'Write $5(x+3)$ without a bracket.' + fig(area('$x$', '3', '5', '', '')), '$5x+15$', expand(5 * (x + 3) - (5 * x + 15)) == 0)
M(r'Kofi wrote $3a+4=7a$. What went wrong? Write the correct answer.', r'$3a$ and 4 are not like terms. They stay apart: $3a+4$', expand(3 * a_ + 4 - 7 * a_) != 0 and (3 * a_ + 4).subs(a_, 2) != (7 * a_).subs(a_, 2))
W(r'A taxi costs \naira 200 to start and \naira 100 for each km. Write the cost for $k$ km. Find the cost for 6 km.', r'$200+100k$; \naira 800', (200 + 100 * x).subs(x, 6) == 800)
W(r'A spider has 8 legs. An ant has 6 legs. Write the number of legs on $s$ spiders and $a$ ants. Find it for 2 spiders and 5 ants.', '$8s+6a$; 46 legs', (8 * x + 6 * y).subs({x: 2, y: 5}) == 46)
X(r'Simplify $3x+6x$.', '$9x$', expand(3 * x + 6 * x - 9 * x) == 0)
X(r'Simplify $9b-2b-b$.', '$6b$', expand(9 * b_ - 2 * b_ - b_ - 6 * b_) == 0)
X(r'Write ``10 more than $p$\textquotedblright.', '$p+10$', (x + 10).subs(x, 3) == 3 + 10)

T('10-03')
R(r'Multiply numbers with numbers and letters with letters. To factor, take the \textbf{greatest common factor} outside a bracket.')
F(r'Factor $8x+12$.', [
 (r'8x=4\times\blk x', 'The greatest common factor of 8 and 12 is 4.'),
 (r'12=4\times\blk', '4 goes into 12.'),
 (r'8x+12=4(\blk x+\blk)', 'Write 4 outside.')], ['2', '3', '2', '3'])
GRID = tz(r'\draw[fill=black!10] (0,0) rectangle (3,2);\draw (0,0) grid[step=1] (3,2);\foreach \i in {0,1,2}\foreach \j in {0,1}\node at (\i+.5,\j+.5) {$xy$};\node[left] at (0,1) {$2x$};\node[above] at (1.5,2) {$3y$};', 'x=1.1cm,y=.85cm')
P(r'Write the product.' + fig(GRID) + r'\vspace{4pt}$2x\times 3y=$ \blkl', '$6xy$', expand(2 * x * 3 * y - 6 * x * y) == 0)
P(r'Multiply: \; $5a\times 2b$', '$10ab$', expand(5 * a_ * 2 * b_ - 10 * a_ * b_) == 0)
P(r'Multiply: \; $3x\times 4x$', '$12x^2$', expand(3 * x * 4 * x - 12 * x**2) == 0)
P(r'Divide: \; $18mn\div 3m$', '$6n$', simplify(18 * x * y / (3 * x) - 6 * y) == 0)
P(r'Factor $3x+15$. Fill in the picture first.' + fig(area('$x$', '', '3', '$3x$', '15')), '$3(x+5)$', expand(3 * (x + 5) - (3 * x + 15)) == 0)
P(r'Factor $8y-20$.', '$4(2y-5)$', expand(4 * (2 * y - 5) - (8 * y - 20)) == 0)
P(r'Factor $x^2+6x$.', '$x(x+6)$', expand(x * (x + 6) - (x**2 + 6 * x)) == 0)
P(r'Add. Use sixths.\par\vspace{8pt}$\dfrac{a}{2}+\dfrac{a}{3}$' + fig(parts(6, 0, '$a$', w=1.05)), r'$\frac{5a}{6}$', simplify(a_ / 2 + a_ / 3 - 5 * a_ / 6) == 0)
M(r'Halima wrote $4x\times 3x=12x$. What went wrong? Write the correct answer.', r'$x\times x=x^2$, so the answer is $12x^2$.', expand(4 * x * 3 * x - 12 * x**2) == 0)
W(r'A wall is $4a$ tiles long and $3a$ tiles high. Write the number of tiles. Find it when $a=5$.', '$12a^2$; 300 tiles', (4 * a_ * 3 * a_).subs(a_, 5) == 300)
W(r'A field is $5x$ m long and $2x$ m wide. Write its area. Find it when $x=10$.', r'$10x^2$; 1,000 square meters', (5 * x * 2 * x).subs(x, 10) == 1000)
X(r'Multiply: $2a\times 6b$', '$12ab$', expand(2 * a_ * 6 * b_ - 12 * a_ * b_) == 0)
X(r'Multiply: $5x\times 3x$', '$15x^2$', expand(5 * x * 3 * x - 15 * x**2) == 0)
X(r'Factor $2x+10$.', '$2(x+5)$', expand(2 * (x + 5) - (2 * x + 10)) == 0)

T('10-04')
R(r'Put the number in place of the letter. Then work in order: brackets, powers, $\times$ and $\div$, then $+$ and $-$.')
F(r'Find the value of $3a+8$ when $a=6$.', [
 (r'3\times\blk+8', 'Put 6 in place of $a$.'),
 (r'=\blk+8', 'Multiply first.'),
 (r'=\blk', 'Then add.')], ['6', '18', '26'])
P(r'Find the last number.' + fig(mach('5', r'$\times 4$', '$-3$', '?')), '17', 5 * 4 - 3 == 17)
P(r'Find the last number.' + fig(mach('18', r'$\div 3$', '$+7$', '?')), '13', 18 / 3 + 7 == 13)
P(r'Find $7n$ when $n=6$.', '42', (7 * x).subs(x, 6) == 42)
P(r'Find $2x-9$ when $x=8$.', '7', (2 * x - 9).subs(x, 8) == 7)
P(r'Find $4(y+1)$ when $y=5$.', '24', (4 * (y + 1)).subs(y, 5) == 24)
P(r'Find $2a+5b$ when $a=3$ and $b=2$.', '16', (2 * a_ + 5 * b_).subs({a_: 3, b_: 2}) == 16)
P(r'Find $n^2+4$ when $n=6$.', '40', (x**2 + 4).subs(x, 6) == 40)
P(r'Use $P=2(l+b)$. Find $P$.' + fig(tz(r'\draw[thick,fill=black!8] (0,0) rectangle (4,1.5);\node[below] at (2,0) {$l=8$ cm};\node[right] at (4,.75) {$b=3$ cm};')), '22 cm', 2 * (8 + 3) == 22)
M(r'Find $5n$ when $n=2$. Chika wrote 52. What went wrong? Write the correct answer.', r'$5n$ means $5\times n$. $5\times 2=10$', (5 * x).subs(x, 2) == 10)
W(r'A tank has $200-15t$ liters of water after $t$ minutes. How much water is left after 8 minutes?', '80 liters', (200 - 15 * t_).subs(t_, 8) == 80)
W(r'\lineskiplimit=2pt\lineskip=4pt The area of a sail with 3 sides is $A=\dfrac{b\times h}{2}$. Find $A$ when $b=4$ m and $h=6$ m.', '12 square meters', Q(4 * 6, 2) == 12)
X(r'Find $4x$ when $x=9$.', '36', (4 * x).subs(x, 9) == 36)
X(r'Find $a+b$ when $a=7$ and $b=15$.', '22', (a_ + b_).subs({a_: 7, b_: 15}) == 22)
X(r'Find $3m-2$ when $m=4$.', '10', (3 * x - 2).subs(x, 4) == 10)

T('10-05')
R(r'An equation is a balance. Do the same to \textbf{both sides}. Undo what was done to $x$.')
F(r'Solve: \; $x+8=15$', [
 (r'x+8-\blk=15-\blk', '8 was added. Take 8 from both sides.'),
 (r'x=\blk', 'Work it out.'),
 (r'\blk+8=15', 'Check.')], ['8', '8', '7', '7'])
P(r'Each small box is 1. Write the equation. Solve it.' + fig(bal(1, 5, 0, 9)), '$x+5=9$; $x=4$', E(x + 5, 9) == 4)
P(r'Write the equation. Solve it.' + fig(bal(2, 0, 0, 10)), '$2x=10$; $x=5$', E(2 * x, 10) == 5)
P(r'$x+11=20$', '$x=9$', E(x + 11, 20) == 9)
P(r'$y-8=13$', '$y=21$', E(y - 8, 13) == 21)
P(r'$6a=42$', '$a=7$', E(6 * a_, 42) == 7)
P(r'$9n=81$', '$n=9$', E(9 * n_, 81) == 9)
P(r'$\dfrac{x}{3}=8$', '$x=24$', E(x / 3, 8) == 24)
P(r'$\dfrac{m}{6}=5$', '$m=30$', E(x / 6, 5) == 30)
M(r'Dare solved $x+6=14$ like this: \; $x=14+6=20$. What went wrong? Write the correct answer.', r'6 was added, so take 6 from both sides: $x=14-6=8$. Check: $8+6=14$', E(x + 6, 14) == 8)
W(r'A yam and a 3 kg weight balance 11 kg. Write an equation. How heavy is the yam?', '$y+3=11$; 8 kg', E(y + 3, 11) == 8)
W(r'Robert Recorde first printed the sign $=$ in 1557. How many years was that before 2000? Solve $1557+y=2000$.', '$y=443$; 443 years', E(1557 + y, 2000) == 443)
X(r'Solve $x+4=12$.', '$x=8$', E(x + 4, 12) == 8)
X(r'Solve $5t=45$.', '$t=9$', E(5 * t_, 45) == 9)
X(r'Solve $n-7=6$.', '$n=13$', E(n_ - 7, 6) == 13)

T('10-06')
R(r'If there is a bracket, expand it first. Undo $+$ or $-$ first. Then undo $\times$ or $\div$.')
F(r'Solve: \; $4x+3=23$', [
 (r'4x=23-\blk=\blk', 'Take 3 from both sides.'),
 (r'x=\blk\div 4=\blk', 'Divide both sides by 4.'),
 (r'4\times\blk+3=23', 'Check.')], ['3', '20', '20', '5', '5'])
P(r'Write the equation. Solve it.' + fig(bal(2, 3, 0, 13)), '$2x+3=13$; $x=5$', E(2 * x + 3, 13) == 5)
P(r'Write the equation. Solve it.' + fig(bal(3, 0, 1, 8)), '$3x=x+8$; $x=4$', E(3 * x, x + 8) == 4)
P(r'$2n+7=15$', '$n=4$', E(2 * n_ + 7, 15) == 4)
P(r'$6a-5=31$', '$a=6$', E(6 * a_ - 5, 31) == 6)
P(r'$\dfrac{x}{3}+2=9$', '$x=21$', E(x / 3 + 2, 9) == 21)
P(r'$4(x+1)=28$', '$x=6$', E(4 * (x + 1), 28) == 6)
P(r'$7x=5x+12$', '$x=6$', E(7 * x, 5 * x + 12) == 6)
P(r'$5y+1=2y+16$', '$y=5$', E(5 * y + 1, 2 * y + 16) == 5)
M(r'Peter started $2(x+5)=16$ like this: \; $2x+5=16$. What went wrong? Solve it correctly.', r'2 multiplies both parts: $2x+10=16$, so $2x=6$ and $x=3$.', E(2 * (x + 5), 16) == 3)
W(r'Two equal bags of rice and a 4 kg yam weigh 24 kg together. Write an equation. How heavy is one bag?', '$2b+4=24$; 10 kg', E(2 * b_ + 4, 24) == 10)
W(r'A taxi costs \naira 500 to start and \naira 200 for each km. Chidi pays \naira 2,100. How many km was the trip?', '$200k+500=2{,}100$; 8 km', E(200 * x + 500, 2100) == 8)
X(r'Solve $3x+1=16$.', '$x=5$', E(3 * x + 1, 16) == 5)
X(r'Solve $2y-5=9$.', '$y=7$', E(2 * y - 5, 9) == 7)
X(r'Solve $2(n+3)=20$.', '$n=7$', E(2 * (n_ + 3), 20) == 7)

T('10-07')
R(r'One fraction equals one fraction? \textbf{Cross multiply}: top times the other bottom. If fractions are added, multiply every term by the LCM.')
F(r'Find $x$: \; $\dfrac{2}{5}=\dfrac{x}{15}$', [
 (r'5\times x=2\times\blk', 'Cross multiply.'),
 (r'5x=\blk', 'Work it out.'),
 (r'x=\blk\div 5=\blk', 'Divide both sides by 5.')], ['15', '30', '30', '6'])
P(r'Shade the second bar to match. Find $x$.' + fig(r'\fbar[6.6]{1}{3}\par\vspace{6pt}\fbar[6.6]{0}{6}') + r'\vspace{6pt}$\dfrac{1}{3}=\dfrac{x}{6}$', '$x=2$ (2 parts shaded)', Q(1, 3) == Q(2, 6))
P(r'Find $x$:\par\vspace{8pt}$\dfrac{4}{7}=\dfrac{x}{21}$', '$x=12$', Q(4, 7) == Q(12, 21))
P(r'Find $x$:\par\vspace{8pt}$\dfrac{x}{6}=\dfrac{10}{15}$', '$x=4$', Q(4, 6) == Q(10, 15))
P(r'Find $x$:\par\vspace{8pt}$\dfrac{5}{x}=\dfrac{20}{28}$', '$x=7$', Q(5, 7) == Q(20, 28))
P(r'The 3 grey parts are 9. Solve $\frac{3x}{5}=9$.' + fig(parts(5, 3, '$x$', w=1.25)), '$x=15$ (each part is 3)', E(3 * x / 5, 9) == 15)
P(r'Three quarters of a number is 21. Find the number.', '28', Q(3, 4) * 28 == 21)
P(r'Solve. Multiply every term by 10.\par\vspace{8pt}$\dfrac{x}{2}+\dfrac{x}{5}=7$', '$x=10$', E(x / 2 + x / 5, 7) == 10)
P(r'Solve:\par\vspace{8pt}$\dfrac{x+3}{4}=\dfrac{5}{2}$', '$x=7$', E((x + 3) / 4, Q(5, 2)) == 7)
M(r'\lineskiplimit=2pt\lineskip=5pt Dayo solved $\dfrac{3}{4}=\dfrac{x}{12}$ like this: \; $3x=4\times 12=48$, so $x=16$. What went wrong? Write the correct answer.', r'Multiply each top by the other bottom: $4x=3\times 12=36$, so $x=9$.', Q(3, 4) == Q(9, 12))
W(r'On a map, 3 cm shows 8 km. How many km do 12 cm show?', r'$\frac{3}{8}=\frac{12}{x}$; 32 km', Q(3, 8) == Q(12, 32))
W(r'2 scoops of milk powder make 3 cups of milk. How many scoops make 18 cups?', r'$\frac{2}{3}=\frac{x}{18}$; 12 scoops', Q(2, 3) == Q(12, 18))
X(r'Find $x$: $\frac{1}{4}=\frac{x}{20}$', '$x=5$', Q(1, 4) == Q(5, 20))
X(r'Find $x$: $\frac{2}{3}=\frac{x}{9}$', '$x=6$', Q(2, 3) == Q(6, 9))
X(r'Find $x$: $\frac{3}{5}=\frac{12}{x}$', '$x=20$', Q(3, 5) == Q(12, 20))

T('10-08')
R(r'\textbf{1.} Choose a letter. \textbf{2.} Write an equation. \textbf{3.} Solve it. \textbf{4.} Answer the question and check.')
F(r'Musa is 5 years older than Efe. Their ages add up to 21. Find both ages.', [
 (r'e+e+5=21', 'Efe is $e$. Musa is $e+5$.'),
 (r'2e=\blk', 'Take 5 from both sides.'),
 (r'e=\blk', 'Divide by 2.'),
 (r'\text{Efe }\blk,\text{ Musa }\blk', 'Answer for both. Check the sum.')], ['16', '8', '8', '13'])
P(r'Write an equation. Find $x$.' + fig(tz(r'\foreach \i in {0,1,2}\draw[thick,fill=black!18] (1.6*\i,0) rectangle ++(1.6,.75) node[midway]{$x$};\draw[thick] (4.8,0) rectangle (6.17,.75) node[midway]{6};\draw[decorate,decoration={brace,amplitude=5pt}] (0,.83)--(6.17,.83) node[midway,above=5pt]{27};')), '$3x+6=27$; $x=7$', E(3 * x + 6, 27) == 7)
P(r'Together they have 20. Find both.' + fig(tz(r'\node[left] at (0,.35) {Ali};\draw[thick,fill=black!18] (0,0) rectangle (3,.7) node[midway]{$a$};\node[left] at (0,-.75) {Joy};\draw[thick,fill=black!18] (0,-1.1) rectangle (3,-.4) node[midway]{$a$};\draw[thick] (3,-1.1) rectangle (4.5,-.4) node[midway]{4};')), 'Ali 8, Joy 12', E(2 * a_ + 4, 20) == 8 and 8 + 4 == 12)
P(r'I add 13 to a number and get 40. Find the number.', '27', E(x + 13, 40) == 27)
P(r'I multiply a number by 5 and take away 2. I get 33. Find the number.', '7', E(5 * x - 2, 33) == 7)
P(r'A number and 3 times the number add up to 28. Find the number.', '7', E(x + 3 * x, 28) == 7)
P(r'A rope 36 m long is cut in two. One piece is 6 m longer. Find both pieces.', '15 m and 21 m', E(2 * x + 6, 36) == 15 and 15 + 6 == 21)
P(r'Four cups and a plate cost \naira 1,900. The plate costs \naira 700. Find the price of one cup.', r'\naira 300', E(4 * c_ + 700, 1900) == 300)
P(r'Two consecutive numbers add up to 51. Find them.', '25 and 26', E(x + x + 1, 51) == 25)
M(r'Kofi is 2 years older than Ama. Their ages add up to 20. Yaw wrote: $a+a+2=20$, so $a=9$. ``They are both 9.\kern1pt\textquotedblright\ What went wrong? Write the correct answer.', r'$a$ is only Ama\textquoteright s age. Ama is 9 and Kofi is $9+2=11$. Check: $9+11=20$', E(2 * a_ + 2, 20) == 9 and 9 + 11 == 20)
W(r'A garden is 4 m longer than it is wide. The fence all round it is 40 m. Find the width and the length.', '8 m and 12 m', E(2 * (x + x + 4), 40) == 8)
W(r'A team plays 24 games. No game is a draw. It wins twice as many as it loses. How many does it win?', '16 games (it loses 8)', E(x + 2 * x, 24) == 8 and 2 * 8 == 16)
X(r'I double a number and add 3. I get 15. Find the number.', '6', E(2 * x + 3, 15) == 6)
X(r'Two consecutive numbers add up to 19. Find them.', '9 and 10', E(2 * x + 1, 19) == 9)
X(r'6 times a number is 54. Find the number.', '9', E(6 * x, 54) == 9)

T('10-09')
R(r'Look at the jump from one term to the next. If you add $d$ each time, the rule is $d\times n$ plus or minus a number.')
F(r'Find the rule for $6, 10, 14, 18, \ldots$ Then find the 10th term.', [
 (r'10-6=\blk', 'The jump. So the rule starts with $4n$.'),
 (r'4\times 1=4,\ 4+\blk=6', 'Test the 1st term. How much more?'),
 (r'4n+\blk', 'Write the rule.'),
 (r'4\times 10+2=\blk', 'Put 10 for $n$.')], ['4', '2', '2', '42'])
P(r'Draw the next 3 beads. Is bead 14 black or white?' + fig(tz(r'\foreach \i in {0,...,8}{\pgfmathtruncatemacro{\r}{mod(\i,3)}\ifnum\r=0\draw[thick,fill=black!75] (\i*.6,0) circle (.24);\else\draw[thick] (\i*.6,0) circle (.24);\fi}')), 'black, white, white; bead 14 is white', 14 % 3 == 2)
SQ = tz(r'\foreach \n/\s in {1/0,2/1,3/2.6}{\foreach \i in {1,...,\n}{\draw[thick,fill=black!12] ({(\s+\i-1)*.62},0) rectangle ++(.62,.62);\ifnum\i>1\draw[thick,fill=black!12] ({\s*.62},{(\i-1)*.62}) rectangle ++(.62,.62);\fi}}')
SQ = SQ.replace('1/0,2/1,3/2.6', '1/0,2/2,3/5')
P(r'Draw the next picture. How many squares does it have?' + fig(SQ), '7 squares (1, 3, 5, 7)', [2 * k - 1 for k in (1, 2, 3, 4)] == [1, 3, 5, 7])
P(r'Next two terms: \; $7, 13, 19, 25, \ldots$', '31, 37', 25 + (13 - 7) == 31 and 31 + 6 == 37)
P(r'Next two terms: \; $60, 52, 44, 36, \ldots$', '28, 20', 36 - (60 - 52) == 28 and 28 - 8 == 20)
P(r'Next two terms: \; $3, 6, 12, 24, \ldots$', '48, 96', 24 * (6 // 3) == 48 and 48 * 2 == 96)
P(r'The rule is $3n-1$. Write the first four terms.', '2, 5, 8, 11', [3 * k - 1 for k in range(1, 5)] == [2, 5, 8, 11])
P(r'Fill in the table. Find the rule.\par\vspace{6pt}{\renewcommand{\arraystretch}{1.6}\begin{tabular}{|c|c|c|c|c|}\hline $n$ & 1 & 2 & 3 & 4\\\hline $5n$ & 5 & 10 & & \\\hline term & 9 & 14 & 19 & \\\hline\end{tabular}}', '$5n$: 15, 20; term: 24; rule $5n+4$', [5 * k + 4 for k in (1, 2, 3, 4)] == [9, 14, 19, 24])
P(r'The rule is $6n+1$. Find the 20th term.', '121', 6 * 20 + 1 == 121)
M(r'The pattern is $4, 7, 10, 13, \ldots$ Amina says the rule is $3n+4$. What went wrong? Write the correct rule.', r'Test $n=1$: $3\times 1+4=7$, but the 1st term is 4. The rule is $3n+1$.', [3 * k + 1 for k in (1, 2, 3, 4)] == [4, 7, 10, 13])
W(r'1 table has 4 chairs. 2 tables in a row have 6 chairs. 3 tables have 8 chairs. How many chairs do 10 tables have?', '22 chairs (rule $2n+2$)', [2 * k + 2 for k in (1, 2, 3, 10)] == [4, 6, 8, 22])
W(r'A bean plant is 15 cm high in week 1. It grows 2 cm each week. How high is it in week 12?', '37 cm', 15 + 11 * 2 == 37)
X(r'Next two terms: $8, 15, 22, 29, \ldots$', '36, 43', 29 + (15 - 8) == 36 and 36 + 7 == 43)
X(r'The rule is $4n-1$. Find the 5th term.', '19', 4 * 5 - 1 == 19)
X(r'Next term: $81, 27, 9, \ldots$', '3', 9 / (27 / 9) == 3)

T('10-10')
R(r'Guess a rule from the first example. \textbf{Test it on all the others.} If it fails once, try a new rule.')
F(r'$2\to 9$, \; $3\to 13$, \; $5\to 21$. Find $8\to{}\,?$', [
 (r'2\times 4+\blk=9', 'Try: times 4, then add a number.'),
 (r'3\times 4+1=\blk', 'Test the second example.'),
 (r'5\times 4+1=\blk', 'Test the third example.'),
 (r'8\times 4+1=\blk', 'It works. Use the rule.')], ['1', '13', '21', '33'])
P(r'Find the last number.' + fig(mach('6', r'$\times 3$', '$-2$', '?')), '16', 6 * 3 - 2 == 16)
P(r'$3\to 10$, \; $5\to 12$, \; $9\to 16$.\par\vspace{6pt}Find $14\to{}\,?$', '21 (add 7)', [k + 7 for k in (3, 5, 9, 14)] == [10, 12, 16, 21])
P(r'$2\to 12$, \; $4\to 24$, \; $7\to 42$.\par\vspace{6pt}Find $10\to{}\,?$', '60 (times 6)', [k * 6 for k in (2, 4, 7, 10)] == [12, 24, 42, 60])
P(r'$3\to 5$, \; $6\to 11$, \; $8\to 15$.\par\vspace{6pt}Find $12\to{}\,?$', '23 (times 2, take away 1)', [2 * k - 1 for k in (3, 6, 8, 12)] == [5, 11, 15, 23])
P(r'Find the missing middle number.' + fig(tz(''.join(r'\draw[thick] (0,%.2f) rectangle ++(1.4,.7) node[midway]{%s};\draw[thick,fill=black!15] (1.4,%.2f) rectangle ++(1.7,.7) node[midway]{%s};\draw[thick] (3.1,%.2f) rectangle ++(1.4,.7) node[midway]{%s};' % (-.85 * i, a, -.85 * i, m, -.85 * i, b) for i, (a, m, b) in enumerate([(4, 28, 7), (3, 27, 9), (8, '?', 5)])))), '40 (multiply the outside numbers)', 4 * 7 == 28 and 3 * 9 == 27 and 8 * 5 == 40)
P(r'Find the number on top of the last triangle.' + fig(tz(''.join(r'\draw[thick,fill=black!8] (%.2f,0)--++(1.6,0)--++(-.8,1.3)--cycle;\node[below] at (%.2f,0) {%s};\node[below] at (%.2f,0) {%s};\node[above] at (%.2f,1.3) {%s};' % (2.3 * i, 2.3 * i + .1, a, 2.3 * i + 1.5, b, 2.3 * i + .8, t) for i, (a, b, t) in enumerate([(2, 3, 15), (4, 1, 15), (5, 3, '?')])))), '24 (add, then times 3)', (2 + 3) * 3 == 15 and (4 + 1) * 3 == 15 and (5 + 3) * 3 == 24)
P(r'Every row, column and corner line adds to 15. Fill in the 2 empty boxes.' + fig(tz(''.join(r'\draw[thick] (%.2f,%.2f) rectangle ++(1,1) node[midway,font=\large]{%s};' % (c, -r, v) for r, row in enumerate([(8, 1, 6), (3, 5, ''), (4, '', 2)]) for c, v in enumerate(row)))), '7 (middle row) and 9 (bottom row)', 3 + 5 + 7 == 15 and 4 + 9 + 2 == 15 and 6 + 7 + 2 == 15 and 1 + 5 + 9 == 15)
P(r'$\triangle$ means ``multiply the first by itself, then take away the second\textquotedblright. So $3\triangle 2=7$. Find $5\triangle 4$.', '21', 3 * 3 - 2 == 7 and 5 * 5 - 4 == 21)
M(r'$2\to 6$, \; $5\to 9$, \; $7\to 11$. Tola says, ``$2\times 3=6$, so the rule is times 3 and $10\to 30$.\kern1pt\textquotedblright\ What went wrong? Write the correct answer.', r'Times 3 fails on $5\to 9$. The rule is add 4, so $10\to 14$.', [k + 4 for k in (2, 5, 7, 10)] == [6, 9, 11, 14] and 5 * 3 != 9)
W(r'A lock changes key numbers by a rule: $2\to 5$, \; $4\to 9$, \; $6\to 13$. The key number is 11. What opens the lock?', '23 (times 2, add 1)', [2 * k + 1 for k in (2, 4, 6, 11)] == [5, 9, 13, 23])
W(r'A baker makes 12 buns from 2 cups of flour, 18 from 3 cups and 30 from 5 cups. How many buns come from 7 cups?', '42 buns (times 6)', [6 * k for k in (2, 3, 5, 7)] == [12, 18, 30, 42])
X(r'$3\to 12$, $5\to 20$, $6\to 24$. Find $8\to{}\,?$', '32', [4 * k for k in (3, 5, 6, 8)] == [12, 20, 24, 32])
X(r'$2\to 7$, $5\to 10$, $8\to 13$. Find $11\to{}\,?$', '16', [k + 5 for k in (2, 5, 8, 11)] == [7, 10, 13, 16])
X(r'$3\to 7$, $4\to 9$, $6\to 13$. Find $9\to{}\,?$', '19', [2 * k + 1 for k in (3, 4, 6, 9)] == [7, 9, 13, 19])
