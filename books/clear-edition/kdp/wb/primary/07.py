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
def parts(n, k, top='', bot='', txt='', w=.62, h=.7):
    """bar of n equal parts, the first k shaded"""
    s = ''.join(r'\draw[thick,fill=%s] (%.3f,0) rectangle ++(%.3f,%.2f) node[midway]{%s};' % ('black!22' if i < k else 'white', i * w, w, h, txt) for i in range(n))
    if top: s += r'\draw[decorate,decoration={brace,amplitude=5pt}] (0,%.2f)--(%.3f,%.2f) node[midway,above=5pt]{%s};' % (h + .08, n * w, h + .08, top)
    if bot: s += r'\node[below] at (%.3f,-.02) {%s};' % (n * w / 2, bot)
    return tz(s)

T('07-01')
R(r'Percent means \textbf{out of 100}. To change a fraction or a decimal to a percent, multiply by 100.')
F(r'Write $\dfrac{7}{25}$ as a percent.', [
 (r'100\div 25=\blk', 'One twenty-fifth is this many percent.'),
 (r'7\times\blk=\blk', 'Take 7 of them.'),
 (r'\dfrac{7}{25}=\blk\%', 'Write the answer.')], ['4', '4', '28', '28'])
P(r'What percent is shaded? What percent is not shaded?' + fig(hs(36)), r'36\%; 64\%', 100 - 36 == 64)
P(r'Shade 45\% of the square.' + fig(hs(0)), '4 full columns and 5 squares are shaded.', 45 == 4 * 10 + 5)
P(r'What percent is shaded?' + fig(r'\fbar[6.8]{4}{5}'), r'80\%', Q(4, 5) * 100 == 80)
P(r'Write 8\% as a decimal.', '0.08', Q(8, 100) == D('0.08'))
P(r'Write 60\% as a fraction in its simplest form.', r'$\frac{3}{5}$', Q(60, 100) == Q(3, 5))
P(r'Fill in the boxes.\par\vspace{8pt}$0.3=$ \blk\,\%\qquad $0.03=$ \blk\,\%', r'30\%; 3\%', D('0.3') * 100 == 30 and D('0.03') * 100 == 3)
P(r'Fill in the table.\par\vspace{6pt}{\renewcommand{\arraystretch}{1.9}\begin{tabular}{|c|c|c|}\hline fraction & decimal & percent\\\hline $\frac{1}{4}$ & & \\\hline & 0.9 & \\\hline & & 20\%\\\hline\end{tabular}}', r'$\frac{1}{4}$, 0.25, 25\%; \; $\frac{9}{10}$, 0.9, 90\%; \; $\frac{1}{5}$, 0.2, 20\%', Q(1, 4) == D('0.25') and D('0.9') == Q(9, 10) and Q(20, 100) == Q(1, 5) == D('0.2'))
P(r'Write in order, smallest first:\par\vspace{8pt}$\dfrac{3}{4}$, \; 0.7, \; 72\%', r'0.7, 72\%, $\frac{3}{4}$', D('0.7') < Q(72, 100) < Q(3, 4))
M(r'Bayo wrote $0.4=4\%$. What went wrong? Write the correct answer.', r'0.4 is 4 tenths, and that is 40 hundredths. $0.4=40\%$', D('0.4') * 100 == 40)
W(r'A clinic saw 50 babies. 43 of them had the vaccine. What percent is that?', r'86\%', Q(43, 50) * 100 == 86)
W(r'About 60\% of a grown-up\textquoteright s body is water. What percent is not water?', r'About 40\%', 100 - 60 == 40)
X(r'Write 0.9 as a percent.', r'90\%', D('0.9') * 100 == 90)
X(r'Write 15\% as a fraction in its simplest form.', r'$\frac{3}{20}$', Q(15, 100) == Q(3, 20))
X(r'Write $\frac{3}{4}$ as a percent.', r'75\%', Q(3, 4) * 100 == 75)

T('07-02')
R(r'Find 10\% first: divide by 10. Find 1\%: divide by 100. Then build the percent you need.')
F(r'Find 35\% of 60.', [
 (r'10\%=\blk', r'$60\div 10$'),
 (r'30\%=3\times\blk=\blk', '3 lots of 10 percent'),
 (r'5\%=\blk', 'Half of 10 percent'),
 (r'35\%=\blk', 'Add 30 percent and 5 percent.')], ['6', '6', '18', '3', '21'])
