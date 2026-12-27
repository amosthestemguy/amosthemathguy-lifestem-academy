from api import *

# pictures and small helpers for this chapter
def fig(s): return r'\par\vspace{7pt}' + s + r'\par'
def tz(s, o=''): return r'\begin{tikzpicture}[font=\small,baseline=(current bounding box.center)%s]' % (',' + o if o else '') + s + r'\end{tikzpicture}'
def nl(lo, hi, dots=(), jumps=(), s=.5):
    """integer line; dots = places; jumps = [(from, to, label)]"""
    t = r'\draw[semithick,<->,>=Stealth] (-.35,0)--(%.2f,0);' % ((hi - lo) * s + .35)
    t += ''.join(r'\draw[semithick] (%.2f,.1)--(%.2f,-.1) node[below,font=\footnotesize,inner xsep=0pt]{%s};' % ((i - lo) * s, (i - lo) * s, (r'\scalebox{.7}[1]{$-$}' if i < 0 else '') + str(abs(i))) for i in range(lo, hi + 1))
    t += ''.join(r'\fill (%.2f,0) circle (.12);' % ((i - lo) * s) for i in dots)
    t += ''.join(r'\draw[thick,-{Stealth}] (%.2f,.17) to[bend %s=45] node[midway,above]{%s} (%.2f,.17);' % ((a - lo) * s, 'left' if a < b else 'right', l, (b - lo) * s) for a, b, l in jumps)
    return tz(t)
def therm(lo, hi, v, h=3.6):
    """thermometer that shows v; v=None leaves it empty"""
    u = h / (hi - lo); top = 0 if v is None else (v - lo) * u
    s = r'\draw[thick] (-.16,-.2)--(-.16,%.2f) arc(180:0:.16)--(.16,-.2);\draw[thick,fill=black!60] (0,-.45) circle (.3);' % (h + .1)
    if v is not None: s += r'\fill[black!60] (-.13,-.3) rectangle (.13,%.3f);' % top
    s += ''.join(r'\draw (.16,%.3f)--++(.18,0) node[right,font=\footnotesize]{$%d$};' % ((i - lo) * u, i) for i in range(lo, hi + 1))
    return tz(s + r'\node[right] at (.3,%.2f) {\textdegree C};' % (h + .5))
def chips(p, m, c=.68):
    s = ''.join(r'\draw[thick] (%.2f,0) circle (.28) node{$+$};' % (i * c) for i in range(p)) + ''.join(r'\draw[thick,fill=black!25] (%.2f,-.75) circle (.28) node{$-$};' % (i * c) for i in range(m))
    return tz(s)
def lamps(d, heads=None):
    """lamps: 1 = on (white with rays), 0 = off (dark), space = empty circle to mark"""
    h = heads or [2 ** i for i in range(len(d) - 1, -1, -1)]; s = ''
    for i, (ch, v) in enumerate(zip(d, h)):
        x0 = 1.25 * i
        s += r'\draw[thick,fill=%s] (%.2f,0) circle (.36);\draw[thick,fill=black!35] (%.2f,-.6) rectangle ++(.28,.25);\node[above] at (%.2f,.52) {%d};' % ('black!60' if ch == '0' else 'white', x0, x0 - .14, x0, v)
        if ch == '1': s += r'\foreach \a in {0,45,...,315}\draw[thick] (%.2f,0) ++(\a:.42)--++(\a:.12);' % x0
        if ch != ' ': s += r'\node[text=%s] at (%.2f,0) {%s};' % ('white' if ch == '0' else 'black', x0, ch)
    return tz(s)
def places(d, n=None, w=1.05):
    """place value chart for base two; a space in d is an empty box"""
    k = len(d)
    return tz(''.join(r'\draw[fill=black!10] (%.2f,0) rectangle ++(%.2f,.55) node[midway]{%d};\draw (%.2f,-.75) rectangle ++(%.2f,.75) node[midway,font=\large]{%s};' % (i * w, w, 2 ** (k - 1 - i), i * w, w, ch.strip()) for i, ch in enumerate(d)))

