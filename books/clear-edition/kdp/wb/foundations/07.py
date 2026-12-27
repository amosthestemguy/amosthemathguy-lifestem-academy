from api import *
import re
from decimal import Decimal, ROUND_HALF_UP
# ---- helpers: the question text and the check are made from the same string, e.g. '2_1/3*3' ('_' mixed number, ':' divide, '@' multiply with no sign)
TOK=r'(\d+)_(\d+)/(\d+)|(\d+)/(\d+)|(\d+\.\d+|\d+)|\^(\d+)|([*:+\-()@])'
OP={'*':r'\times ',':':r'\div ','+':'+','-':'-','(':r'\left(',')':r'\right)','@':''}
def fr(a,b): return rf'\dfrac{{{a}}}{{{b}}}'
def cm(s): return s if '.' in s else f'{int(s):,}'.replace(',','{,}')
def tex(s): return ''.join(m[1]+fr(m[2],m[3]) if m[1] else fr(m[4],m[5]) if m[4] else cm(m[6]) if m[6] else '^{'+m[7]+'}' if m[7] else OP[m[8]] for m in re.finditer(TOK,s))
def ev(s): return eval(''.join(f'(Q({m[2]},{m[3]})+{m[1]})' if m[1] else f'Q({m[4]},{m[5]})' if m[4] else f"Q('{m[6]}')" if m[6] else '**'+m[7] if m[7] else {':':'/','@':'*'}.get(m[8],m[8]) for m in re.finditer(TOK,s)))
def an(v,mode=''):
    v=Q(v); s='-' if v<0 else ''; w=abs(v); n,d=w.numerator,w.denominator
    if d==1: return f'${s}{n}$'
    mixed=f'{s}{n//d}{fr(n%d,d)}'
    return f'${s}{fr(n,d)}$' if n<d or mode=='f' else f'${mixed}$' if mode=='m' else f'${s}{fr(n,d)}={mixed}$'
def C(pre,s,ans,mode='',to=P): to(f'{pre} ${tex(s)}$.',an(ev(ans),mode),ev(s)==ev(ans))
def m(v,k=1000):
    v=Q(str(v)); g=v*k; assert g.denominator==1
    return rf'\ifng{{\naira {int(g):,}}}{{\$'+(f'{int(v):,}' if v.denominator==1 else f'{float(v):,.2f}')+'}'
S=r'\rule[-19pt]{0pt}{43pt}'
def D(v): return Q(str(v))
def ds(v,places=None):
    """a decimal in text"""
    v=D(v); d=Decimal(v.numerator)/Decimal(v.denominator); s=f'{d:,f}' if places is None else f'{d:,.{places}f}'
    return s.rstrip('0').rstrip('.') if '.' in s and places is None else s
def rd(v,p): v=D(v) if not isinstance(v,Q) else v; return Q(str((Decimal(v.numerator)/Decimal(v.denominator)).quantize(Decimal(1).scaleb(-p),ROUND_HALF_UP)))
def sf(v,n): v=D(v); return rd(v,n-1-Decimal(str(float(v))).adjusted())
def mm(v,k=1000):
    """money inside math"""
    return m(v,k).replace(',','{,}')
def dm(v,k=1000):
    """the bare number of dollars or naira, inside math"""
    v=D(v); g=v*k; assert g.denominator==1
    return rf'\ifng{{{int(g):,}}}{{{ds(v)}}}'.replace(',','{,}')
BL=r'\blkl'
def pie(parts,r=1.45):
    """parts = [(percent, grey, label)], drawn to scale, clockwise from the top"""
    a=90; o=r'\begin{tikzpicture}[font=\scriptsize]'
    for p,g,t in parts:
        e=a-3.6*p; o+=rf'\draw[semithick,fill=black!{g}](0,0)--({a:.2f}:{r}) arc[start angle={a:.2f},end angle={e:.2f},radius={r}]--cycle;\node[align=center] at ({(a+e)/2:.2f}:{.62*r:.3f}){{{t}}};'; a=e
    return o+r'\end{tikzpicture}'
def pc(new,old): return Q(D(new)-D(old))/D(old)*100

T('07-01',split=3)
R(r'Percent means “per hundred.” To remove the \% sign, divide by 100. To write a \% sign, multiply by 100.')
F(r'Write 28\% as a fraction in lowest terms.', [
 (S+r'28\%=\dfrac{28}{\blk}', r'Write the number over 100.'),
 (S+r'=\dfrac{28\div\blk}{100\div\blk}', r'Divide top and bottom by the GCF.'),
 (S+r'=\dfrac{\blk}{\blk}', r'Lowest terms.')], ['100','4','4','7','25'])
