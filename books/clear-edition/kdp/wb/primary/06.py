from api import *

# pictures and small helpers for this chapter
D = Q  # D('0.35') is an exact decimal
def fig(s): return r'\par\vspace{7pt}' + s + r'\par'
def tz(s, o=''): return r'\begin{tikzpicture}[font=\small,baseline=(current bounding box.center)%s]' % (',' + o if o else '') + s + r'\end{tikzpicture}'
def hs(n, s=.4):
    """square of 100 with n shaded, column by column"""
    q, r = divmod(n, 10)
    f = (r'\fill[black!28] (0,0) rectangle (%d,10);' % q if q else '') + (r'\fill[black!28] (%d,10) rectangle (%d,%d);' % (q, q + 1, 10 - r) if r else '')
    return tz(f + r'\draw[black!55,very thin] (0,0) grid[step=1] (10,10);\draw[thick] (0,0) rectangle (10,10);', f'x={s}cm,y={s}cm')
def dsq(a, b, s=.38):
    """square of 100: a columns light, the top b rows of them dark"""
    return tz(r'\fill[black!14] (0,0) rectangle (%d,10);\fill[black!45] (0,10) rectangle (%d,%d);\draw[black!60,very thin] (0,0) grid[step=1] (10,10);\draw[thick] (0,0) rectangle (10,10);' % (a, a, 10 - b), f'x={s}cm,y={s}cm')
def dl(labels, dots={}, n=10, W=6.3):
    """number line with n steps; labels and dots = {step: text}"""
    u = W / n
    s = r'\draw[semithick,<->,>=Stealth] (-.35,0)--(%.3f,0);' % (W + .35) + ''.join(r'\draw (%.3f,.1)--(%.3f,-.1);' % (i * u, i * u) for i in range(n + 1))
    s += ''.join(r'\draw[thick] (%.3f,.17)--(%.3f,-.17) node[below]{%s};' % (i * u, i * u, t) for i, t in labels.items())
    return tz(s + ''.join(r'\fill (%.3f,0) circle (.12) node[above=4pt]{%s};' % (i * u, t) for i, t in dots.items()))
def vert(a, b, op, c=.68):
    """two numbers written in squares, point under point, with empty squares for the answer"""
    pa, pb = (a.split('.') + [''])[:2], (b.split('.') + [''])[:2]
    I = max(len(pa[0]), len(pb[0])); d = max(len(pa[1]), len(pb[1])); p = .3
    X = lambda i: c * (1 + i) if i < I else c * (1 + i) + p
    s = ''
    for r in range(4):
        for i in range(I + d): s += r'\draw[black!45] (%.2f,%.2f) rectangle ++(%.2f,%.2f);' % (X(i), -c * r, c, c if r else .45)
    for r, q in ((1, pa), (2, pb)):
        t = q[0].rjust(I) + q[1].ljust(d)
        s += ''.join(r'\node[font=\large] at (%.2f,%.2f) {%s};' % (X(i) + c / 2, -c * r + c / 2, ch) for i, ch in enumerate(t) if ch != ' ')
        s += r'\fill (%.2f,%.2f) circle (.05);' % (c * (1 + I) + p / 2, -c * r + .17)
    s += r'\node[font=\large] at (%.2f,%.2f) {$%s$};\draw[thick] (%.2f,%.2f)--(%.2f,%.2f);' % (c / 2, -1.5 * c, op, 0, -2 * c, X(I + d - 1) + c, -2 * c)
    return tz(s)
def pv(heads, digits, pt, w=1.6):
    """place value chart; pt = how many columns stand before the point"""
    s = ''.join(r'\draw[fill=black!10] (%.2f,0) rectangle ++(%.2f,.5) node[midway,font=\sffamily\scriptsize]{%s};\draw (%.2f,-.8) rectangle ++(%.2f,.8) node[midway,font=\Large]{%s};' % (i * w, w, h, i * w, w, d) for i, (h, d) in enumerate(zip(heads, digits)))
    return tz(s + r'\fill (%.2f,-.62) circle (.09);' % (pt * w))