T('11-01')
R(r'Numbers get bigger to the right and smaller to the left. Every negative number is less than 0.')
F(r'It is $-5$\textdegree C in the morning. At noon it is 4\textdegree C. How many degrees did it rise?\par\vspace{4pt}\hspace*{1.2em}' + nl(-6, 6, [-5, 4], [(-5, 0, ''), (0, 4, '')], .8), [
 (r'-5\text{ to }0:\ \blk', 'Count up to 0 first.'),
 (r'0\text{ to }4:\ \blk', 'Then count on.'),
 (r'\blk+\blk=\blk\text{ degrees}', 'Add the two parts.')], ['5', '4', '5', '4', '9'])
P(r'What temperature is it?' + fig(therm(-5, 3, -2, 3.2)), r'$-2$\textdegree C', 'hand: read from the picture, drawn at -2')
P(r'Write the number under each dot.' + fig(tz(r'\draw[semithick,<->,>=Stealth] (-.35,0)--(6.35,0);\foreach \i in {0,...,12}\draw (.5*\i,.1)--(.5*\i,-.1);\draw[thick] (3.5,.18)--(3.5,-.18) node[below]{0};\draw[thick] (4,-.1) node[below=2pt]{1};\foreach \i in {1,6,11}\fill (.5*\i,0) circle (.12);\foreach \x in {.5,3,5.5}\draw (\x-.33,-1.25) rectangle ++(.66,.55);')), '$-6$, $-1$, $4$', [k - 7 for k in (1, 6, 11)] == [-6, -1, 4])
P(r'Put a dot on $-3$. Put a dot on its opposite.' + fig(nl(-6, 6, s=.58)), 'Dots on $-3$ and 3', -(-3) == 3)
P(r'A bird is 10 m above the sea. A fish is 7 m below the sea. Write both as integers.', '$+10$ and $-7$', 'hand: words, above is positive and below is negative')
P(r'Write $<$ or $>$ in the box.\par\vspace{8pt}$-8$ \blk\;$-3$\qquad $0$ \blk\;$-6$', '$-8<-3$; $0>-6$', -8 < -3 and 0 > -6)
P(r'Write in order, smallest first: \; $2,\ -6,\ 0,\ -3,\ 5$', '$-6$, $-3$, $0$, $2$, $5$', sorted([2, -6, 0, -3, 5]) == [-6, -3, 0, 2, 5])
P(r'Which integers are between $-4$ and $1$?', '$-3$, $-2$, $-1$, $0$', list(range(-4 + 1, 1)) == [-3, -2, -1, 0])
P(r'The temperature goes from $-1$\textdegree C to 7\textdegree C. How many degrees is the rise?', '8 degrees', 7 - (-1) == 8)
M(r'Lara wrote $-7>-4$ ``because 7 is bigger than 4.\kern1pt\textquotedblright\ What went wrong? Write it correctly.' + fig(nl(-8, 2, [-7, -4], s=.7)), r'$-7$ is further left, so it is smaller. $-7<-4$', -7 < -4)
W(r'A freezer is at $-18$\textdegree C. A fridge is at 4\textdegree C. How many degrees warmer is the fridge?', '22 degrees', 4 - (-18) == 22)
W(r'A lift goes from floor $-3$ to floor 6. How many floors does it go up?', '9 floors', 6 - (-3) == 9)
X(r'Write the opposite of $-12$.', '12', -(-12) == 12)
X(r'Which is colder: $-9$\textdegree C or $-5$\textdegree C?', r'$-9$\textdegree C', min(-9, -5) == -9)
X(r'Write in order, smallest first: $1,\ -3,\ 0$', '$-3$, $0$, $1$', sorted([1, -3, 0]) == [-3, 0, 1])