P(r'Write 62\% as a decimal.', '0.62', Q(62,100)==D('0.62'))
P(r'Write 7.5\% as a decimal.', '0.075', D('7.5')/100==D('0.075'))
P(r'Write $0.09$ as a percent.', r'9\%', D('0.09')*100==9)
P(r'Write $1.45$ as a percent.', r'145\%', D('1.45')*100==145)
P(r'Write $\dfrac{7}{20}$ as a percent.', r'35\%', Q(7,20)*100==35)
P(r'Write $\dfrac{7}{8}$ as a percent.', r'87.5\%', Q(7,8)*100==D('87.5'))
P(r'Write 64\% as a fraction in lowest terms.', r'$\dfrac{16}{25}$', Q(64,100)==Q(16,25))
P(r'Write 225\% as a fraction in lowest terms.', r'$\dfrac{9}{4}$', Q(225,100)==Q(9,4))
P(r'Write 37.5\% as a fraction in lowest terms.', r'$\dfrac{3}{8}$', D('37.5')/100==Q(3,8))
P(r'Order from least to greatest: \; $0.6,\;\dfrac{5}{8},\;61\%$', r'$0.6,\;61\%,\;\dfrac{5}{8}$', D('0.6')<Q(61,100)<Q(5,8))
M(r'\ifng{Aisha}{Alice} wrote $0.3=3\%$. What went wrong? Write the correct answer.', r'Move the point 2 places, not 1. $0.3=0.30=30\%$', D('0.3')*100==30)
W(r'About 21\% of the air is oxygen. Write this as a decimal and as a fraction.', r'0.21; $\dfrac{21}{100}$', Q(21,100)==D('0.21'))
W(r'\ifng{Amina}{Ana} scored 18 out of 25 on a test. Ben scored 70\%. Who had the higher score?', r'\ifng{Amina}{Ana} (72\%)', Q(18,25)*100==72>70)
X(r'Write 8\% as a decimal.', '0.08', Q(8,100)==D('0.08'))
X(r'Write $\dfrac{3}{25}$ as a percent.', r'12\%', Q(3,25)*100==12)
X(r'Write $0.55$ as a percent.', r'55\%', D('0.55')*100==55)

T('07-02',split=3)
R(r'part = percent $\times$ whole. \; \textbf{is} means $=$. \; \textbf{of} means $\times$. \; Write the percent as a decimal. The whole comes after “of.”')
F(r'36 is 45\% of what number?', [
 (r'36=\blk\times n', r'The number after “of” is unknown.'),
 (S+r'n=\dfrac{36}{\blk}', r'Divide both sides by the decimal.'),
 (r'n=\blk', r'Divide.'),
 (r'0.45\times\blk=36', r'Check your answer.')], ['0.45','0.45','80','80'])
assert 36/D('0.45')==80
P(r'What is 15\% of 60?', '9', D('0.15')*60==9)
P(r'What is 8.5\% of 400?', '34', D('0.085')*400==34)
P(r'What is 130\% of 70?', '91', D('1.3')*70==91)
P(r'14 is what percent of 56?', r'25\%', Q(14,56)*100==25)
P(r'27 is what percent of 90?', r'30\%', Q(27,90)*100==30)
P(r'50 is what percent of 40?', r'125\%', Q(50,40)*100==125)
P(r'33 is 55\% of what number?', '60', 33/D('0.55')==60)
P(r'9 is 6\% of what number?', '150', 9/D('0.06')==150)
P(r'30\% of a number is 24. What is 75\% of the same number?', '60', 24/D('0.3')*D('0.75')==60)
P(r'What percent of 3 hours is 27 minutes?', r'15\%', Q(27,180)*100==15)
M(r'30 is 60\% of what number? \ifng{Kelechi}{Kelly} worked out $0.60\times 30=18$. What went wrong? Write the correct answer.', r'30 is the part, not the whole. $30\div 0.60=50$', 30/D('0.6')==50)
W(r'About 60\% of the mass of an adult is water. An adult has a mass of 70 kg. How many kilograms are water?', '42 kg', D('0.6')*70==42)
W(r'A basketball player makes 36 of 48 free throws. What percent is that?', r'75\%', Q(36,48)*100==75)
X(r'What is 35\% of 120?', '42', D('0.35')*120==42)
X(r'16 is what percent of 64?', r'25\%', Q(16,64)*100==25)
X(r'28 is 40\% of what number?', '70', 28/D('0.4')==70)

T('07-03',split=3)
R(r'Add a tax, a tip or a markup. Subtract a discount. In one step: 8\% more is $\times\,1.08$. \; 25\% off is $\times\,0.75$.')
F(rf'Boots cost {m(80)}. They are 15\% off. Then 5\% tax is added. Find the final price.', [
 (r'100\%-15\%=\blk\%', r'15\% off: this percent is left to pay.'),
 (rf'0.85\times {dm(80)}={BL}', r'The sale price'),
 (r'100\%+5\%=\blk\%', r'Price and tax together.'),
 (rf'1.05\times {dm(68)}={BL}', r'The final price')], ['85',m(68),'105',m('71.40')])