def rd(s, d):
    """round the decimal s to d places, half up"""
    k = 10 ** d; v = Q(s) * k
    return Q(math.floor(v + Q(1, 2)), k)
def sf(s, k):
    """round s to k significant figures, half up"""
    v = Q(s); e = 0
    while v >= 10 ** (e + 1): e += 1
    while v < Q(10) ** e: e -= 1
    return rd(s, k - 1 - e) if k - 1 - e >= 0 else Q(int(rd(str(v / 10 ** (e + 1 - k)), 0)) * 10 ** (e + 1 - k))

T('06-01')
R(r'Wholes go before the point. After the point come \textbf{tenths}, then \textbf{hundredths}.')
F(r'Write the shaded part as a decimal.\par\vspace{4pt}\hspace*{1.2em}' + hs(34, .34), [
 (r'\text{\blk\;full columns}', 'Count the full columns. These are tenths.'),
 (r'\text{and \blk\;squares}', 'Count the extra squares. These are hundredths.'),
 (r'\dfrac{\blk}{100}=0.\blk', 'Write the shaded squares over 100.')], ['3', '4', '34', '34'])
P(r'Write the shaded part as a fraction and as a decimal.' + fig(r'\fbar[6.8]{6}{10}'), r'$\frac{6}{10}=0.6$', Q(6, 10) == D('0.6'))
P(r'Shade 0.4 of the bar.' + fig(r'\fbar[6.8]{0}{10}'), r'4 of the 10 parts are shaded.', D('0.4') * 10 == 4)
P(r'Write the shaded part as a decimal.' + fig(hs(58)), '0.58', Q(58, 100) == D('0.58'))
P(r'Shade 0.26 of the square.' + fig(hs(0)), '2 full columns and 6 squares are shaded.', D('0.26') * 100 == 2 * 10 + 6)
P(r'What number is at the dot?' + fig(dl({0: '5', 10: '6'}, {8: ''})), '5.8', 5 + Q(8, 10) == D('5.8'))
P(r'Put a dot at 2.3 on the line.' + fig(dl({0: '2', 10: '3'})), 'The dot is on the 3rd mark after 2.', (D('2.3') - 2) * 10 == 3)
P(r'Write as decimals:\par\vspace{8pt}$4\dfrac{9}{10}=$ \blk\qquad $\dfrac{7}{100}=$ \blk', '4.9; 0.07', 4 + Q(9, 10) == D('4.9') and Q(7, 100) == D('0.07'))
P(r'Write in order, smallest first: 1.4, 0.8, 1.1, 0.75.', '0.75, 0.8, 1.1, 1.4', sorted(map(D, ['1.4', '0.8', '1.1', '0.75'])) == list(map(D, ['0.75', '0.8', '1.1', '1.4'])))
M(r'Ola says, ``4 is less than 12, so 0.4 is less than 0.12.\kern1pt\textquotedblright\ What went wrong? Which decimal is greater?', '0.4 is 40 hundredths and 0.12 is 12 hundredths. 0.4 is greater.', D('0.4') * 100 == 40 and D('0.4') > D('0.12'))
W(r'A nurse takes three temperatures. Ngozi: 37.2\textdegree C. Musa: 38.5\textdegree C. Ada: 36.9\textdegree C. Who is the hottest? Who is the coolest?', 'Musa is the hottest. Ada is the coolest.', max(D('37.2'), D('38.5'), D('36.9')) == D('38.5') and min(D('37.2'), D('38.5'), D('36.9')) == D('36.9'))
W(r'In the long jump, Ike jumps 5.25 m. Femi jumps 5.3 m. Who jumps further?', r'Femi: $5.30>5.25$', D('5.3') > D('5.25'))
X(r'Write $\frac{9}{10}$ as a decimal.', '0.9', Q(9, 10) == D('0.9'))
X(r'Write 0.21 as a fraction.', r'$\frac{21}{100}$', D('0.21') == Q(21, 100))
X(r'Which is greater, 0.5 or 0.45?', '0.5', D('0.5') > D('0.45'))