P(r'The bar is 70. What is one part? Shade 40\%. How much is 40\% of 70?' + fig(parts(10, 0, '70')), r'One part is 7; 40\% is 28 (4 parts).', Q(40, 100) * 70 == 28 and 70 / 10 == 7)
P(r'Shade 25\% of the bar. Find 25\% of 120.' + fig(parts(4, 0, '120', w=1.6)), '30 (1 part is shaded)', Q(25, 100) * 120 == 30)
P(r'Find 10\% of 460.\par\vspace{16pt}Find 1\% of 460.', '46; 4.6', Q(460, 10) == 46 and Q(460, 100) == D('4.6'))
P(r'Find 15\% of \naira 4,000.', r'\naira 600', Q(15, 100) * 4000 == 600)
P(r'Find 45\% of 80 kg.', '36 kg', Q(45, 100) * 80 == 36)
P(r'Find 3\% of 2,700.', '81', Q(3, 100) * 2700 == 81)
P(r'A school has 300 pupils. 55\% are girls. How many are boys?', '135 boys', Q(100 - 55, 100) * 300 == 135)
P(r'20\% of a number is 14. Fill the bar. Find the number.' + fig(parts(5, 1, 'the number', w=1.25)), '70 (each part is 14)', Q(20, 100) * 70 == 14)
M(r'Chidi says, ``To find 5\% of 200, divide by 5. It is 40.\kern1pt\textquotedblright\ What went wrong? Write the correct answer.', r'5\% is 5 out of 100, not one fifth. 10\% is 20, so 5\% is 10.', Q(5, 100) * 200 == 10)
W(r'A farmer plants 240 seeds. 85\% of them grow. How many grow?', '204 seeds', Q(85, 100) * 240 == 204)
W(r'A full phone battery holds 5,000 mAh. It is now at 30\%. How many mAh are left?', '1,500 mAh', Q(30, 100) * 5000 == 1500)
X(r'Find 10\% of 530.', '53', Q(10, 100) * 530 == 53)
X(r'Find 25\% of 48.', '12', Q(25, 100) * 48 == 12)
X(r'Find 30\% of 90.', '27', Q(30, 100) * 90 == 27)

T('07-03')
R(r'Increase: find the percent and \textbf{add} it. Decrease: \textbf{take it away}. $\text{Percent change}=\dfrac{\text{change}}{\text{original}}\times 100$')
F(r'Increase 300 by 12\%.', [
 (r'1\%=\blk', r'$300\div 100$'),
 (r'12\%=12\times\blk=\blk', '12 lots of 1 percent'),
 (r'300+\blk=\blk', 'Increase: add it on.')], ['3', '3', '36', '36', '336'])
P(r'Decrease 60 by 20\%. Write a number in each part. Cross out 20\%.' + fig(parts(5, 0, '60', w=1.25)), '48 (each part is 12)', 60 - Q(20, 100) * 60 == 48 and 60 / 5 == 12)
P(r'Increase 500 by 6\%.', '530', 500 * Q(106, 100) == 530)
P(r'Increase \naira 2,000 by 35\%.', r'\naira 2,700', 2000 * Q(135, 100) == 2700)
P(r'Decrease 900 by 5\%.', '855', 900 * Q(95, 100) == 855)
P(r'A bag costs \naira 7,500. It is 20\% off. Find the sale price.', r'\naira 6,000', 7500 * Q(80, 100) == 6000)
P(r'A number goes from 20 to 23. Find the percent increase.\par\vspace{8pt}$\dfrac{\blk}{\blk}\times 100=$', r'$\frac{3}{20}\times 100=15$; 15\% increase', Q(23 - 20, 20) * 100 == 15)
P(r'A number goes from 250 to 200. Find the percent decrease.', r'20\% decrease', Q(250 - 200, 250) * 100 == 20)
P(r'After a cut of 10\%, a fan costs \naira 18,000. Find the old price.' + fig(parts(10, 9, 'old price', r'the 9 grey parts are \naira 18,000')), r'\naira 20,000 (each part is \naira 2,000)', 20000 * Q(90, 100) == 18000)
M(r'\lineskiplimit=2pt\lineskip=5pt A number goes from 40 to 50. Amaka wrote: \; $\dfrac{10}{50}\times 100=20$, so the increase is 20\%. What went wrong? Write the correct answer.', r'Divide by the number at the start: $\frac{10}{40}\times 100=25$. The increase is 25\%.', Q(50 - 40, 40) * 100 == 25)
W(r'A young tree is 160 cm high. In one year its height goes up by 15\%. How high is it now?', '184 cm', 160 * Q(115, 100) == 184)
W(r'A clinic had 80 cases of malaria in June. More people used nets. In July it had 52. Find the percent decrease.', r'35\%', Q(80 - 52, 80) * 100 == 35)
X(r'Increase 50 by 10\%.', '55', 50 * Q(110, 100) == 55)
X(r'Decrease 120 by 25\%.', '90', 120 * Q(75, 100) == 90)
X(r'A number goes from 10 to 14. Find the percent increase.', r'40\%', Q(14 - 10, 10) * 100 == 40)