assert D('0.85')*80==68 and D('1.05')*68==D('71.4')
P(rf'A radio costs {m(65)}. The sales tax rate is 8\%. Find the tax and the total.', rf'tax {m("5.20")}, total {m("70.20")}', D('0.08')*65==D('5.2') and D('1.08')*65==D('70.2'))
P(rf'A meal costs {m(54)}. Find a 15\% tip.', m('8.10'), D('0.15')*54==D('8.1'))
P(rf'A bag costs {m(75)}. It is 40\% off. Find the sale price.', m(45), D('0.6')*75==45)
P(rf'A shop buys a chair for {m(35)} and marks it up 60\%. Find the selling price.', m(56), D('1.6')*35==56)
P(rf'Find a 7\% commission on sales of {m(6200,100)}.', m(434,100), D('0.07')*6200==434)
P(rf'A {m(90)} coat is 30\% off. Then 10\% tax is added. Find the final price.', m('69.30'), D('0.7')*90*D('1.1')==D('69.3'))
P(rf'After a 35\% discount, shoes cost {m(52)}. Find the original price.', m(80), 52/D('0.65')==80)
P(rf'A price with 5\% tax included is {m(63)}. Find the price before tax.', m(60), 63/D('1.05')==60)
P(rf'A {m(50)} item is 20\% off. Then 20\% more is taken off the new price. Find the final price.', m(32), 50*D('0.8')**2==32)
P(rf'A salesperson earns {m(300,100)} plus 6\% of sales. The pay was {m(540,100)}. Find the sales.', m(4000,100), 300+D('0.06')*4000==540)
M(rf'After a 20\% discount, a shirt costs {m(40)}. \ifng{{Rukky}}{{Ruth}} found the original price like this: \; $1.20\times {dm(40)}={dm(48)}$. What went wrong? Write the correct answer.', rf'The 20\% is of the original price, not of {m(40)}. ${dm(40)}\div 0.80={dm(50)}$. It was {m(50)}.', D('0.8')*50==40 and D('0.8')*48!=40)
W(rf'Three friends have a meal that costs {m(60)}. They add a 20\% tip and share the total equally. How much does each friend pay?', m(24), D('1.2')*60/3==24)
W(rf'A pharmacy buys a thermometer for {m(15)} and marks it up 30\%. Find the selling price.', m('19.50'), D('1.3')*15==D('19.5'))
X(rf'A cap costs {m(45)}. It is 20\% off. Find the sale price.', m(36), D('0.8')*45==36)
X(rf'A toy costs {m(30)}. The tax rate is 10\%. Find the total.', m(33), D('1.1')*30==33)
X(rf'Find a 6\% commission on sales of {m(900)}.', m(54), D('0.06')*900==54)

T('07-04',split=3)
R(r'$\text{percent change}=\dfrac{\text{amount of change}}{\text{original}}\times 100\%$. \; Always divide by the \textbf{original} value.')
F(r'A number goes from 64 to 80. Find the percent change.', [
 (r'80-64=\blk', r'Amount of change'),
 (S+r'\dfrac{16}{\blk}=\blk', r'Divide by the original. Write a decimal.'),
 (r'0.25=\blk\%\text{ increase}', r'Write the decimal as a percent. It went up.')], ['16','64','0.25','25'])
assert pc(80,64)==25
P(r'Find the percent increase from 50 to 65.', r'30\%', pc(65,50)==30)
P(r'Find the percent increase from 150 to 168.', r'12\%', pc(168,150)==12)
P(r'Find the percent increase from 0.4 to 0.5.', r'25\%', pc('0.5','0.4')==25)
P(rf'A price goes from {m(80)} to {m(60)}. Find the percent decrease.', r'25\%', pc(60,80)==-25)
P(r'Find the percent decrease from 250 to 205.', r'18\%', pc(205,250)==-18)
P(r'Increase 120 by 35\%.', '162', D('1.35')*120==162)
P(r'Decrease 650 by 4\%.', '624', D('0.96')*650==624)
P(r'500 goes up 10\%. Then the new value goes down 10\%. Find the final value and the overall percent change.', r'495; 1\% decrease', 500*D('1.1')*D('0.9')==495 and pc(495,500)==-1)
P(r'A price rises 20\% and then falls 25\%. Find the overall percent change.', r'10\% decrease', D('1.2')*D('0.75')==D('0.9'))
P(r'After a 30\% decrease, a number is 84. Find the original number.', '120', 84/D('0.7')==120)
M(r'A value falls from 50 to 40. \ifng{Tomi}{Tina} worked out $\dfrac{10}{40}=25\%$. What went wrong? Write the correct answer.', r'Divide by the original, 50. $\dfrac{10}{50}=20\%$ decrease', pc(40,50)==-20)
W(r'A heart beats 70 times a minute at rest. After a run it beats 98 times a minute. Find the percent increase.', r'40\%', pc(98,70)==40)
W(r'The water in a well is 8 m deep. After a dry season it is 6.8 m deep. Find the percent decrease.', r'15\%', pc('6.8',8)==-15)
X(r'Find the percent increase from 25 to 30.', r'20\%', pc(30,25)==20)
X(r'Decrease 140 by 15\%.', '119', D('0.85')*140==119)
X(r'After a 25\% increase, a number is 75. Find the original number.', '60', 75/D('1.25')==60)