T('06-02')
R(r'Write the points one under the other. Fill empty places with 0. Then add or subtract.')
F(r'Work out: \; $5.6+2.75$', [
 (r'5.6=5.6\blk', 'Fill the empty place.'),
 (r'0+5=\blk', 'Hundredths'),
 (r'6+7=\blk', 'Tenths: write 3, carry 1.'),
 (r'5+2+1=\blk', 'Ones'),
 (r'5.6+2.75=\blk', 'Keep the point in line.')], ['0', '5', '13', '8', '8.35'])
P(r'What is the 7 worth?' + fig(pv(['Ones', 'Tenths', 'Hundredths', 'Thousandths'], '4172', 1, 1.8)), '7 hundredths, 0.07', D('4.172') * 100 % 10 // 1 == 7)
P(r'Write in order, smallest first: 0.6, 0.06, 0.65, 0.5.', '0.06, 0.5, 0.6, 0.65', sorted(map(D, ['0.6', '0.06', '0.65', '0.5'])) == list(map(D, ['0.06', '0.5', '0.6', '0.65'])))
P(r'Add.' + fig(vert('6.3', '1.5', '+')), '7.8', D('6.3') + D('1.5') == D('7.8'))
P(r'Fill the empty place. Then add.' + fig(vert('4.58', '3.7', '+')), '8.28', D('4.58') + D('3.7') == D('8.28'))
P(r'Subtract.' + fig(vert('7.9', '2.4', '-')), '5.5', D('7.9') - D('2.4') == D('5.5'))
P(r'Fill the empty place. Then subtract.' + fig(vert('9.2', '4.65', '-')), '4.55', D('9.2') - D('4.65') == D('4.55'))
P(r'$20-6.4$', '13.6', 20 - D('6.4') == D('13.6'))
P(r'What must you add to 3.72 to make 10?', '6.28', D('3.72') + D('6.28') == 10)
M(r'Sade added $4.5+2.31$ like this. What went wrong? Write the correct answer.\par\vspace{4pt}\hspace*{2em}$\begin{array}{r}4.5\\+\;2.31\\\hline 2.76\end{array}$', 'The points are not in line. $4.50+2.31=6.81$', D('4.5') + D('2.31') == D('6.81'))
W(r'A baby had a mass of 3.4 kg at birth. Now the mass is 5.15 kg. How much has the baby gained?', '1.75 kg', D('5.15') - D('3.4') == D('1.75'))
W(r'A carpenter joins two planks end to end. They are 1.65 m and 0.9 m long. How long are they together?', '2.55 m', D('1.65') + D('0.9') == D('2.55'))
X(r'Add: $3.2+4.5$', '7.7', D('3.2') + D('4.5') == D('7.7'))
X(r'Subtract: $8.6-3.25$', '5.35', D('8.6') - D('3.25') == D('5.35'))
X(r'What is the 4 worth in 2.41?', '4 tenths, 0.4', D('2.41') * 10 // 1 % 10 == 4)

T('06-03')
R(r'Multiply as if there are no points. Count the decimal places in both numbers. Give the answer that many.')
F(r'Work out: \; $1.7\times 0.4$', [
 (r'17\times 4=\blk', 'Forget the points. Multiply.'),
 (r'1+1=\blk', 'Count the decimal places in both numbers.'),
 (r'1.7\times 0.4=\blk', 'Put in the point.')], ['68', '2', '0.68'])
P(r'Shade $3\times 0.2$ on the bar. Write the answer.' + fig(r'\fbar[6.8]{0}{10}') + r'\vspace{6pt}$3\times 0.2=$ \blk', '0.6 (6 parts are shaded)', 3 * D('0.2') == D('0.6'))
P(r'$0.6\times 4$', '2.4', D('0.6') * 4 == D('2.4'))
P(r'$2.3\times 7$', '16.1', D('2.3') * 7 == D('16.1'))
P(r'$1.26\times 4$', '5.04', D('1.26') * 4 == D('5.04'))
P(r'Move the digits.\par\vspace{8pt}$5.17\times 10=$ \blk\par\vspace{8pt}$5.17\times 100=$ \blk', '51.7; 517', D('5.17') * 10 == D('51.7') and D('5.17') * 100 == 517)
P(r'Count the dark squares. Finish.' + fig(dsq(5, 3)) + r'\vspace{6pt}$0.5\times 0.3=$ \blk', '0.15', D('0.5') * D('0.3') == Q(5 * 3, 100) == D('0.15'))
P(r'$0.8\times 0.7$', '0.56', D('0.8') * D('0.7') == D('0.56'))
P(r'$2.5\times 1.4$', '3.5', D('2.5') * D('1.4') == D('3.5'))
M(r'Emeka wrote $0.2\times 0.3=0.6$. What went wrong? Write the correct answer.', 'There are 2 decimal places in all, so the answer needs 2. $0.2\\times 0.3=0.06$', D('0.2') * D('0.3') == D('0.06'))
W(r'One lap of a field is 0.4 km. Ebele runs 7 laps. How far does Ebele run?', '2.8 km', 7 * D('0.4') == D('2.8'))
W(r'A box of nails has a mass of 1.25 kg. Find the mass of 8 boxes.', '10 kg', 8 * D('1.25') == 10)
X(r'Multiply: $0.7\times 4$', '2.8', D('0.7') * 4 == D('2.8'))
X(r'Multiply: $0.6\times 0.9$', '0.54', D('0.6') * D('0.9') == D('0.54'))
X(r'Multiply: $2.38\times 100$', '238', D('2.38') * 100 == 238)

T('06-04')
R(r'Keep the point in line. If the divisor is a decimal, first multiply \textbf{both} numbers by 10 or 100.')
F(r'Work out: \; $8.4\div 6$', [
 (r'8\div 6=\blk\text{ r }\blk', 'Divide the ones. Then write the point.'),
 (r'24\div 6=\blk', '2 ones and 4 tenths make 24 tenths.'),
 (r'8.4\div 6=\blk', 'Write the answer.'),
 (r'\blk\times 6=8.4', 'Check: multiply back.')], ['1', '2', '4', '1.4', '1.4'])
P(r'Share the shaded part into 2 equal parts. How much is one part?' + fig(r'\fbar[6.8]{6}{10}'), r'$0.6\div 2=0.3$', D('0.6') / 2 == D('0.3'))
P(r'Draw jumps of 0.5 from 0 to 2. How many jumps?' + fig(dl({0: '0', 10: '1', 20: '2'}, n=20)) + r'\vspace{6pt}$2\div 0.5=$ \blk', '4', 2 / D('0.5') == 4)
P(r'$9.6\div 8$', '1.2', D('9.6') / 8 == D('1.2'))
P(r'$7.38\div 6$', '1.23', D('7.38') / 6 == D('1.23'))
P(r'Write zeros after the point:\par\vspace{5pt}$9\div 4$', '2.25', Q(9, 4) == D('2.25'))
P(r'Move the digits.\par\vspace{8pt}$63.4\div 10=$ \blk\par\vspace{8pt}$63.4\div 100=$ \blk', '6.34; 0.634', D('63.4') / 10 == D('6.34') and D('63.4') / 100 == D('0.634'))
P(r'Multiply both by 10. Then divide.\par\vspace{5pt}$4.8\div 0.6$', '8', D('4.8') / D('0.6') == 8)
P(r'Multiply both by 100. Then divide.\par\vspace{5pt}$3.6\div 0.12$', '30', D('3.6') / D('0.12') == 30)
M(r'Hauwa wrote $4.2\div 0.7=0.6$. What went wrong? Write the correct answer.', r'Multiply both numbers by 10, not only one: $42\div 7=6$. Check: $6\times 0.7=4.2$', D('4.2') / D('0.7') == 6)
W(r'A trader has 7.5 kg of rice. It goes into bags of 0.5 kg. How many bags?', '15 bags', D('7.5') / D('0.5') == 15)
W(r'Five equal bricks in a row are 1.1 m long. How long is one brick?', '0.22 m', D('1.1') / 5 == D('0.22'))
X(r'Divide: $6.9\div 3$', '2.3', D('6.9') / 3 == D('2.3'))
X(r'Divide: $52\div 100$', '0.52', Q(52, 100) == D('0.52'))
X(r'Divide: $5.4\div 0.9$', '6', D('5.4') / D('0.9') == 6)

T('06-05')
R(r'Look at the first digit you will drop. \textbf{0 to 4:} leave the digit before it. \textbf{5 to 9:} make it one more.')
F(r'Round 6.483 to 1 decimal place.', [
 (r'6.4\,|\,\blk\,3', 'Keep 1 digit after the point. What is the next digit?'),
 (r'4\to\blk', 'It is 5 or more. Make the 4 one more.'),
 (r'6.483\approx\blk', 'Write the answer.')], ['8', '5', '6.5'])
P(r'What number is at the dot? Round it to 1 decimal place.' + fig(dl({0: '4.2', 5: '4.25', 10: '4.3'}, {6: ''})), r'4.26; $\approx 4.3$', D('4.2') + Q(6, 100) == D('4.26') and rd('4.26', 1) == D('4.3'))
P(r'Round 8.63 to 1 decimal place.', '8.6', rd('8.63', 1) == D('8.6'))
P(r'Round 3.176 to 2 decimal places.', '3.18', rd('3.176', 2) == D('3.18'))
P(r'Estimate $62\times 29$.\par\vspace{8pt}\blk\,$\times$\,\blk\,$=$\,\blk', r'$60\times 30=1{,}800$', sf(62, 1) * sf(29, 1) == 1800)
P(r'Circle the significant figures. How many are there?\par\vspace{10pt}\hspace*{2em}{\Huge 0.0306}', '3 (the digits 3, 0, 6)', len(str(int(D('0.0306') * 10**4))) == 3)
P(r'Round 5,283 to:\par\vspace{8pt}1 significant figure \blkl\par\vspace{8pt}2 significant figures \blkl', '5,000; 5,300', sf(5283, 1) == 5000 and sf(5283, 2) == 5300)
P(r'Round 47,650 to 2 significant figures.', '48,000', sf(47650, 2) == 48000)
P(r'Round 0.03482 to 2 significant figures.', '0.035', sf('0.03482', 2) == D('0.035'))
M(r'Kunle rounded 3,487 to 1 significant figure and wrote 3. What went wrong? Write the correct answer.', 'The zeros must keep the size of the number: 3,000', sf(3487, 1) == 3000)
W(r'A school buys 48 chairs at \naira 6,150 each. Estimate the cost.', r'$50\times 6{,}000$: about \naira 300,000', sf(48, 1) * sf(6150, 1) == 300000)
W(r'Light goes 299,792 km in 1 second. Round this to 2 significant figures.', '300,000 km', sf(299792, 2) == 300000)
X(r'Round 4.37 to 1 decimal place.', '4.4', rd('4.37', 1) == D('4.4'))
X(r'Estimate $71\times 38$.', r'$70\times 40=2{,}800$', sf(71, 1) * sf(38, 1) == 2800)
X(r'Round 6,829 to 2 significant figures.', '6,800', sf(6829, 2) == 6800)
