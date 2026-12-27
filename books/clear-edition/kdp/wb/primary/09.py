from api import *

# pictures and small helpers for this chapter
D = Q  # D('0.35') is an exact decimal
def fig(s): return r'\par\vspace{7pt}' + s + r'\par'
def tz(s, o=''): return r'\begin{tikzpicture}[font=\small,baseline=(current bounding box.center)%s]' % (',' + o if o else '') + s + r'\end{tikzpicture}'
def dl(labels, dots={}, n=10, W=6.3):
    """number line with n steps; labels and dots = {step: text}"""
    u = W / n
    s = r'\draw[semithick,<->,>=Stealth] (-.35,0)--(%.3f,0);' % (W + .35) + ''.join(r'\draw (%.3f,.1)--(%.3f,-.1);' % (i * u, i * u) for i in range(n + 1))
    s += ''.join(r'\draw[thick] (%.3f,.17)--(%.3f,-.17) node[below]{%s};' % (i * u, i * u, t) for i, t in labels.items())
    return tz(s + ''.join(r'\fill (%.3f,0) circle (.12) node[above=4pt]{%s};' % (i * u, t) for i, t in dots.items()))
def parts(n, k, top='', bot='', txt='', w=.62, h=.7):
    """bar of n equal parts, the first k shaded"""
    s = ''.join(r'\draw[thick,fill=%s] (%.3f,0) rectangle ++(%.3f,%.2f) node[midway]{%s};' % ('black!22' if i < k else 'white', i * w, w, h, txt) for i in range(n))
    if top: s += r'\draw[decorate,decoration={brace,amplitude=5pt}] (0,%.2f)--(%.3f,%.2f) node[midway,above=5pt]{%s};' % (h + .08, n * w, h + .08, top)
    if bot: s += r'\node[below] at (%.3f,-.02) {%s};' % (n * w / 2, bot)
    return tz(s)