T('07-05',split=3)
R(r'\textbf{Simple:} $I=Prt$ and $A=P+I$. \; \textbf{Compounded annually:} $A=P(1+r)^t$. \; $r$ is a decimal. $t$ is in years.')
F(rf'Find the simple interest on {m(600)} at 5\% for 8 months.', [
 (S+r't=\dfrac{8}{\blk}=\dfrac{\blk}{3}\text{ year}', r'Change months to years. Simplify.'),
 (S+rf'I={dm(600)}\times\blk\times\dfrac{{2}}{{3}}', r'$I=Prt$. Write the rate as a decimal.'),
 (rf'I={BL}', r'Multiply.')], ['12','2','0.05',m(20)])
assert 600*D('0.05')*Q(8,12)==20
P(rf'Find the simple interest on {m(700,100)} at 6\% for 2 years.', m(84,100), 700*D('0.06')*2==84)
P(rf'Find the simple interest on {m(400,100)} at 9\% for 4 months.', m(12,100), 400*D('0.09')*Q(4,12)==12)
P(rf'{m(900,100)} earns 4\% simple interest for 5 years. Find the balance.', m(1080,100), 900*(1+D('0.04')*5)==1080)
P(rf'{m(2400,100)} earns 7.5\% simple interest for 2 years. Find the balance.', m(2760,100), 2400*(1+D('0.075')*2)==2760)
P(rf'{m(1500,100)} earns {m(180,100)} simple interest in 3 years. Find the rate.', r'4\%', 1500*D('0.04')*3==180)
P(rf'How long does it take {m(800,100)} to earn {m(240,100)} at 6\% simple interest?', '5 years', 800*D('0.06')*5==240)
P(rf'What principal earns {m(210,100)} in 2 years at 7\% simple interest?', m(1500,100), 1500*D('0.07')*2==210)
P(rf'{m(3000,100)} is invested at 4\% compounded annually. Find the balance after 2 years.', m('3244.80',100), 3000*D('1.04')**2==D('3244.8'))
P(rf'{m(4000,100)} is invested at 10\% compounded annually. Find the balance after 3 years and the interest earned.', rf'{m(5324,100)}; {m(1324,100)}', 4000*D('1.1')**3==5324)
P(rf'How long does it take {m(300,100)} to double at 4\% simple interest?', '25 years', 300*D('0.04')*25==300)
M(rf'\ifng{{Ladi}}{{Lucy}} found the simple interest on {m(500,100)} at 6\% for 6 months: \; ${dm(500,100)}\times 0.06\times 6={dm(180,100)}$. What went wrong? Write the correct answer.', rf'The time must be in years: $t=0.5$. The interest is {m(15,100)}.', 500*D('0.06')*D('0.5')==15)
W(rf'A farmer borrows {m(1200)} at 8\% simple interest for 9 months to buy seed. How much must the farmer pay back in all?', m(1272), 1200*(1+D('0.08')*Q(9,12))==1272)
W(rf'{m(2000,100)} is saved for 2 years. Which earns more: 5.2\% simple interest, or 5\% compounded annually? How much more?', rf'5.2\% simple interest, by {m(3,100)}', 2000*D('0.052')*2-(2000*D('1.05')**2-2000)==3)
X(rf'Find the simple interest on {m(300,100)} at 5\% for 4 years.', m(60,100), 300*D('0.05')*4==60)
X(rf'{m(200,100)} at 10\% compounded annually. Find the balance after 2 years.', m(242,100), 200*D('1.1')**2==242)
X(rf'{m(500,100)} earns {m(45,100)} simple interest in 3 years. Find the rate.', r'3\%', 500*D('0.03')*3==45)

T('07-06',split=3)
R(r'The whole circle is 100\% and $360\degree$. \; central angle = percent $\times\,360\degree$ \quad percent = angle $\div\,360\degree$ \quad amount = percent $\times$ total')
F(r'18 of the 40 trees in a park are palm trees. Find the percent and the central angle for a pie chart.', [
 (S+r'\dfrac{18}{\blk}=\blk', r'Amount over total. Write a decimal.'),
 (r'0.45=\blk\%', r'Write the decimal as a percent.'),
 (r'0.45\times 360\degree=\blk\degree', r'Multiply by $360\degree$.')], ['40','0.45','45','162'])