T('11-02')
R(r'Add a positive: move right. Add a negative: move left. To subtract a number, \textbf{add its opposite}.')
F(r'Work out: \; $-3-(-8)$\par\vspace{4pt}\hspace*{1.2em}' + nl(-6, 6, [-3], s=.8), [
 (r'-3+\blk', r'The opposite of $-8$ is this number.'),
 (r'\text{Start at }\blk', 'Look at the dot.'),
 (r'\text{Move }\blk\text{ right}', 'Draw the jump on the line.'),
 (r'-3-(-8)=\blk', 'Where do you land?')], ['8', '$-3$', '8', '5'])
P(r'Circle the zero pairs. Write the answer.' + fig(chips(6, 2)) + r'\vspace{5pt}$6+(-2)=$ \blk', '4 (2 zero pairs)', 6 + (-2) == 4)
P(r'Write the sum and the answer.' + fig(nl(-4, 7, [-2, 3], [(-2, 3, '$+5$')], .55)), '$-2+5=3$', -2 + 5 == 3)
P(r'Draw the jump: $-8+3$' + fig(nl(-9, 2, [-8], s=.55)) + r'\vspace{5pt}$-8+3=$ \blk', '$-5$', -8 + 3 == -5)
P(r'Draw the jump: $5+(-7)$' + fig(nl(-4, 7, [5], s=.55)) + r'\vspace{5pt}$5+(-7)=$ \blk', '$-2$', 5 + (-7) == -2)
P(r'$-4+(-3)$', '$-7$', -4 + (-3) == -7)
P(r'$2-9$', '$-7$', 2 - 9 == -7)
P(r'$4-(-3)$', '7', 4 - (-3) == 7)
P(r'$-5-(-9)$', '4', -5 - (-9) == 4)
M(r'Femi wrote $-2-6=-4$. What went wrong? Write the correct answer.' + fig(nl(-9, 2, [-2], s=.7)), r'Subtracting 6 moves 6 left from $-2$. $-2-6=-8$', -2 - 6 == -8)
W(r'Tunde owes \naira 1,500. Then Tunde earns \naira 4,000 and pays the debt. How much is left?', r'\naira 2,500', -1500 + 4000 == 2500)
W(r'A diver is 6 m below the sea. The diver goes down 5 m, then up 3 m. Write the new place as an integer.', '$-8$', -6 - 5 + 3 == -8)
X(r'Work out $-6+10$.', '4', -6 + 10 == 4)
X(r'Work out $1-5$.', '$-4$', 1 - 5 == -4)
X(r'Work out $3-(-4)$.', '7', 3 - (-4) == 7)

T('11-03')
R(r'For $\times$ and $\div$: \textbf{same signs give $+$}, \textbf{different signs give $-$}. Work out the number first, then the sign.')
F(r'Find $4x+9$ when $x=-5$.', [
 (r'4\times(\blk)+9', r'Put $-5$ in place of $x$.'),
 (r'=\blk+9', 'Different signs give a negative.'),
 (r'=\blk', 'Then add.')], ['$-5$', '$-20$', '$-11$'])