T('07-04')
R(r'More than 100\% is more than the whole. With two changes, take the second percent from the \textbf{new} amount.')
F(r'\naira 5,000 goes up by 20\%. Then it goes down by 10\%. Find the last amount.', [
 (r'20\%\text{ of }5{,}000=\blk', 'First change'),
 (r'5{,}000+\blk=\blk', 'The new amount'),
 (r'10\%\text{ of }6{,}000=\blk', 'Second change: use the new amount.'),
 (r'6{,}000-\blk=\blk', 'The last amount')], ['1,000', '1,000', '6,000', '600', '600', '5,400'])
P(r'Estimate the percent shaded. Then find it exactly.' + fig(r'\fbar[6.8]{5}{8}') + r'\vspace{6pt}about \blk\,\%\quad exactly \blk\,\%', r'About 60\%; 62.5\%', Q(5, 8) * 100 == D('62.5'))
P(r'Shade the glass so that it is about 75\% full.' + fig(tz(r'\draw[very thick] (0,2.6)--(0,0)--(1.7,0)--(1.7,2.6);\foreach \y/\t in {0/0,1.2/50,2.4/100}\draw (1.8,\y)--(2,\y) node[right]{\t\%};')), r'Shaded to half way between 50\% and 100\%', (50 + 100) / 2 == 75)
P(r'Estimate 51\% of 398.', r'50\% of 400: about 200', Q(50, 100) * 400 == 200 and near(D('0.51') * 398, 200, 4))
P(r'Estimate 9\% of \naira 7,050.', r'10\% of 7,000: about \naira 700', Q(10, 100) * 7000 == 700 and near(D('0.09') * 7050, 700, 70))
P(r'Find 200\% of 45.', '90', 2 * 45 == 90)
P(r'Draw more parts to show 150\%. Find 150\% of 24.' + fig(parts(2, 2, r'100\% is 24', w=1.7, txt='12')), '36 (one more part of 12)', Q(150, 100) * 24 == 36)
P(r'Fill in the boxes.\par\vspace{8pt}$2.3=$ \blk\,\%\par\vspace{10pt}$175\%=$ \blk\ as a decimal', r'230\%; 1.75', D('2.3') * 100 == 230 and Q(175, 100) == D('1.75'))
P(r'\naira 6,000 goes up by 50\%. Then it goes down by 50\%. Find the last amount.', r'\naira 9,000, then \naira 4,500', 6000 * Q(3, 2) == 9000 and 9000 * Q(1, 2) == 4500)
M(r'A price of \naira 200 goes up by 10\%. Then it goes down by 10\%. Yemi says, ``It is \naira 200 again.\kern1pt\textquotedblright\ What went wrong? Write the correct answer.', r'The second 10\% is 10\% of \naira 220, and that is \naira 22. The last price is \naira 198.', 200 * Q(110, 100) * Q(90, 100) == 198)
W(r'A tank holds 1,000 liters. It loses 10\% of its water each day. How much is left after 2 days?', '810 liters', 1000 * Q(9, 10)**2 == 810)
W(r'A baker sells 80 loaves on Monday. On Saturday the baker sells 250\% of that. How many loaves is that?', '200 loaves', Q(250, 100) * 80 == 200)
X(r'Find 300\% of 12.', '36', 3 * 12 == 36)
X(r'Write 1.6 as a percent.', r'160\%', D('1.6') * 100 == 160)
X(r'Estimate 48\% of 61.', 'About 30', Q(50, 100) * 60 == 30)