assert Q(18,40)==D('0.45') and D('0.45')*360==162
P(r'A sector is 30\% of a circle. Find its central angle.', r'$108\degree$', D('0.3')*360==108)
P(r'A sector is 17.5\% of a circle. Find its central angle.', r'$63\degree$', D('0.175')*360==63)
P(r'A $144\degree$ sector is what percent of the circle?', r'40\%', Q(144,360)*100==40)
P(r'A $81\degree$ sector is what percent of the circle?', r'22.5\%', Q(81,360)*100==D('22.5'))
P(r'500 people were asked a question. One sector is $72\degree$. How many people is that?', '100 people', Q(72,360)*500==100)
P(r'A $40\degree$ sector stands for 12 people. How many people are in the whole circle?', '108 people', Q(12*360,40)==108)
P(r'A farm has 600 animals. How many are there of each kind? Find each central angle.\\[3pt]'+pie([(45,12,r'Goats\\45\%'),(30,30,r'Cows\\30\%'),(25,0,r'Sheep\\25\%')]), r'goats 270, $162\degree$; cows 180, $108\degree$; sheep 150, $90\degree$', [Q(p*600,100) for p in (45,30,25)]==[270,180,150] and [Q(p*360,100) for p in (45,30,25)]==[162,108,90])
P(r'36 students chose a sport: football 15, basketball 9, running 12. Find each central angle. Draw the pie chart.\\[3pt]\begin{tikzpicture}\draw[semithick](0,0) circle[radius=1.45];\fill(0,0)circle[radius=1.4pt];\draw[semithick](0,0)--(0,1.45);\end{tikzpicture}', r'football $150\degree$, basketball $90\degree$, running $120\degree$', [Q(n*360,36) for n in (15,9,12)]==[150,90,120])
P(r'Three sectors fill a circle in the ratio $2:3:4$. Find the three angles.', r'$80\degree,\;120\degree,\;160\degree$', [Q(360*i,9) for i in (2,3,4)]==[80,120,160])
P(r'Two sectors measure $100\degree$ and $62\degree$. Together they are what percent of the circle?', r'45\%', Q(162,360)*100==45)
M(r'\ifng{Wale}{Will} says a sector for 20\% of a circle has a central angle of $20\degree$. What went wrong? Write the correct answer.', r'The whole circle is $360\degree$, not $100\degree$. $0.20\times 360\degree=72\degree$', D('0.2')*360==72)
W(r'In a group of 240 blood donors, 50\% have type O, 25\% type A, 20\% type B and 5\% type AB. How many donors have each type?', 'O 120, A 60, B 48, AB 12', [Q(p*240,100) for p in (50,25,20,5)]==[120,60,48,12])
W(r'A student sleeps 8 hours and is in school 6 hours each day. Find the two central angles on a pie chart of 24 hours.', r'sleep $120\degree$, school $90\degree$', Q(8*360,24)==120 and Q(6*360,24)==90)
X(r'A sector is 40\% of a circle. Find its central angle.', r'$144\degree$', D('0.4')*360==144)
X(r'A $90\degree$ sector is what percent of the circle?', r'25\%', Q(90,360)*100==25)
X(r'A $36\degree$ sector stands for 5 people. How many are in the whole circle?', '50 people', Q(5*360,36)==50)

T('07-07',split=3)
R(r'12\% more: $\times\,1.12$. \; 35\% less: $\times\,0.65$. \; Two changes: multiply by each multiplier in turn. \; To go back to the start, \textbf{divide}.')
F(rf'A {m(90)} jacket is 30\% off. A coupon takes 10\% more off the sale price. Find the price and the total percent off.', [
 (rf'0.70\times {dm(90)}={BL}', r'30\% off'),
 (rf'0.90\times {dm(63)}={BL}', r'Then 10\% off the \textbf{new} price'),
 (r'0.70\times 0.90=\blk=\blk\%', r'The percent you pay'),
 (r'100\%-63\%=\blk\%\text{ off}', r'It is not 40\% off.')], [m(63),m('56.70'),'0.63','63','37'])
assert D('0.7')*90==63 and 63*D('0.9')==D('56.7')
P(r'What percent of the bar is \textbf{not} shaded?\\[4pt]\begin{tikzpicture}[scale=.85]\fill[black!25](0,0) rectangle (4,.6);\foreach\i in{0,...,4}\draw[semithick](\i,0) rectangle (\i+1,.6);\end{tikzpicture}', r'20\%', Q(1,5)*100==20)
P(r'Round both numbers to estimate 21\% of 598.', 'about 120', D('0.2')*600==120)
P(r'Find 180\% of 50.', '90', D('1.8')*50==90)
P(r'Write 1.6 as a percent. Write 325\% as a decimal.', r'160\%; 3.25', D('1.6')*100==160 and Q(325,100)==D('3.25'))
P(r'Increase 360 by 15\%.', '414', D('1.15')*360==414)
P(r'Decrease 80 kg by 2.5\%.', '78 kg', D('0.975')*80==78)
P(rf'A price of {m(400)} rises by 25\%. Then the new price falls by 10\%. Find the final price.', m(450), 400*D('1.25')*D('0.9')==450)
P(r'A town has 20,000 people. It grows by 5\% each year. How many people after 2 years?', '22,050', 20000*D('1.05')**2==22050)
P(rf'After a 40\% rise, a price is {m(70)}. Find the first price.', m(50), 70/D('1.4')==50)
P(r'A price falls by 20\%. What percent rise brings it back?', r'25\%', 1/D('0.8')==D('1.25'))
M(r'\ifng{Chika}{Chloe} says: “A price rises 30\%. Then it falls 30\%. It is back at the start.” What went wrong? Find the overall percent change.', r'The 30\% fall is of a bigger price. $1.30\times 0.70=0.91$, a 9\% decrease', D('1.3')*D('0.7')==D('0.91'))
W(r'A colony of 800 bacteria grows by 50\% each hour. How many bacteria are there after 3 hours?', '2,700', 800*D('1.5')**3==2700)
W(r'A square garden has sides of 10 m. Each side is made 10\% longer. Find the percent increase in the area.', r'21\%', pc(11**2,10**2)==21)
X(r'Find 160\% of 45.', '72', D('1.6')*45==72)
X(r'200 rises by 10\%. Then it falls by 20\%. Find the final value.', '176', 200*D('1.1')*D('0.8')==176)
X(r'After a 20\% rise, a number is 108. Find the first number.', '90', 108/D('1.2')==90)