def notes(*v):
    return tz(''.join(r'\draw[thick,fill=black!7,rounded corners=2pt] (%.2f,%.2f) rectangle ++(2,.95);\draw[black!50] (%.2f,%.2f) rectangle ++(1.82,.77);\node[font=\sffamily\bfseries] at (%.2f,%.2f) {%s};' % (2.2 * (i % 3), -1.1 * (i // 3), 2.2 * (i % 3) + .09, -1.1 * (i // 3) + .09, 2.2 * (i % 3) + 1, -1.1 * (i // 3) + .475, r'\naira ' + str(t) if t else '') for i, t in enumerate(v)))
def meter(s): return tz(''.join(r'\draw[thick,fill=black!7] (%.2f,0) rectangle ++(.6,.75) node[midway,font=\sffamily\large]{%s};' % (.6 * i, c) for i, c in enumerate(s)))

T('09-01')
R(r'Add the prices to find the \textbf{total}. Change = money paid $-$ total. \mbox{\naira 1 = 100 kobo.}')
F(r'Ngozi buys a pen for \naira 350 and a book for \naira 420. Ngozi pays \naira 1,000. Find the change.', [
 (r'350+420=\blk', 'Add the prices.'),
 (r'1{,}000-\blk=\blk', 'Money paid take away total'),
 (r'\blk+\blk=1{,}000', 'Check: total and change make the money paid.')], ['770', '770', '230', '770', '230'])
P(r'How much money is this?' + fig(notes(500, 200, 50)), r'\naira 750', 500 + 200 + 50 == 750)
P(r'Make \naira 130 with three notes. Write on the notes.' + fig(notes('', '', '')), r'\naira 100, \naira 20 and \naira 10', 100 + 20 + 10 == 130)
P(r'Change a \naira 500 note into \naira 100 notes. How many?', '5 notes', 500 / 100 == 5)
P(r'Fill in the boxes.\par\vspace{8pt}\naira 6.40 $=$ \blk\;kobo\par\vspace{10pt}1,250 kobo $=$ \naira \blk', r'640 kobo; \naira 12.50', D('6.40') * 100 == 640 and Q(1250, 100) == D('12.50'))
P(r'A drink costs \naira 135. You pay \naira 200. Count up to find the change.' + fig(dl({0: '135', 1: '140', 4: '200'}, n=4, W=5.6)) + r'\vspace{5pt}change \blk', r'\naira 65 (5 and 60)', 200 - 135 == 65 == 5 + 60)
P(r'How much is the change?' + fig(tz(r'\draw[thick,fill=black!25] (0,0) rectangle (3.9,.8) node[midway]{bread \naira 600};\draw[thick,fill=black!10] (3.9,0) rectangle (4.875,.8) node[midway]{150};\draw[thick] (4.875,0) rectangle (6.5,.8) node[midway]{?};\draw[decorate,decoration={brace,amplitude=5pt}] (0,.88)--(6.5,.88) node[midway,above=5pt]{paid \naira 1,000};\node[below] at (4.39,0) {egg};')), r'\naira 250', 1000 - 600 - 150 == 250)
P(r'Ali buys 3 pencils at \naira 80 each. Ali pays with a \naira 500 note. Find the change.', r'\naira 260', 500 - 3 * 80 == 260)
P(r'Which is more: \naira 3.05 or 350 kobo?', r'350 kobo (\naira 3.05 is 305 kobo)', D('3.05') * 100 == 305 < 350)
M(r'Sugar costs \naira 320 and tea costs \naira 150. Efe pays \naira 1,000. Efe says, ``My change is \naira 470.\kern1pt\textquotedblright\ What went wrong? Write the correct answer.', r'\naira 470 is the total, not the change. $1{,}000-470=530$. The change is \naira 530.', 320 + 150 == 470 and 1000 - 470 == 530)
W(r'A seller gives you 6 oranges at \naira 70 each. You pay \naira 500. How much change do you get?', r'\naira 80', 500 - 6 * 70 == 80)
W(r'In 1973 Nigeria changed its money. One old pound became 2 naira. How many naira did a person get for 35 old pounds?', r'\naira 70', 35 * 2 == 70)
X(r'How many kobo are in \naira 8?', '800 kobo', 8 * 100 == 800)
X(r'A pen costs \naira 85. You pay \naira 100. Find the change.', r'\naira 15', 100 - 85 == 15)
X(r'Add \naira 275 and \naira 150.', r'\naira 425', 275 + 150 == 425)

T('09-02')
R(r'Profit = SP $-$ CP. Loss = CP $-$ SP. Percent profit or loss is always a part of the \textbf{cost price}.')
F(r'A cup costs a trader \naira 500. The trader sells it for \naira 650. Find the percent profit.', [
 (r'650-500=\blk', 'Find the profit.'),
 (r'\dfrac{\blk}{500}\times 100=\blk', 'Profit over cost price, times 100'),
 (r'\blk\%\text{ profit}', 'Write the answer.')], ['150', '150', '30', '30'])
CMP = lambda a, la, b, lb: tz(r'\node[left] at (0,.35) {CP};\draw[thick,fill=black!10] (0,0) rectangle (%s,.7) node[midway]{\naira %s};\node[left] at (0,-.75) {SP};\draw[thick,fill=black!25] (0,-1.1) rectangle (%s,-.4) node[midway]{\naira %s};' % (a, la, b, lb))
P(r'Profit or loss? How much?' + fig(CMP(4, '1,200', 5, '1,500')), r'Profit \naira 300', 1500 - 1200 == 300)
P(r'Profit or loss? How much?' + fig(CMP(5, '1,000', 3.75, '750')), r'Loss \naira 250', 1000 - 750 == 250)
P(r'CP \naira 640, SP \naira 815. Find the profit.', r'\naira 175', 815 - 640 == 175)
P(r'Uche buys 15 pencils for \naira 1,200. Uche sells them at \naira 100 each. Find the profit.', r'\naira 300', 15 * 100 - 1200 == 300)
P(r'CP \naira 1,000, SP \naira 1,400. Find the percent profit.', r'40\%', Q(1400 - 1000, 1000) * 100 == 40)
P(r'CP \naira 3,000, SP \naira 2,700. Find the percent loss.', r'10\%', Q(3000 - 2700, 3000) * 100 == 10)
P(r'CP \naira 7,000, profit 10\%. Find SP.', r'\naira 7,700', 7000 * Q(110, 100) == 7700)
P(r'A mat is sold for \naira 4,800. The profit is 20\%. Find the cost price.' + fig(parts(6, 5, r'SP \naira 4,800', r'each part is 20\%; the grey parts are CP', w=1.05)), r'\naira 4,000 (each part is \naira 800)', 4000 * Q(120, 100) == 4800)
M(r'\lineskiplimit=2pt\lineskip=5pt CP is \naira 600 and SP is \naira 750. Hassan wrote: $\dfrac{150}{750}\times 100=20\%$ profit. What went wrong? Write the correct answer.', r'Put the profit over the cost price: $\frac{150}{600}\times 100=25\%$', Q(750 - 600, 600) * 100 == 25)
W(r'A farmer pays \naira 24,000 for chicks and \naira 36,000 for feed. The farmer sells 20 hens at \naira 4,000 each. Find the profit.', r'\naira 20,000', 20 * 4000 - 24000 - 36000 == 20000)
W(r'A trader buys 50 tomatoes for \naira 4,000. Five are bad. The trader sells the rest at \naira 100 each. Find the profit.', r'\naira 500', (50 - 5) * 100 - 4000 == 500)
X(r'CP \naira 90, SP \naira 120. Find the profit.', r'\naira 30', 120 - 90 == 30)
X(r'CP \naira 200, SP \naira 150. Find the percent loss.', r'25\%', Q(200 - 150, 200) * 100 == 25)
X(r'CP \naira 500, profit 10\%. Find the selling price.', r'\naira 550', 500 * Q(110, 100) == 550)

T('09-03')
R(r'Find the percent of the marked price. That is the \textbf{discount}. Take it away to find the price paid.')
F(r'A lamp is marked \naira 4,000. The discount is 35\%. Find the price paid.', [
 (r'10\%=\blk', r'$4{,}000\div 10$'),
 (r'30\%=\blk,\quad 5\%=\blk', '3 lots of 10 percent. Half of 10 percent.'),
 (r'\text{discount}=\blk', 'Add 30 percent and 5 percent.'),
 (r'4{,}000-\blk=\blk', 'Take the discount away.')], ['400', '1,200', '200', '1,400', '1,400', '2,600'])
P(r'Each part is 10\%. Cross out a discount of 20\%. Find the price paid.' + fig(parts(10, 0, r'marked \naira 6,000')), r'\naira 4,800 (each part is \naira 600)', 6000 * Q(80, 100) == 4800)
P(r'The white part is off. What percent is off? Find the price paid.' + fig(parts(4, 3, r'marked \naira 2,000', w=1.6)), r'25\%; \naira 1,500', 2000 * Q(3, 4) == 1500 and Q(1, 4) * 100 == 25)
P(r'A radio is marked \naira 9,000. The discount is 10\%. Find the price paid.', r'\naira 8,100', 9000 * Q(90, 100) == 8100)
P(r'Find 5\% off a price of \naira 1,200.', r'\naira 1,140', 1200 * Q(95, 100) == 1140)
P(r'A fan marked \naira 8,000 is sold for \naira 6,800. Find the percent discount.', r'15\%', Q(8000 - 6800, 8000) * 100 == 15)
P(r'Find 6\% commission on sales of \naira 70,000.', r'\naira 4,200', 70000 * Q(6, 100) == 4200)
P(r'After a discount of 20\%, shoes cost \naira 12,000. Find the marked price.' + fig(parts(5, 4, 'marked price', r'the 4 grey parts are \naira 12,000', w=1.25)), r'\naira 15,000 (each part is \naira 3,000)', 15000 * Q(80, 100) == 12000)
P(r'A bag is marked \naira 5,000. The shop takes off 10\%, then 20\% of the new price. Find the price paid.', r'\naira 4,500, then \naira 3,600', 5000 * Q(9, 10) == 4500 and 4500 * Q(8, 10) == 3600)
M(r'A shirt is marked \naira 3,000. The discount is 20\%. Joy says, ``I pay \naira 600.\kern1pt\textquotedblright\ What went wrong? Write the correct answer.', r'\naira 600 is the discount. Take it away: $3{,}000-600=2{,}400$. Joy pays \naira 2,400.', 3000 * Q(20, 100) == 600 and 3000 - 600 == 2400)
W(r'Kemi earns \naira 25,000 a month and 4\% of all sales. This month the sales are \naira 600,000. Find Kemi\textquoteright s pay.', r'\naira 49,000', 25000 + 600000 * Q(4, 100) == 49000)
W(r'A ball is marked \naira 4,000 in two shops. Shop A takes \naira 500 off. Shop B takes 15\% off. Which is cheaper? By how much?', r'Shop B, by \naira 100', (4000 - 500) - 4000 * Q(85, 100) == 100)
X(r'Find 10\% off \naira 650.', r'\naira 585', 650 * Q(9, 10) == 585)
X(r'Find 5\% commission on sales of \naira 20,000.', r'\naira 1,000', 20000 * Q(5, 100) == 1000)
X(r'A cap is \naira 400. It is 25\% off. Find the price paid.', r'\naira 300', 400 * Q(3, 4) == 300)

T('09-04')
R(r'Find the interest for \textbf{1 year}. Multiply by the number of years. \; Amount = principal + interest.')
F(r'You save \naira 8,000 at 5\% simple interest for 3 years. Find the interest and the amount.', [
 (r'\dfrac{5}{100}\times 8{,}000=\blk', 'Interest for 1 year'),
 (r'3\times\blk=\blk', 'Interest for 3 years'),
 (r'8{,}000+\blk=\blk', 'Amount: add the principal and the interest.')], ['400', '400', '1,200', '1,200', '9,200'])
P(r'The rate is 10\% each year. Shade 1 year\textquoteright s interest. Find the interest for 3 years.' + fig(parts(10, 0, r'principal \naira 4,000')), r'1 part shaded, \naira 400; 3 years: \naira 1,200', 4000 * Q(1, 10) == 400 and 3 * 400 == 1200)
P(r'Shade 9 months. What fraction of a year is it?' + fig(parts(12, 0, '1 year = 12 months', w=.54)), r'9 parts shaded; $\frac{3}{4}$ year', Q(9, 12) == Q(3, 4))
P(r'\naira 3,000 at 4\% for 2 years. Find the interest.', r'\naira 240', Q(3000 * 4 * 2, 100) == 240)
P(r'\naira 7,000 at 6\% for 5 years. Find the interest.', r'\naira 2,100', Q(7000 * 6 * 5, 100) == 2100)
P(r'\naira 20,000 at 3\% for 4 years. Find the amount.', r'\naira 22,400', 20000 + Q(20000 * 3 * 4, 100) == 22400)
P(r'\naira 24,000 at 5\% for 6 months. Find the interest.', r'\naira 600', 24000 * Q(5, 100) * Q(6, 12) == 600)
P(r'\naira 4,000 earns \naira 480 in 2 years. Find the rate.', r'6\% each year', Q(480, 2) / 4000 * 100 == 6)
P(r'How long does it take \naira 5,000 to earn \naira 1,000 at 4\%?', '5 years', 1000 / (5000 * Q(4, 100)) == 5)
M(r'\lineskiplimit=2pt\lineskip=5pt Find the interest on \naira 10,000 at 6\% for 6 months. Ayo wrote: $\dfrac{10{,}000\times 6\times 6}{100}=3{,}600$. What went wrong? Write the correct answer.', r'6 months is half a year, not 6 years. One year is \naira 600, so 6 months is \naira 300.', 10000 * Q(6, 100) * Q(1, 2) == 300)
W(r'A farmer borrows \naira 60,000 to buy seeds. The rate is 9\% for 2 years. How much does the farmer pay back?', r'\naira 70,800', 60000 + Q(60000 * 9 * 2, 100) == 70800)
W(r'12 people in a savings club save \naira 5,000 each. The bank pays 5\% for 1 year. How much interest do they get in all?', r'\naira 3,000', 12 * 5000 * Q(5, 100) == 3000)
X(r'Find the interest on \naira 2,000 at 10\% for 1 year.', r'\naira 200', 2000 * Q(10, 100) == 200)
X(r'Find the simple interest on \naira 1,000 at 6\% for 4 years.', r'\naira 240', Q(1000 * 6 * 4, 100) == 240)
X(r'Write 3 months as a fraction of a year.', r'$\frac{1}{4}$ year', Q(3, 12) == Q(1, 4))

T('09-05')
R(r'Total paid = deposit + all the installments. \; Units used = new reading $-$ old reading.')
F(r'A radio costs \naira 20,000 cash. Or pay a deposit of \naira 8,000 and 5 payments of \naira 3,000. How much more is the second way?', [
 (r'5\times 3{,}000=\blk', 'All the installments'),
 (r'8{,}000+\blk=\blk', 'Add the deposit.'),
 (r'\blk-20{,}000=\blk', 'Take away the cash price.')], ['15,000', '15,000', '23,000', '23,000', '3,000'])
P(r'How many units were used?' + fig(r'old\enspace ' + meter('1740') + r'\par\vspace{6pt}new\enspace ' + meter('1865')), '125 units', 1865 - 1740 == 125)
P(r'Each white part is \naira 800. Find the total paid.' + fig(tz(r'\draw[thick,fill=black!22] (0,0) rectangle (3,.75) node[midway]{deposit 4,000};\foreach \i in {0,...,4}\draw[thick] (3+.6*\i,0) rectangle ++(.6,.75);\draw[decorate,decoration={brace,amplitude=5pt}] (0,.83)--(6,.83) node[midway,above=5pt]{total};')), r'\naira 8,000', 4000 + 5 * 800 == 8000)
P(r'Find a 20\% deposit on \naira 45,000.', r'\naira 9,000', 45000 * Q(20, 100) == 9000)
P(r'A bed costs \naira 64,000. The deposit is \naira 16,000. The rest is paid in 6 equal parts. Find each one.', r'\naira 8,000', Q(64000 - 16000, 6) == 8000)
P(r'A pack of 8 pens costs \naira 1,120. One pen alone costs \naira 160. How much do you save on each pen in the pack?', r'\naira 20', 160 - Q(1120, 8) == 20)
P(r'A~meter read 3,215. Now it reads 3,305. One unit costs \naira 72. Find the bill.', r'\naira 6,480', (3305 - 3215) * 72 == 6480)
P(r'Fill in this bill.\par\vspace{6pt}{\normalsize\renewcommand{\arraystretch}{1.6}\begin{tabular}{|l|p{1.7cm}|}\hline 2 kg beans at \naira 1,600 & \\\hline 3 loaves at \naira 1,100 & \\\hline 1 soap at \naira 450 & \\\hline\textbf{Total} & \\\hline\end{tabular}}', r'\naira 3,200; \naira 3,300; \naira 450; total \naira 6,950', 2 * 1600 == 3200 and 3 * 1100 == 3300 and 3200 + 3300 + 450 == 6950)
P(r'A chair costs \naira 8,000 before VAT. Use a VAT rate of 7.5\%. Find the total price.', r'\naira 8,600', 8000 * (1 + D('0.075')) == 8600)
M(r'A~meter read 2,400. Now it reads 2,460. One unit costs \naira 70. Zara wrote: $2{,}460\times 70=172{,}200$. What went wrong? Write the correct bill.', r'Pay only for the units used: $2{,}460-2{,}400=60$ and $60\times 70=4{,}200$. The bill is \naira 4,200.', (2460 - 2400) * 70 == 4200)
W(r'A TV costs \naira 150,000 cash. Or pay a 20\% deposit and 10 payments of \naira 13,500. How much more is the second way?', r'\naira 15,000', 150000 * Q(20, 100) + 10 * 13500 - 150000 == 15000)
W(r'A fan uses 1 unit of power in 20 hours. It runs 10 hours a day for 30 days. One unit costs \naira 70. What does this cost?', r'15 units; \naira 1,050', Q(10 * 30, 20) * 70 == 1050)
X(r'A~meter read 640. Now it reads 715. How many units were used?', '75 units', 715 - 640 == 75)
X(r'Deposit \naira 500, then 4 payments of \naira 200. Find the total.', r'\naira 1,300', 500 + 4 * 200 == 1300)
X(r'12 eggs cost \naira 1,800. Find the price of 1 egg.', r'\naira 150', Q(1800, 12) == 150)

T('09-06')
R(r'Savings = income $-$ all the expenses. Plan what to give and save first. Then spend what is left.')
F(r'A family\textquoteright s income is \naira 70,000. Food is \naira 28,000, rent \naira 18,000 and transport \naira 9,000. How much do they save?', [
 (r'28{,}000+18{,}000=\blk', 'Food and rent'),
 (r'\blk+9{,}000=\blk', 'Add transport. This is all the expenses.'),
 (r'70{,}000-\blk=\blk', 'Income take away expenses')], ['46,000', '46,000', '55,000', '55,000', '15,000'])
P(r'Write G on 10\% to give. Write S on 30\% to save. Shade the rest to spend. How much is saved?' + fig(parts(10, 0, r'\naira 6,000')), r'1 G, 3 S, 6 shaded; \naira 1,800 is saved', 6000 * Q(30, 100) == 1800 and 10 - 1 - 3 == 6)
P(r'How much is saved?' + fig(tz(r'\draw[thick,fill=black!25] (0,0) rectangle (2.88,.75) node[midway]{\naira 18,000};\draw[thick,fill=black!10] (2.88,0) rectangle (4.8,.75) node[midway]{\naira 12,000};\draw[thick] (4.8,0) rectangle (6.4,.75) node[midway]{?};\draw[decorate,decoration={brace,amplitude=5pt}] (0,.83)--(6.4,.83) node[midway,above=5pt]{income \naira 40,000};')), r'\naira 10,000', 40000 - 18000 - 12000 == 10000)
P(r'Tunde has \naira 5,000. Tunde spends \naira 1,750, \naira 900 and \naira 1,100. How much is left?', r'\naira 1,250', 5000 - 1750 - 900 - 1100 == 1250)
P(r'Earn \naira 50,000 and save 15\%. How much is saved?', r'\naira 7,500', 50000 * Q(15, 100) == 7500)
P(r'The circle shows a budget. The income is \naira 60,000. What percent is saved? How much is it?' + fig(tz(r'\fill[black!12] (0,0)--(-90:1.8) arc(-90:-162:1.8)--cycle;\fill[black!30] (0,0)--(162:1.8) arc(162:90:1.8)--cycle;\draw[thick] (0,0) circle (1.8);\foreach \a in {90,-90,-162,162}\draw[thick] (0,0)--(\a:1.8);\node[font=\footnotesize] at (0:.9) {Food 50\%};\node[align=center,font=\footnotesize] at (-126:1.15) {School\\20\%};\node at (126:1.15) {Save};\node[left] at (180:1.8) {Bus 10\%};')), r'20\%; \naira 12,000', (100 - 50 - 20 - 10) == 20 and 60000 * Q(20, 100) == 12000)
P(r'Save \naira 8,000 out of \naira 50,000. What percent is this?', r'16\%', Q(8000, 50000) * 100 == 16)
P(r'How many weeks does it take to save \naira 9,000 at \naira 750 a week?', '12 weeks', Q(9000, 750) == 12)
P(r'A bicycle costs \naira 45,000. Bola has \naira 9,000. Bola has 4 months. How much must Bola save each month?', r'\naira 9,000', Q(45000 - 9000, 4) == 9000)
M(r'Income is \naira 30,000. Food is \naira 12,000 and rent is \naira 8,000. Ada wrote: $30{,}000-12{,}000=18{,}000$ saved. What went wrong? Write the correct answer.', r'Ada forgot the rent. Take away both: $30{,}000-20{,}000=10{,}000$. The savings are \naira 10,000.', 30000 - 12000 - 8000 == 10000)
W(r'In the book of Genesis, Joseph stores one fifth of the harvest for the hungry years. How much is one fifth of 3,500 bags?', '700 bags', Q(3500, 5) == 700)
W(r'35 children give \naira 150 each to a clinic. The school adds \naira 2,750. How much is given in all?', r'\naira 8,000', 35 * 150 + 2750 == 8000)
X(r'Save \naira 600 a week for 9 weeks. Find the total.', r'\naira 5,400', 600 * 9 == 5400)
X(r'Income \naira 20,000, expenses \naira 16,500. Find the savings.', r'\naira 3,500', 20000 - 16500 == 3500)
X(r'Find 10\% of \naira 4,500 to give.', r'\naira 450', 4500 * Q(10, 100) == 450)
