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
def eq(l,r,v): return solve(Eq(l,r),x)==[v]
def rat(*v): g=math.gcd(*v); return tuple(i//g for i in v)
def share(t,*r): return tuple(Q(t)*i/sum(r) for i in r)

T('06-01',split=3)
R(r'Simplify a ratio like a fraction. Keep the order of the words. To share in a ratio: add the parts, divide to find 1 part, then multiply.')
F(rf'Share {m(72)} in the ratio $4:5$.', [
 (r'4+5=\blk\text{ parts}', r'Add the parts.'),
 (rf'{dm(72)}\div 9=\blkl', r'Find 1 part.'),
 (rf'4\times {dm(8)}=\blkl', r'First share: 4 parts.'),
 (rf'5\times {dm(8)}=\blkl', r'Second share: 5 parts.')], ['9',m(8),m(32),m(40)])
assert share(72,4,5)==(32,40)
P(r'Simplify $24:36$.', '$2:3$', rat(24,36)==(2,3))
P(r'Simplify $3.5:14$.', '$1:4$', rat(35,140)==(1,4))
P(r'A farm has 18 goats and 30 hens. Find the ratio of goats to hens.', '$3:5$', rat(18,30)==(3,5))
P(r'The same farm: 18 goats and 30 hens. Find the ratio of goats to all the animals.', '$3:8$', rat(18,18+30)==(3,8))
P(r'A bus goes 420 km in 6 hours. Find the unit rate.', '70 km per hour', Q(420,6)==70)
P(r'A heart beats 180 times in 2.5 minutes. Find the unit rate.', '72 beats per minute', 180/D('2.5')==72)
P(rf'A worker earns {m(96,100)} in 8 hours. Find the unit rate.', m(12,100)+' per hour', Q(96,8)==12)
P(rf'Which is the better buy: 5 kg of rice for {m("8.50")} or 8 kg for {m("12.80")}?', rf'8 kg for {m("12.80")} ({m("1.60")} per kg, not {m("1.70")})', D('8.5')/5==D('1.7') and D('12.8')/8==D('1.6'))
P(r'Share 48 kg of rice in the ratio $5:3$.', '30 kg and 18 kg', share(48,5,3)==(30,18))
P(r'A school has teachers and students in the ratio $2:45$. There are 270 students. How many teachers are there?', '12 teachers', Q(270,45)*2==12)
M(r'A class has 10 boys and 15 girls. \ifng{Lami}{Lily} wrote the ratio of boys to all students: \; $10:15=2:3$. What went wrong? Write the correct answer.', r'15 is the number of girls. All students: 25. $10:25=2:5$', rat(10,25)==(2,5))
W(r'A computer screen has width and height in the ratio $16:9$. The screen is 64 cm wide. How tall is it?', '36 cm', Q(64,16)*9==36)
W(r'Water is made of hydrogen and oxygen in the ratio $1:8$ by mass. How many grams of hydrogen are in 45 g of water?', '5 g', share(45,1,8)[0]==5)
X(r'Simplify $45:75$.', '$3:5$', rat(45,75)==(3,5))
X(r'A car goes 210 km in 3 hours. Find the unit rate.', '70 km per hour', Q(210,3)==70)
X(r'Share 56 in the ratio $3:4$.', '24 and 32', share(56,3,4)==(24,32))

T('06-02',split=3)
R(r'Cross multiply: if $\frac{a}{b}=\frac{c}{d}$, then $a\cdot d=b\cdot c$. Then divide. Put the same units in the same places on both sides.')
F(r'Solve: \; $\dfrac{4}{x-1}=\dfrac{6}{15}$', [
 (r'4\cdot\blk=6(x-1)', r'Cross multiply. Keep the parentheses.'),
 (r'60=6x-\blk', r'Distribute.'),
 (r'\blk=6x', r'Add 6 to both sides.'),
 (r'x=\blk', r'Divide both sides by 6.')], ['15','6','66','11'])
assert eq(4/(x-1),Rational(6,15),11)
P(r'Is $\dfrac{8}{10}=\dfrac{12}{15}$ a true proportion?', 'yes ($120=120$)', 8*15==120==10*12)
P(r'Is $\dfrac{5}{6}=\dfrac{9}{11}$ a true proportion?', r'no ($55\neq 54$)', 5*11==55 and 6*9==54)
P(r'Solve: \; $\dfrac{x}{5}=\dfrac{12}{20}$', '$x=3$', eq(x/5,Rational(12,20),3))
P(r'Solve: \; $\dfrac{7}{x}=\dfrac{21}{24}$', '$x=8$', eq(7/x,Rational(21,24),8))
P(r'Solve: \; $\dfrac{6}{11}=\dfrac{x}{44}$', '$x=24$', eq(x/44,Rational(6,11),24))
P(r'Solve: \; $\dfrac{8}{5}=\dfrac{x}{12}$', '$x=19.2$', eq(x/12,Rational(8,5),Rational(192,10)))
P(r'Solve: \; $\dfrac{x+4}{6}=\dfrac{7}{3}$', '$x=10$', eq((x+4)/6,Rational(7,3),10))
P(r'Solve: \; $\dfrac{x}{x+3}=\dfrac{4}{7}$', '$x=4$', eq(x/(x+3),Rational(4,7),4))
P(rf'5 notebooks cost {m("6.50")}. Write a proportion. What do 8 notebooks cost?', m('10.40'), D('6.5')/5*8==D('10.4'))
P(r'A 2 m pole has a 3 m shadow. At the same time a building has a 21 m shadow. How tall is the building?', '14 m', Q(2,3)*21==14)
M(r'\ifng{Tayo}{Tom} solved $\dfrac{3}{4}=\dfrac{x}{12}$ like this: \; $4+8=12$, so $x=3+8=11$. What went wrong? Write the correct answer.', r'Equal fractions are made by multiplying, not adding. $4x=36$, $x=9$', eq(x/12,Rational(3,4),9))
W(r'On a map, 3 cm stands for 12 km. Two villages are 8.5 cm apart on the map. How far apart are they?', '34 km', D('8.5')*12/3==34)
W(r'5 mL of a syrup holds 120 mg of medicine. A child needs 300 mg. How many \ifng{millilitres}{milliliters} is that?', '12.5 mL', Q(300*5,120)==D('12.5'))
X(r"Solve $\dfrac{x}{6}=\dfrac{35}{42}$.", "$x=5$", eq(x/6,Rational(35,42),5))
X(r'Solve $\dfrac{6}{x}=\dfrac{15}{20}$.', '$x=8$', eq(6/x,Rational(15,20),8))
X(r'Is $\dfrac{6}{7}=\dfrac{13}{15}$ a true proportion?', r'no ($90\neq 91$)', 6*15==90 and 7*13==91)

T('06-03',split=3)
R(r'Put the unit you want on \textbf{top}. Put the unit you have on the \textbf{bottom}, so it cancels.\\ 1 ft = 12 in \;\; 1 yd = 3 ft \;\; 1 mi = 5,280 ft \;\; 1 lb = 16 oz \;\; 1 gal = 4 qt \;\; 1 qt = 2 pt \;\; 1 pt = 2 c')
F(r'Convert 2 gal to cups.', [
 (S+r'2\text{ gal}\times\dfrac{\blk\text{ qt}}{1\text{ gal}}=8\text{ qt}', r'Gallons on the bottom, so gallons cancel.'),
 (S+r'8\text{ qt}\times\dfrac{\blk\text{ pt}}{1\text{ qt}}=\blk\text{ pt}', r'Quarts cancel.'),
 (S+r'16\text{ pt}\times\dfrac{\blk\text{ c}}{1\text{ pt}}=\blk\text{ c}', r'Pints cancel. Only cups are left.')], ['4','2','16','2','32'])
assert 2*4*2*2==32
P(r'Convert 5 yd to feet.', '15 ft', 5*3==15)
P(r'Convert 6.5 ft to inches.', '78 in', D('6.5')*12==78)
P(r'Convert 96 in to feet.', '8 ft', Q(96,12)==8)
P(r'Convert 4 mi to feet.', '21,120 ft', 4*5280==21120)
P(r'Convert 3.5 lb to ounces.', '56 oz', D('3.5')*16==56)
P(r'Convert 72 oz to pounds.', '4.5 lb', Q(72,16)==D('4.5'))
P(r'Convert 6 lb 5 oz to ounces.', '101 oz', 6*16+5==101)
P(r'Convert 5 qt to cups.', '20 c', 5*2*2==20)
P(r'Convert 4 hours to seconds.', '14,400 s', 4*3600==14400)
P(r'Convert 75 mi/h to feet per second.', '110 ft/s', Q(75*5280,3600)==110)
M(r'\ifng{Bola}{Bella} converted 60 inches to feet like this: \; $60\times 12=720$ ft. What went wrong? Write the correct answer.', r'Put inches on the bottom so they cancel. $60\div 12=5$ ft', Q(60,12)==5)
W(r'A marathon is 26 miles 385 yards. One mile is 1,760 yards. How many yards is a marathon?', '46,145 yd', 26*1760+385==46145)
W(r'A plane flies at 33,000 feet. How many miles high is that?', '6.25 miles', Q(33000,5280)==D('6.25'))
X(r'Convert 9 yd to feet.', '27 ft', 9*3==27)
X(r'Convert 56 oz to pounds.', '3.5 lb', Q(56,16)==D('3.5'))
X(r'Convert 2 days to minutes.', '2,880 min', 2*24*60==2880)

T('06-04',split=3)
R(r'To a \textbf{smaller} unit, move the point \textbf{right}. To a \textbf{larger} unit, move it \textbf{left}.\\ 1 km = 1,000 m \; 1 m = 100 cm \; 1 cm = 10 mm \; 1 kg = 1,000 g \; 1 g = 1,000 mg \; 1 L = 1,000 mL')
F(r'Convert 36 km/h to meters per second.', [
 (r'36\text{ km}=36\times\blk\text{ m}=36{,}000\text{ m}', r'km to m: 3 places right.'),
 (r'1\text{ h}=60\times 60=\blk\text{ s}', r'Hours to minutes to seconds.'),
 (S+r'\dfrac{36{,}000\text{ m}}{\blk\text{ s}}=\blk\text{ m/s}', r'Divide the meters by the seconds.')], ['1,000','3,600','3,600','10'])
P(r'Convert 3.6 km to meters.', '3,600 m', D('3.6')*1000==3600)
P(r'Convert 0.75 m to centimeters.', '75 cm', D('0.75')*100==75)
P(r'Convert 420 cm to meters.', '4.2 m', Q(420,100)==D('4.2'))
P(r'Convert 8.5 cm to millimeters.', '85 mm', D('8.5')*10==85)
P(r'Convert 0.045 kg to grams.', '45 g', D('0.045')*1000==45)
P(r'Convert 6,300 g to kilograms.', '6.3 kg', Q(6300,1000)==D('6.3'))
P(r'Convert 250 mg to grams.', '0.25 g', Q(250,1000)==D('0.25'))
P(r'Convert 65 mL to liters.', '0.065 L', Q(65,1000)==D('0.065'))
P(r'Add 0.8 km + 450 m + 2,500 cm. Answer in meters.', '1,275 m', D('0.8')*1000+450+Q(2500,100)==1275)
P(r'Convert 108 km/h to meters per second.', '30 m/s', Q(108*1000,3600)==30)
M(r'\ifng{Hauwa}{Grace} converted 5.2 m to centimeters like this: \; $5.2\rightarrow 0.052$ cm. What went wrong? Write the correct answer.', r'A centimeter is smaller, so move the point right. 5.2 m = 520 cm', D('5.2')*100==520)
W(r'A patient gets 1.5 L of fluid through a drip in 10 hours. How many \ifng{millilitres}{milliliters} is that each hour?', '150 mL', D('1.5')*1000/10==150)
W(r'A stack of 500 sheets of paper is 5 cm thick. How many millimeters thick is one sheet?', '0.1 mm', Q(50,500)==D('0.1'))
X(r'Convert 2.3 km to meters.', '2,300 m', D('2.3')*1000==2300)
X(r'Convert 480 mL to liters.', '0.48 L', Q(480,1000)==D('0.48'))
X(r'Convert 126 km/h to meters per second.', '35 m/s', Q(126*1000,3600)==35)

T('06-05',split=3)
R(r'Put the unit you want on \textbf{top} and the unit you have on the \textbf{bottom}, so it cancels.\\ 1 in = 2.54 cm \quad 1 mi $\approx$ 1.61 km \quad 1 kg $\approx$ 2.2 lb \quad 1 L $\approx$ 1.06 qt \quad 1 gal = 4 qt')
F(r'Convert 5 ft 10 in to centimeters.', [
 (r'5\times\blk+10=\blk\text{ in}', r'Change the height to inches first.'),
 (S+r'70\text{ in}\times\dfrac{\blk\text{ cm}}{1\text{ in}}', r'Inches on the bottom, so inches cancel.'),
 (r'=\blk\text{ cm}', r'Multiply.')], ['12','70','2.54','177.8'])
assert 70*D('2.54')==D('177.8')
P(r'Convert 9 in to centimeters.', '22.86 cm', 9*D('2.54')==D('22.86'))
P(r'Convert 127 cm to inches.', '50 in', 127/D('2.54')==50)
P(r'Convert 8 mi to kilometers.', r'$\approx$ 12.88 km', 8*D('1.61')==D('12.88'))
P(r'Convert 12 km to miles. Round to the nearest tenth.', r'$\approx$ 7.5 mi', rd(12/D('1.61'),1)==D('7.5'))
P(r'Convert 35 kg to pounds.', r'$\approx$ 77 lb', 35*D('2.2')==77)
P(r'Convert 88 lb to kilograms.', r'$\approx$ 40 kg', 88/D('2.2')==40)
P(r'Convert 6 L to quarts.', r'$\approx$ 6.36 qt', 6*D('1.06')==D('6.36'))
P(r'Convert 5 gal to liters. Round to the nearest tenth.', r'$\approx$ 18.9 L', rd(20/D('1.06'),1)==D('18.9'))
P(r'Convert 50 mi/h to kilometers per hour.', r'$\approx$ 80.5 km/h', 50*D('1.61')==D('80.5'))
P(r'Which is heavier, 8 kg or 18 lb?', r'18 lb (8 kg $\approx$ 17.6 lb)', 8*D('2.2')==D('17.6')<18)
M(r'\ifng{Kunle}{Kevin} converted 30 km to miles like this: \; $30\times 1.61=48.3$ mi. What went wrong? Write the correct answer to the nearest tenth.', r'\ifng{Kilometres}{Kilometers} must cancel, so divide. $30\div 1.61\approx 18.6$ mi', rd(30/D('1.61'),1)==D('18.6'))
W(r'A TV screen is 43 inches from corner to corner. How many centimeters is that?', '109.22 cm', 43*D('2.54')==D('109.22'))
W(r'A half marathon is 21.1 km. How many miles is that, to the nearest tenth?', r'$\approx$ 13.1 mi', rd(D('21.1')/D('1.61'),1)==D('13.1'))
X(r'Convert 15 in to centimeters (1 in = 2.54 cm).', '38.1 cm', 15*D('2.54')==D('38.1'))
X(r'Convert 45 kg to pounds (1 kg $\approx$ 2.2 lb).', r'$\approx$ 99 lb', 45*D('2.2')==99)
X(r'Convert 25 mi to kilometers (1 mi $\approx$ 1.61 km).', r'$\approx$ 40.25 km', 25*D('1.61')==D('40.25'))

T('06-06',split=3)
R(r'Share: add the parts, find one part, multiply. Increase: multiply by $\frac{\text{bigger}}{\text{smaller}}$. Decrease: multiply by $\frac{\text{smaller}}{\text{bigger}}$.')
F(rf'Two sisters share money in the ratio $4:7$. The larger share is {m(56)}. Find the total.', [
 (rf'{dm(56)}\div\blk={dm(8)}', r'The larger share is 7 parts. Find one part.'),
 (r'4+7=\blk\text{ parts}', r'Count all the parts.'),
 (rf'\blk\times {dm(8)}=\blkl', r'All the parts times one part.')], ['7','11','11',m(88)])
assert Q(56,7)*11==88
P(r'Share 72 in the ratio $1:3:4$.', '9, 27 and 36', share(72,1,3,4)==(9,27,36))
P(rf'Share {m(56)} in the ratio $3:5$.', f'{m(21)} and {m(35)}', share(56,3,5)==(21,35))
P(r'Two shares are in the ratio $5:6$. The smaller share is 45. Find the total.', '99', Q(45,5)*11==99)
P(r'Two shares are in the ratio $3:8$. They differ by 40. Find both shares.', '24 and 64', Q(40,8-3)*3==24 and Q(40,5)*8==64)
P(r'Share 260 in the ratio $\dfrac{1}{2}:\dfrac{1}{3}:\dfrac{1}{4}$.', '120, 80 and 60', share(260,Q(1,2),Q(1,3),Q(1,4))==(120,80,60))
P(r'$A:B=2:5$ and $B:C=3:4$. Find $A:B:C$.', '$6:15:20$', rat(6,15)==(2,5) and rat(15,20)==(3,4))
P(r'Increase 48 in the ratio $8:11$.', '66', Q(48*11,8)==66)
P(r'Decrease 84 in the ratio $7:4$.', '48', Q(84*4,7)==48)
P(rf'After an increase in the ratio $4:7$, a price is {m(63)}. What was the old price?', m(36), Q(36*7,4)==63)
P(r'Two numbers are in the ratio $3:4$. Add 6 to each and the ratio is $4:5$. Find the numbers.', '18 and 24', eq((3*x+6)/(4*x+6),Rational(4,5),6))
M(r'\ifng{Femi}{Felix} shared 60 in the ratio $2:3$ like this: \; $60\div 2=30$ and $60\div 3=20$. What went wrong? Write the correct answer.', r'There are $2+3=5$ parts. One part is 12. The shares are 24 and 36.', share(60,2,3)==(24,36) and 30+20!=60)
W(r'A builder mixes cement, sand and gravel in the ratio $1:2:3$. The builder needs 90 buckets of mix. How many buckets of each?', '15 cement, 30 sand, 45 gravel', share(90,1,2,3)==(15,30,45))
W(r'Bronze is made of copper and tin. A bronze bell has copper and tin in the ratio $9:1$. The bell is 35 kg. How much tin is in it?', '3.5 kg', share(35,9,1)[1]==D('3.5'))
X(r'Share 99 in the ratio $4:5$.', '44 and 55', share(99,4,5)==(44,55))
X(r'Increase 35 in the ratio $5:8$.', '56', Q(35*8,5)==56)
X(r'Decrease 54 in the ratio $9:5$.', '30', Q(54*5,9)==30)

T('06-07',split=3)
R(r'\textbf{Both go up (direct):} divide to find 1, then multiply. \textbf{One up, one down (inverse):} multiply to find the total, then divide.')
F(r'9 workers can do a job in 8 days. After 2 days, 3 workers leave. How many more days does the job take?', [
 (r'9\times 8=\blk', r'All the days of work'),
 (r'9\times 2=\blk', r'Done in the first 2 days'),
 (r'72-18=\blk', r'Still to do'),
 (r'54\div\blk=\blk\text{ days}', r'3 workers left. How many are there now?')], ['72','18','54','6','9'])
P(rf'6 pens cost {m("7.20",500)}. Find the cost of 11 pens.', m('13.20',500), D('7.2')/6*11==D('13.2'))
P(r'A car goes 84 km on 7 liters of fuel. How far does it go on 12 liters?', '144 km', Q(84,7)*12==144)
P(rf'4 m of pipe costs {m(26)}. How many meters can you buy with {m("58.50")}?', '9 m', D('58.5')/Q(26,4)==9)
P(r'A pump fills 5 equal tanks in 40 minutes. How long does it take to fill 8 of these tanks?', '64 minutes', Q(40,5)*8==64)
P(r'4 taps fill a tank in 30 minutes. How long do 6 taps take?', '20 minutes', Q(4*30,6)==20)
P(r'Food lasts 18 cows for 10 days. How long does it last 15 cows?', '12 days', Q(180,15)==12)
P(r'A trip takes 3 hours at 80 km/h. How long does it take at 60 km/h?', '4 hours', Q(240,60)==4)
P(r'5 painters can do a job in 12 days. After 6 days, 2 painters leave. How many more days does the job take?', '10 days', Q(5*12-5*6,3)==10)
P(r'A cake is shared equally. Direct or inverse: the number of people and the size of each piece?', 'inverse', Q(1,8)*2==Q(1,4))
P(rf'Which is the better buy: 250 g of tea for {m("1.80")} or 750 g for {m("5.10")}?', rf'750 g for {m("5.10")} (three small packs cost {m("5.40")})', 3*D('1.8')==D('5.4')>D('5.1'))
M(r'6 workers build a wall in 4 days. \ifng{Nneka}{Nina} says 12 workers need 8 days. What went wrong? Write the correct answer.', r'More workers need fewer days. $6\times 4=24$, $24\div 12=2$ days', Q(24,12)==2)
W(r'A gear with 40 teeth turns 15 times. It drives a gear with 24 teeth. The same number of teeth must pass. How many times does the small gear turn?', '25 times', Q(40*15,24)==25)
W(r'A drip gives a patient 500 mL in 4 hours. How long does it take to give 750 mL at the same rate?', '6 hours', Q(750*4,500)==6)
X(r'7 bolts weigh 84 g. Find the weight of 10 bolts.', '120 g', Q(84,7)*10==120)
X(r'3 pumps empty a pool in 20 minutes. How long do 5 pumps take?', '12 minutes', Q(60,5)==12)
X(r'8 people can do a job in 6 days. How long do 4 people take?', '12 days', Q(48,4)==12)

T('06-08',split=3)
R(r'$D=S\times T$ \quad $S=\dfrac{D}{T}$ \quad $T=\dfrac{D}{S}$ \quad Make the units agree first. 30 minutes is $\frac{30}{60}$ hour, not 0.30 hour.')
F(r'A car goes 75 km in 50 minutes. Find its speed in km/h.', [
 (S+r'50\text{ min}=\dfrac{50}{\blk}\text{ h}=\dfrac{\blk}{6}\text{ h}', r'Divide the minutes by 60. Simplify.'),
 (S+r'S=75\div\dfrac{5}{6}=75\times\dfrac{\blk}{\blk}', r'Distance divided by time. Flip and multiply.'),
 (r'S=\blk\text{ km/h}', r'Work it out.')], ['60','5','6','5','90'])
assert 75/Q(50,60)==90
P(r'Find the speed: 210 km in 3 hours.', '70 km/h', Q(210,3)==70)
P(r'Find the distance: 55 km/h for 4 hours.', '220 km', 55*4==220)
P(r'Find the time: 260 km at 65 km/h.', '4 hours', Q(260,65)==4)
P(r'Find the speed in km/h: 36 km in 45 minutes.', '48 km/h', 36/Q(45,60)==48)
P(r'How far does a boat go in 2 hours 15 minutes at 40 km/h?', '90 km', 40*Q(135,60)==90)
P(r'A bus leaves at 9:20 am and arrives at 11:50 am. It goes 175 km. Find its speed.', '70 km/h', 175/Q(11*60+50-9*60-20,60)==70)
P(r'Change 108 km/h to m/s.', '30 m/s', Q(108000,3600)==30)
P(r'Change 12 m/s to km/h.', '43.2 km/h', 12*D('3.6')==D('43.2'))
P(r'A driver goes 100 km in 2 hours, stops for 30 minutes, then goes 80 km in $1\frac{1}{2}$ hours. Find the average speed.', '45 km/h', 180/(2+Q(1,2)+Q(3,2))==45)
P(r'A train 240 m long goes at 25 m/s. How long does it take to pass a station 360 m long?', '24 seconds', Q(240+360,25)==24)
M(r'A cyclist goes 30 km in 1 hour 20 minutes. \ifng{Danladi}{Daniel} worked out $30\div 1.20=25$ km/h. What went wrong? Write the correct answer.', r'20 minutes is $\dfrac{20}{60}=\dfrac{1}{3}$ hour, not 0.20. $30\div\dfrac{4}{3}=22.5$ km/h', 30/Q(80,60)==D('22.5'))
W(r'The Sun is about 150,000,000 km away. Light goes 300,000 km each second. How long does sunlight take to reach us, in minutes and seconds?', '500 seconds = 8 minutes 20 seconds', 150000000//300000==500==8*60+20)
W(r'A ship sends a sound straight down. The echo from the sea floor comes back after 4 seconds. Sound goes 1,500 m each second in water. How deep is the sea?', '3,000 m', 1500*4//2==3000)
X(r'Find the speed: 320 km in 5 hours.', '64 km/h', Q(320,5)==64)
X(r'Change 18 km/h to m/s.', '5 m/s', Q(18000,3600)==5)
X(r'How far do you go in 2 hours 30 minutes at 60 km/h?', '150 km', 60*D('2.5')==150)

T('06-09',split=3)
R(r'\textbf{Multiply} to go from map to real. \textbf{Divide} to go from real to map.\\ 100 cm = 1 m \quad 1,000 m = 1 km \quad 100,000 cm = 1 km')
F(r'The scale is $1:40{,}000$. A path is 7.5 cm long on the map. Find its real length in kilometers.', [
 (r'7.5\times\blkl', r'Map to real: multiply by the scale.'),
 (r'=\blkl\text{ cm}', r'The real length in centimeters'),
 (r'300{,}000\div 100{,}000=\blk\text{ km}', r'Change cm to km.')], ['40,000','300,000','3'])
assert D('7.5')*40000==300000
P(r'The scale is $1:200{,}000$. A road is 4.5 cm on the map. How many kilometers is it?', '9 km', D('4.5')*200000/100000==9)
P(r'The scale is $1:5{,}000$. A field is 8 cm long on the map. How many meters is it?', '400 m', Q(8*5000,100)==400)
P(r'The scale is $1:40{,}000$. How long is a 10 km road on the map?', '25 cm', Q(10*100000,40000)==25)
P(r'On a plan, 1 cm stands for 2.5 m. How long is a 15 m wall on the plan?', '6 cm', 15/D('2.5')==6)
P(r'On a map, 3 cm stands for 6 km. Write the scale as $1:n$.', '$1:200{,}000$', Q(6*100000,3)==200000)
P(r'A river is 36 km long. On a map it is 12 cm. Find the scale.', '$1:300{,}000$', Q(36*100000,12)==300000)
P(r'The scale is $1:100$. Find the real area of this room.\\[4pt]\begin{tikzpicture}[font=\small]\draw[semithick](0,0) rectangle (4,1.5);\node[above] at (2,1.5){4 cm};\node[right] at (4,.75){1.5 cm};\end{tikzpicture}', '6 m$^2$', 4*D('1.5')==6)
P(r'The scale is $1:50{,}000$. A lake covers 8 cm$^2$ on the map. Find its real area in square kilometers.', '2 km$^2$', 8*Q(50000,100000)**2==2)
P(r'Change \$35 to naira. Use 1 dollar = 1,500 naira.', r'\naira 52,500', 35*1500==52500)
P(r'Change \naira 210,000 to dollars. Use 1 dollar = 1,500 naira.', r'\$140', 210000//1500==140)
M(r'On a map, 1 cm stands for 2 km. A forest covers 4 cm$^2$. \ifng{Efe}{Eva} says the real area is $4\times 2=8$ km$^2$. What went wrong? Write the correct answer.', r'Square the length: 1 cm$^2$ is $2\times 2=4$ km$^2$. The area is 16 km$^2$.', 4*2**2==16)
W(r'A model car is built to the scale $1:18$. The model is 25 cm long. How many meters long is the real car?', '4.5 m', Q(25*18,100)==D('4.5'))
W(r'A \ifng{traveller}{traveler} changes \$500 to euros. The bank first keeps 3\%. Use 1 dollar = 0.90 euros. How many euros does the \ifng{traveller}{traveler} get?', '436.50 euros', 500*D('0.97')*D('0.9')==D('436.5'))
X(r'The scale is $1:25{,}000$. Change 8 cm on the map to kilometers.', '2 km', Q(8*25000,100000)==2)
X(r'Change \$60 to naira. Use 1 dollar = 1,500 naira.', r'\naira 90,000', 60*1500==90000)
X(r'10 miles is about 16 km. About how many kilometers is 35 miles?', '56 km', Q(35*16,10)==56)

T('06-10',split=3)
R(r'Direct: $y=kx$. \; Inverse: $y=\frac{k}{x}$. \; Write the rule. Put in the pair you know to find $k$. Use the rule with your $k$.')
F(r'$y$ varies inversely as the square of $x$. $y=8$ when $x=3$. Find $y$ when $x=6$.', [
 (S+r'y=\dfrac{k}{x^2}', r'Write the rule.'),
 (r'k=8\times 3^2=8\times\blk=\blk', r'Put in the pair to find $k$.'),
 (S+r'y=\dfrac{\blk}{6^2}=\dfrac{72}{\blk}=\blk', r'Use the rule with your $k$.')], ['9','72','72','36','2'])
assert Q(8*9,36)==2
P(r'$y$ varies directly as $x$. $y=18$ when $x=6$. Find $y$ when $x=10$.', '30', Q(18,6)*10==30)
P(r'$y$ varies directly as $x$. $y=21$ when $x=6$. Find $x$ when $y=35$.', '10', 35/Q(21,6)==10)
P(r'$y$ varies directly as the square of $x$. $y=18$ when $x=3$. Find $y$ when $x=5$.', '50', Q(18,9)*25==50)
P(r'$y$ varies directly as the square root of $x$. $y=15$ when $x=25$. Find $y$ when $x=64$.', '24', 15/sqrt(25)*sqrt(64)==24)
P(r'$y$ varies inversely as $x$. $y=12$ when $x=5$. Find $y$ when $x=10$.', '6', Q(60,10)==6)
P(r'$y$ varies inversely as $x$. $y=7$ when $x=8$. Find $x$ when $y=14$.', '4', Q(56,14)==4)
P(r'$y$ varies inversely as $x-1$. $y=4$ when $x=7$. Find $y$ when $x=4$.', '8', Q(4*6,3)==8)
P(r'Direct or inverse: $(2,15)$, $(3,10)$, $(5,6)$? Write the rule.', r'inverse; $y=\dfrac{30}{x}$', 2*15==3*10==5*6==30)
P(r'Direct or inverse: $(2,7)$, $(4,14)$, $(6,21)$? Write the rule.', r'direct; $y=3.5x$', Q(7,2)==Q(14,4)==Q(21,6)==D('3.5'))
P(r'$y=2x$. Find $y$ when $x$ is 1, 2 and 4. Draw the graph.\\[3pt]\begin{tikzpicture}[x=.62cm,y=.31cm,font=\scriptsize]\draw[black!35,thin](0,0) grid[xstep=1,ystep=2] (5,10);\draw[semithick,->](0,0)--(5.6,0)node[right]{$x$};\draw[semithick,->](0,0)--(0,11.2)node[above]{$y$};\foreach\i in{1,...,5}\node[below] at (\i,0){\i};\foreach\i in{2,4,...,10}\node[left] at (0,\i){\i};\node[below left] at (0,0){0};\end{tikzpicture}', r'2, 4, 8; a straight line from $(0,0)$ through $(1,2)$, $(2,4)$ and $(4,8)$', [2*i for i in (1,2,4)]==[2,4,8])
M(r'$y$ varies inversely as $x$. $y=10$ when $x=2$. \ifng{Gbenga}{Gavin} says $y=20$ when $x=4$. What went wrong? Write the correct answer.', r'That is direct variation. Inverse: $k=20$, $y=\dfrac{20}{4}=5$', Q(20,4)==5)
W(r'In a circuit, the current varies inversely as the resistance. The current is 3 amps when the resistance is 4 ohms. Find the current when the resistance is 6 ohms.', '2 amps', Q(12,6)==2)
W(r'The stretch of a spring varies directly as the force. A force of 3 newtons stretches it 4.5 cm. How far does a force of 8 newtons stretch it?', '12 cm', D('4.5')/3*8==12)
X(r'$y$ varies directly as $x$. $y=20$ when $x=5$. Find $y$ when $x=9$.', '36', Q(20,5)*9==36)
X(r'$y$ varies inversely as $x$. $y=9$ when $x=2$. Find $y$ when $x=6$.', '3', Q(18,6)==3)
X(r'$y=kx$ and $y=28$ when $x=8$. Find $k$.', '3.5', Q(28,8)==D('3.5'))

T('06-11',split=3)
R(r'\textbf{Joint:} one $k$, such as $y=kxz$. Use one set of numbers. \textbf{Partial:} two unknown numbers, $y=a+bx$. Write two equations and subtract.')
F(r'$y=a+bx$. $y=13$ when $x=3$, and $y=25$ when $x=7$. Find the rule.', [
 (r'13=a+3b \qquad 25=a+7b', r'Put in both pairs.'),
 (r'\blk=4b,\quad b=\blk', r'Subtract. Then divide by 4.'),
 (r'a=13-3\times 3=\blk', r'Put $b$ in the first equation.'),
 (r'y=\blk+\blk\,x', r'Write the rule.')], ['12','3','4','4','3'])
ab=lambda x1,y1,x2,y2: (y1-Q(y2-y1)/(x2-x1)*x1, Q(y2-y1)/(x2-x1))
assert ab(3,13,7,25)==(4,3)
P(r'$y$ varies jointly as $x$ and $z$. $y=42$ when $x=2$ and $z=3$. Find $y$ when $x=4$ and $z=5$.', '140', Q(42,6)*20==140)
P(r'$M$ varies jointly as $p$ and $q$. $M=45$ when $p=5$ and $q=6$. Find $k$.', r'$\dfrac{3}{2}$', Q(45,30)==Q(3,2))
P(r'$P$ varies directly as $Q$ and inversely as $R$. $P=8$ when $Q=6$ and $R=3$. Find $P$ when $Q=10$ and $R=4$.', '10', Q(8*3,6)*Q(10,4)==10)
P(r'$V$ varies jointly as $h$ and the square of $r$. $V=90$ when $h=2$ and $r=3$. Find $V$ when $h=4$ and $r=2$.', '80', Q(90,2*9)*4*4==80)
P(r'$x$ varies directly as $y$ and inversely as the square of $z$. $x=4$ when $y=18$ and $z=3$. Find $x$ when $y=75$ and $z=5$.', '6', Q(4*9,18)*Q(75,25)==6)
P(r'$F$ varies jointly as $m$ and $n$, and inversely as $d$. $m$, $n$ and $d$ are all doubled. What happens to $F$?', 'it doubles', Q(2*2,2)==2)
P(r'$y=a+bx$. $y=9$ when $x=2$, and $y=19$ when $x=7$. Find $a$ and $b$.', '$a=5$, $b=2$', ab(2,9,7,19)==(5,2))
P(r'Use your answer to problem 7. Find $y$ when $x=12$.', '29', 5+2*12==29)
P(r'$y$ is partly constant and partly varies inversely as $x$. $y=11$ when $x=1$, and $y=7$ when $x=2$. Find $y$ when $x=4$.', '5', ab(1,11,Q(1,2),7)==(3,8) and 3+Q(8,4)==5)
P(r'$y$ is partly constant and partly varies as the square of $x$. $y=8$ when $x=1$, and $y=17$ when $x=2$. Find $y$ when $x=3$.', '32', ab(1,8,4,17)==(5,3) and 5+3*9==32)
M(r'$y$ is partly constant and partly varies as $x$. $y=10$ when $x=2$, and $y=14$ when $x=4$. \ifng{Ebuka}{Ethan} wrote $10=2k$, $k=5$, so $y=25$ when $x=5$. What went wrong? Write the correct answer.', r'\ifng{Ebuka}{Ethan} left out the fixed part. $y=a+bx$: $b=2$, $a=6$, so $y=16$', ab(2,10,4,14)==(6,2) and 6+2*5==16)
W(rf'An electrician charges a fixed amount plus an amount for each hour. A 2-hour job costs {m(90,100)}. A 5-hour job costs {m(165,100)}. Find the cost of a 4-hour job.', m(140,100), ab(2,90,5,165)==(40,25) and 40+25*4==140)
W(r'The volume of a gas varies directly as its temperature $T$ and inversely as its pressure $P$. The volume is 40 liters when $T=300$ and $P=3$. Find the volume when $T=360$ and $P=2$.', '72 liters', Q(40*3,300)*Q(360,2)==72)
X(r'$y=kxz$. $y=48$ when $x=4$ and $z=6$. Find $k$.', '2', Q(48,24)==2)
X(r'$y=a+bx$. $y=7$ when $x=1$, and $y=15$ when $x=3$. Find $a$ and $b$.', '$a=3$, $b=4$', ab(1,7,3,15)==(3,4))
X(r'$P=\dfrac{kQ}{R}$. $P=9$ when $Q=6$ and $R=2$. Find $k$.', '3', Q(9*2,6)==3)