T('07-08',split=3)
R(r'Profit = SP $-$ CP. \; Loss = CP $-$ SP. \; Percent profit or loss: divide by the \textbf{cost price}, then multiply by 100\%.')
F(rf'A trader buys 60 mangoes for {m(24,500)}. 10 go bad. The rest are sold at {m("0.60",500)} each. Find the percent profit.', [
 (r'60-10=\blk\text{ mangoes sold}', r'Only the good ones are sold.'),
 (rf'50\times {dm("0.6",500)}={BL}', r'Selling price of all'),
 (rf'{dm(30,500)}-{dm(24,500)}={BL}', r'Profit'),
 (S+rf'\dfrac{{{dm(6,500)}}}{{{dm(24,500)}}}\times 100\%=\blk\%', r'Profit over cost price')], ['50',m(30,500),m(6,500),'25'])
assert 50*D('0.6')==30 and pc(30,24)==25
P(rf'CP {m(45)}, SP {m(58)}. Find the profit.', m(13), 58-45==13)
P(rf'CP {m(80)}, SP {m(68)}. Find the percent loss.', r'15\%', pc(68,80)==-15)
P(rf'CP {m(25)}, SP {m(32)}. Find the percent profit.', r'28\%', pc(32,25)==28)
P(rf'CP {m(60)}. Find SP for a profit of 45\%.', m(87), D('1.45')*60==87)
P(rf'CP {m(120)}. Find SP for a loss of 5\%.', m(114), D('0.95')*120==114)
P(rf'SP {m(84)}, profit 40\%. Find CP.', m(60), 84/D('1.4')==60)
P(rf'SP {m(68)}, loss 15\%. Find CP.', m(80), 68/D('0.85')==80)
P(rf'A shop buys 12 bottles of juice at {m(3)} each. It sells them all for {m(45)}. Find the percent profit.', r'25\%', pc(45,36)==25)
P(r'A store marks shoes 60\% above cost. Then it gives 25\% off the marked price. Find the percent profit.', r'20\%', D('1.6')*D('0.75')==D('1.2'))
P(rf'A shirt costs {m(30)} and sells for {m(48)}. Find the percent profit and the profit margin.', r'60\%; 37.5\%', pc(48,30)==60 and Q(18,48)*100==D('37.5'))
M(rf'CP is {m(40)} and SP is {m(50)}. \ifng{{Idris}}{{Isaac}} found the percent profit: \; $\dfrac{{{dm(10)}}}{{{dm(50)}}}\times 100\%=20\%$. What went wrong? Write the correct answer.', rf'Divide by the cost price, {m(40)}. The profit is 25\%.', pc(50,40)==25)
W(rf'A farmer spends {m(70)} on seed, {m(110)} on fertilizer and {m(60)} on workers. The crop sells for {m(360)}. Find the profit and the percent profit.', rf'{m(120)}; 50\%', 360-(70+110+60)==120 and pc(360,240)==50)
W(rf'A baker makes 80 loaves at a cost of {m("1.50",500)} each and sells 70 of them at {m("2.40",500)} each. The rest go stale. Find the percent profit.', r'40\%', pc(70*D('2.4'),80*D('1.5'))==40)
X(rf'CP {m(50)}, SP {m(65)}. Find the percent profit.', r'30\%', pc(65,50)==30)
X(rf'CP {m(90)}. Find SP for a loss of 20\%.', m(72), D('0.8')*90==72)
X(rf'SP {m(66)}, profit 10\%. Find CP.', m(60), 66/D('1.1')==60)

T('07-09',split=3)
R(r'Each year, multiply by the same multiplier. \; Value after $n$ years = first value $\times\,(\text{multiplier})^{n}$. \; Loses 10\%: 0.90. \; Gains 5\%: 1.05.')
F(rf'A tractor costs {m(24000)}. It loses 15\% of its value each year. Find its value after 2 years.', [
 (r'100\%-15\%=\blk\%', r'The percent that is left'),
 (r'\text{multiplier}=\blk', r'Divide by 100.'),
 (rf'0.85\times {dm(24000)}={BL}', r'After year 1'),
 (rf'0.85\times {dm(20400)}={BL}', r'After year 2: 15\% of the \textbf{new} value is lost.')], ['85','0.85',m(20400),m(17340)])