P(r'Each grey circle is $-1$. Write the multiplication and the answer.' + fig(r'\groups{5}{2}{black!30}'), r'$5\times(-2)=-10$', 5 * (-2) == -10)
P(r'Write the multiplication and the answer.' + fig(nl(-12, 0, [-12], [(0, -4, ''), (-4, -8, ''), (-8, -12, '')], .58)), r'$3\times(-4)=-12$', 3 * (-4) == -12)
P(r'$6\times(-7)$', '$-42$', 6 * -7 == -42)
P(r'$(-9)\times 3$', '$-27$', -9 * 3 == -27)
P(r'$(-8)\times(-5)$', '40', -8 * -5 == 40)
P(r'$-36\div 4$', '$-9$', -36 / 4 == -9)
P(r'$-48\div(-6)$', '8', -48 / -6 == 8)
P(r'$(-5)^2$', '25', (-5)**2 == 25)
M(r'Musa says, ``Two negatives make a positive, so $-5+(-4)=9$.\kern1pt\textquotedblright\ What went wrong? Write the correct answer.', r'That rule is for $\times$ and $\div$ only. Two debts make a bigger debt: $-5+(-4)=-9$', -5 + (-4) == -9)
W(r'It is 5\textdegree C. The temperature falls 2 degrees every hour for 6 hours. Find the change. Find the new temperature.', r'Change $-12$; new temperature $-7$\textdegree C', 6 * -2 == -12 and 5 + 6 * -2 == -7)
W(r'Workers dig a well 3 m deeper each day. Write how deep it is after 5 days as an integer. (The ground is 0.)', r'$5\times(-3)=-15$', 5 * -3 == -15)
X(r'Work out $7\times(-4)$.', '$-28$', 7 * -4 == -28)
X(r'Work out $-30\div 5$.', '$-6$', -30 / 5 == -6)
X(r'Work out $(-9)\times(-2)$.', '18', -9 * -2 == 18)

T('11-04')
R(r'In base two the places are $\ldots, 16, 8, 4, 2, 1$. Start with 1 on the \textbf{right} and double. Use only 0 and 1.')
F(r'Change 11 to base two. Divide by 2 again and again.', [
 (r'11\div 2=\blk\text{ r }1', 'Write the remainder.'),
 (r'5\div 2=2\text{ r }\blk', 'Divide the answer by 2 again.'),
 (r'2\div 2=1\text{ r }\blk', 'Again'),
 (r'1\div 2=0\text{ r }\blk', 'Stop at 0.'),
 (r'11=\blk\,\blk\,1\,1_{\text{two}}', 'Read the remainders from the bottom up.')], ['5', '1', '0', '1', '1', '0'])
tw = lambda s: int(s, 2)
P(r'What number do the lamps show? A white lamp is on.' + fig(lamps('1001')), '9', tw('1001') == 9)
P(r'Write 0 or 1 in each lamp to show 14.' + fig(lamps('    ')), '1, 1, 1, 0', tw('1110') == 14)
P(r'Change to base ten.' + fig(places('10110')), '22', tw('10110') == 22)
P(r'Write the places over the digits. Change $11101_{\text{two}}$ to base ten.', '29', tw('11101') == 29)
P(r'Change 7 to base two.' + fig(places('   ')), r'$111_{\text{two}}$', bin(7)[2:] == '111')
P(r'Change 18 to base two.' + fig(places('     ')), r'$10010_{\text{two}}$', bin(18)[2:] == '10010')
P(r'Change 27 to base two. Divide by 2 again and again.', r'$11011_{\text{two}}$', bin(27)[2:] == '11011')
P(r'Add in base two.\par\vspace{6pt}$110_{\text{two}}+101_{\text{two}}$', r'$1011_{\text{two}}$', tw('110') + tw('101') == tw('1011'))
M(r'Bala changed $110_{\text{two}}$ to base ten. Bala wrote the places 1, 2, 4 from the left: $1+2=3$. What went wrong? Write the correct answer.', r'Start with 1 on the right. The places are 4, 2, 1, so $4+2=6$.', tw('110') == 6)
W(r'A machine has 4 lamps with places 8, 4, 2, 1. What is the biggest number it can show?', r'15 ($8+4+2+1$)', 8 + 4 + 2 + 1 == 15 == tw('1111'))
W(r'You can count in base two on one hand. Finger up is 1. Finger down is 0. The places are 16, 8, 4, 2, 1. What number is up, down, down, down, up?', '17', tw('10001') == 16 + 1 == 17)
X(r'Change $101_{\text{two}}$ to base ten.', '5', int('101', 2) == 5)
X(r'Change 8 to base two.', r'$1000_{\text{two}}$', bin(8)[2:] == '1000')
X(r'Add in base two: $10_{\text{two}}+10_{\text{two}}$', r'$100_{\text{two}}$', 2 + 2 == int('100', 2))