assert D('0.85')*24000==20400 and D('0.85')*20400==17340
P(r'Write the multiplier for a loss of 18\% a year.', '0.82', 1-Q(18,100)==D('0.82'))
P(r'Write the multiplier for a gain of 6.5\% a year.', '1.065', 1+D('6.5')/100==D('1.065'))
P(rf'A phone worth {m(600)} loses 25\% in a year. Find its value after 1 year.', m(450), D('0.75')*600==450)
P(rf'A machine worth {m(5000)} loses 20\% a year. Find its value after 2 years.', m(3200), D('0.8')**2*5000==3200)
P(rf'A printer worth {m(1000)} loses 30\% a year. Find its value after 3 years.', m(343), D('0.7')**3*1000==343)
P(rf'Land worth {m(8000)} gains 10\% a year. Find its value after 2 years.', m(9680), D('1.1')**2*8000==9680)
P(rf'A laptop costs {m(900)}. It loses 40\% in year 1 and 10\% in year 2. Find its value after 2 years.', m(486), 900*D('0.6')*D('0.9')==486)
P(r'A bus loses 30\% a year. What percent has it lost after 2 years?', r'51\%', 1-D('0.7')**2==D('0.51'))
P(r'A camera loses 25\% a year. After how many whole years is it first worth less than half?', '3 years', D('0.75')**2>Q(1,2)>D('0.75')**3)
P(rf'A car lost 20\% a year for 2 years. Now it is worth {m(6400)}. Find its first value.', m(10000), 6400/D('0.8')**2==10000)
M(r'A machine loses 10\% a year. \ifng{Bode}{Brian} says it has lost 30\% after 3 years. What went wrong? Write the correct answer.', r'Each year 10\% of the \textbf{new} value is lost. $0.90^3=0.729$, so it has lost 27.1\%.', 1-D('0.9')**3==D('0.271'))
W(r'A patient takes 200 mg of a medicine. The body clears 20\% of it each hour. How much is left after 3 hours?', '102.4 mg', 200*D('0.8')**3==D('102.4'))
W(rf'A house is worth {m(50000)}. It gains 4\% a year. Find its value after 2 years.', m(54080), 50000*D('1.04')**2==54080)
X(r'Write the multiplier for a loss of 35\% a year.', '0.65', 1-Q(35,100)==D('0.65'))
X(rf'{m(800)} loses 10\% a year. Find the value after 2 years.', m(648), 800*D('0.9')**2==648)
X(r'A value gains 20\% a year. What percent has it gained after 2 years?', r'44\%', D('1.2')**2==D('1.44'))

T('07-10',split=3)
R(r'Total paid = deposit + number of installments $\times$ each installment. \; Units used = reading now $-$ last reading. \; Bill = units $\times$ price + fixed charge.')
F(rf'A sofa costs {m(500)} cash. Or pay a 20\% deposit and 10 installments of {m(44)}. How much more is that?', [
 (rf'0.20\times {dm(500)}={BL}', r'The deposit'),
 (rf'10\times {dm(44)}={BL}', r'All the installments'),
 (rf'{dm(100)}+{dm(440)}={BL}', r'Total paid'),
 (rf'{dm(540)}-{dm(500)}={BL}', r'Take away the cash price.')], [m(100),m(440),m(540),m(40)])
assert D('0.2')*500+10*44==540
P(rf'Find a 10\% deposit on {m(350)}.', m(35), D('0.1')*350==35)
P(rf'A deposit of {m(60)} and 9 installments of {m(25)}. Find the total paid.', m(285), 60+9*25==285)
P(rf'The total is {m(480)}. The deposit is {m(80)}, then 8 equal installments. Find each installment.', m(50), Q(480-80,8)==50)
P(rf'A TV costs {m(400)} cash. Or pay a 25\% deposit and 10 installments of {m(36)}. What percent more is that?', r'15\%', pc(100+360,400)==15)
P(rf'A carton of 30 drinks costs {m(12)}. Transport costs {m(3)}. Find the cost of one drink.', m('0.50'), Q(15,30)==D('0.5'))
P(rf'A me{{}}ter read 3,280. Now it reads 3,420. One unit costs {m("0.15",500)}. Find the bill.', m(21,500), (3420-3280)*D('0.15')==21)
P(rf'A home uses 150 units at {m("0.20",400)} a unit. The fixed charge is {m(8,400)}. Find the bill.', m(38,400), 150*D('0.2')+8==38)
P(rf'A price is {m(132)} with VAT. Use a VAT rate of 10\%. Find the price before VAT.', m(120), 132/D('1.1')==120)
P(rf'A worker earns {m(30000,100)} a year. The first {m(12000,100)} is tax free. Use a tax rate of 15\% on the rest. Find the tax.', m(2700,100), D('0.15')*(30000-12000)==2700)
P(rf'Taxable income is {m(40000,100)}. Use a rate of 10\% on the first {m(25000,100)} and 20\% on the rest. Find the tax.', m(5500,100), D('0.1')*25000+D('0.2')*15000==5500)
M(rf'A me{{}}ter read 640. Now it reads 715. One unit costs {m("0.20",400)}. \ifng{{Garba}}{{Gary}} worked out the bill: \; $715\times {dm("0.2",400)}={dm(143,400)}$. What went wrong? Write the correct answer.', rf'Find the units used first: $715-640=75$. The bill is {m(15,400)}.', (715-640)*D('0.2')==15 and 715*D('0.2')==143)
W(rf'A motorcycle costs {m(1200)} cash. Or pay a 30\% deposit and 12 installments of {m(77)}. How much more is that? What percent more?', rf'{m(84)}; 7\%', D('0.3')*1200+12*77-1200==84 and Q(84,1200)*100==7)
W(rf'A 1,500-watt heater uses 1.5 units of electricity each hour. It runs 2 hours a day for 30 days. One unit costs {m("0.20",400)}. Find the cost.', m(18,400), D('1.5')*2*30*D('0.2')==18)
X(rf'Find a 30\% deposit on {m(250)}.', m(75), D('0.3')*250==75)
X(rf'Pay a deposit of {m(40)} and 5 installments of {m(12)}. Find the total.', m(100), 40+5*12==100)
X(r'A me{}ter read 815. Now it reads 902. How many units were used?', '87 units', 902-815==87)

T('07-11',split=3)
R(r'Savings = income $-$ total expenses. \; Time to reach a goal = money still needed $\div$ money saved each week. \; Give, then save, then spend what is left.')
F(rf'A worker earns {m(900)} a month. The worker gives 10\%, saves 25\% and spends the rest. Find each part.', [
 (rf'0.10\times {dm(900)}={BL}', r'Give'),
 (rf'0.25\times {dm(900)}={BL}', r'Save'),
 (r'100\%-10\%-25\%=\blk\%', r'The percent left to spend'),
 (rf'0.65\times {dm(900)}={BL}', r'Spend. Check: the three parts add up to the income.')], [m(90),m(225),'65',m(585)])
assert 90+225+585==900 and D('0.65')*900==585
P(rf'Income {m(750)}, expenses {m(610)}. Find the savings.', m(140), 750-610==140)
P(rf'\ifng{{Simi}}{{Simon}} has {m(50)} and spends {m(18)}, {m(13)} and {m(9)}. How much is left?', m(10), 50-18-13-9==10)
P(rf'You save {m(15)} a week. How much is that in 16 weeks?', m(240), 15*16==240)
P(rf'A family saves {m(60)} of an income of {m(480)}. What percent is that?', r'12.5\%', Q(60,480)*100==D('12.5'))
P(rf'\ifng{{Kunle}}{{Kai}} earns {m(80)}, gives 10\%, saves 20\% and spends the rest. Find each part.', rf'give {m(8)}, save {m(16)}, spend {m(56)}', [80*Q(p,100) for p in (10,20,70)]==[8,16,56])
P(rf'A family earns {m(2000,100)}. Food is 30\%, rent 35\% and transport 12\%. They save the rest. How much?', m(460,100), 2000*Q(100-30-35-12,100)==460)
P(rf'How many weeks does it take to save {m(135)} at {m(9)} a week?', '15 weeks', Q(135,9)==15)
P(rf'A bicycle costs {m(140)}. \ifng{{Ify}}{{Ian}} has {m(38)} and saves {m(12)} a week. How many weeks does it take?', '9 weeks (8.5, so round up)', math.ceil(Q(140-38,12))==9 and Q(102,12)==D('8.5'))
P(rf'A sewing machine costs {m(310)}. \ifng{{Bukky}}{{Becky}} has {m(60)} and 5 months left. How much must be saved each month?', m(50), Q(310-60,5)==50)
P(rf'On a pie chart of a budget, saving is a $36\degree$ sector. The income is {m(1500,100)}. How much is saved?', m(150,100), Q(36,360)*1500==150)
M(rf'A family earns {m(400)} and spends {m(300)}. \ifng{{Nkechi}}{{Nate}} says they save $\dfrac{{{dm(100)}}}{{{dm(300)}}}=33\frac{{1}}{{3}}\%$ of their income. What went wrong? Write the correct answer.', r'Divide by the income, not by the expenses. They save 25\%.', Q(400-300,400)*100==25)
W(rf'A farmer sells \ifng{{maize}}{{corn}} for {m(1200)}. Fertilizer costs {m(350)}, workers {m(280)} and transport {m(150)}. How much is left? What percent is that?', rf'{m(420)}; 35\%', 1200-350-280-150==420 and Q(420,1200)*100==35)
W(rf'A class wants to visit a science museum. The trip costs {m(540)}. The class has {m(180)} and 8 weeks left. How much must it save each week?', m(45), Q(540-180,8)==45)
X(rf'Income {m(640)}, expenses {m(480)}. What percent is saved?', r'25\%', Q(160,640)*100==25)
X(rf'How many weeks does it take to save {m(126)} at {m(14)} a week?', '9 weeks', Q(126,14)==9)
X(rf'You earn {m(70)} and give 10\%. How much do you give?', m(7), D('0.1')*70==7)
