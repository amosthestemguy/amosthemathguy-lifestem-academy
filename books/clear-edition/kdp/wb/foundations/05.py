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
def rep(a,b): return D(a)+Q(int(b),10**len(b)-1)/10**(len(a.split('.')[1]) if '.' in a else 0)
def V(pre,s,ans,to=P): to(f'{pre} ${tex(s)}$.',(f'$-{ans[1:]}$' if ans[0]=='-' else ds(ans)),ev(s)==D(ans))
def tri(b,h,lb,lh,lc,w=3.0):
    k=w/b
    return rf'\begin{{tikzpicture}}[semithick,font=\small]\draw(0,0)--({b*k:.3f},0)--(0,{h*k:.3f})--cycle;\draw[thin](.22,0)--(.22,.22)--(0,.22);\node[below] at ({b*k/2:.3f},0){{{lb}}};\node[left] at (0,{h*k/2:.3f}){{{lh}}};\node[above right,inner sep=2pt] at ({b*k/2:.3f},{h*k/2:.3f}){{{lc}}};\end{{tikzpicture}}'
BR=r'\\[5pt]'

T('05-01',split=3)
R(r'To the right of the point: tenths, hundredths, thousandths. To round, look at the \textbf{test digit}: 5 or more, round up. 4 or less, keep the digit.')
F(r'Write $0.175$ as a fraction in lowest terms.', [
 (S+r'0.175=\dfrac{\blk}{1{,}000}', r'3 decimal places, so 3 zeros.'),
 (S+r'\dfrac{175\div\blk}{1{,}000\div\blk}', r'Divide top and bottom by the GCF.'),
 (S+r'=\dfrac{\blk}{\blk}', r'Lowest terms.')], ['175','25','25','7','40'])
P(r'Write $3.07$ in words.', 'three and seven hundredths', 3+Q(7,100)==D('3.07'))
P(r'Write in digits: eight and forty-two thousandths', '8.042', 8+Q(42,1000)==D('8.042'))
P(r'What is the place value of the 9 in $5.1394$?', 'thousandths (0.009)', '5.1394'.split('.')[1].index('9')==2)
P(r'Write $0.55$ as a fraction.', r'$\dfrac{11}{20}$', D('0.55')==Q(11,20))
P(r'Write $0.625$ as a fraction.', r'$\dfrac{5}{8}$', D('0.625')==Q(5,8))
P(r'Write $<$ or $>$: \; $0.7\;\blk\;0.68$', '$>$', D('0.7')>D('0.68'))
P(r'Write $<$ or $>$: \; $4.05\;\blk\;4.5$', '$<$', D('4.05')<D('4.5'))
P(r'Order from least to greatest: \; $0.6,\;0.56,\;0.065,\;0.605$', '0.065, 0.56, 0.6, 0.605', sorted([.6,.56,.065,.605])==[.065,.56,.6,.605])
P(r'Round $8.3472$ to the nearest hundredth.', '8.35', rd('8.3472',2)==D('8.35'))
P(r'Round $19.96$ to the nearest tenth.', '20.0', rd('19.96',1)==20)
M(r'\ifng{Emeka}{Eric} rounded $5.648$ to the nearest tenth like this: \; $5.648\rightarrow 5.65\rightarrow 5.7$. What went wrong? Write the correct answer.', r'\ifng{Emeka}{Eric} rounded two times. Look only at the test digit, 4. The answer is 5.6.', rd('5.648',1)==D('5.6'))
W(r'Three runners finish a 100 m race in 10.2 s, 10.08 s and 10.18 s. Write the times in order, fastest first.', '10.08 s, 10.18 s, 10.2 s', sorted([10.2,10.08,10.18])==[10.08,10.18,10.2])
W(r'A tube in a science lab holds $0.025$ liter. Write this as a fraction of a liter in lowest terms.', r'$\dfrac{1}{40}$ liter', D('0.025')==Q(1,40))
X(r'Write $0.15$ as a fraction in lowest terms.', r'$\dfrac{3}{20}$', D('0.15')==Q(3,20))
X(r'Round $6.2749$ to the nearest hundredth.', '6.27', rd('6.2749',2)==D('6.27'))
X(r'Write in digits: five and six thousandths', '5.006', 5+Q(6,1000)==D('5.006'))

T('05-02',split=3)
R(r'Line up the decimal points. Fill in zeros. Add or subtract as with whole numbers. Bring the point straight down.')
F(r'Subtract: \; $30.2-6.75$ \hspace{1in} $\begin{array}{r}30.20\\-\;6.75\\\hline\end{array}$', [
 (r'30.2=30.2\blk', r'Fill in a zero.'),
 (r'\text{Hundredths: }10-5=\blk', r'Borrow 1 tenth.'),
 (r'\text{Tenths: }11-7=\blk', r'Borrow 1 from the ones.'),
 (r'\text{Ones and tens: }29-6=\blk', r'The 30 is now 29.'),
 (r'30.2-6.75=\blk', r'Bring the point straight down.')], ['0','5','4','23','23.45'])
V('Add','5.8+2.67','8.47')
V('Add','0.9+0.48','1.38')
V('Add','14.07+8.6','22.67')
V('Add','36.5+7.28+0.409','44.189')
V('Subtract','8.3-2.76','5.54')
V('Subtract','9-4.28','4.72')
V('Subtract','60-28.415','31.585')
V('Add','-4.6+7.25','2.65')
V('Subtract','-3.9-2.45','-6.35')
V('Subtract','1.7-(-4.36)','6.06')
M(r'\ifng{Halima}{Hannah} added like this: \quad $\begin{array}{r}6.4\\+\;2.35\\\hline 2.99\end{array}$ \quad What went wrong? Write the correct answer.', r'The points are not lined up. $6.40+2.35=8.75$', D('6.40')+D('2.35')==D('8.75'))
W(r'A sick child has a temperature of $39.4\,^{\circ}$C. After medicine it is $37.6\,^{\circ}$C. How many degrees did it fall?', r'$1.8\,^{\circ}$C', D('39.4')-D('37.6')==D('1.8'))
W(r'An Olympic triathlon is a 1.5 km swim, a 40 km bike ride and a 10 km run. How long is it in all?', '51.5 km', D('1.5')+40+10==D('51.5'))
V('Add','7.9+3.46','11.36',X)
V('Subtract','12-5.64','6.36',X)
V('Add','-1.8+5.25','3.45',X)

T('05-03',split=3)
R(r'Multiply without the points. Count the decimal places in both factors. Give the product that many places.')
F(r'Multiply: \; $3.4\times 2.6$ \hspace{1in} $\begin{array}{r}3.4\\\times\;2.6\\\hline\end{array}$', [
 (r'34\times 6=\blk', r'Multiply by the 6.'),
 (r'34\times 20=\blk', r'Multiply by the 2 tens.'),
 (r'204+680=\blk', r'Add.'),
 (r'1+1=\blk\text{ decimal places}', r'Count the places in both factors.'),
 (r'3.4\times 2.6=\blk', r'Put in the point.')], ['204','680','884','2','8.84'])
V('Multiply','2.35*4','9.4')
V('Multiply','6.07*8','48.56')
V('Multiply','0.8*0.3','0.24')
V('Multiply','0.06*0.9','0.054')
V('Multiply','0.053*0.6','0.0318')
V('Multiply','2.7*1.4','3.78')
V('Multiply','0.0365*100','3.65')
V('Multiply','48.2*0.01','0.482')
V('Multiply','(-1.5)@(0.7)','-1.05')
V('Evaluate','0.4^3','0.064')
M(r'\ifng{Chidi}{Chen} says: “$4\times 2=8$, so $0.4\times 0.2=0.8$.” What went wrong? Write the correct answer.', r'There are $1+1=2$ decimal places. $0.4\times 0.2=0.08$', D('0.4')*D('0.2')==D('0.08'))
W(r'A nurse gives $0.15$ mL of medicine for each kilogram of body weight. A child weighs 18 kg. How much medicine does the child get?', '2.7 mL', D('0.15')*18==D('2.7'))
W(r'A sheet of plywood is 2.4 m long and 1.2 m wide. Multiply to find its area.', r'2.88 m$^2$', D('2.4')*D('1.2')==D('2.88'))
V('Multiply','0.7*0.05','0.035',X)
V('Multiply','1.9*2.3','4.37',X)
V('Multiply','0.082*1000','82',X)

T('05-04',split=3)
R(r'Move the point to make the divisor a whole number. Move the point in the dividend the same number of places. Then divide.')
F(r'Divide: \; $0.91\div 0.26$', [
 (r'0.91\div 0.26=\blk\div\blk', r'Move both points 2 places.'),
 (r'26\times 3=\blk,\quad 91-78=\blk', r'26 goes into 91 three times.'),
 (r'130\div 26=\blk', r'Write a point and a zero. Bring down the zero.'),
 (r'0.91\div 0.26=\blk', r'Put the point in the quotient.')], ['91','26','78','13','5','3.5'])
V('Divide','9.2:4','2.3')
V('Divide','8.61:7','1.23')
V('Divide','15.4:8','1.925')
V('Divide','0.48:0.8','0.6')
V('Divide','22.4:0.7','32')
V('Divide','4.2:0.12','35')
V('Divide','3:0.75','4')
V('Divide','0.65:0.26','2.5')
V('Divide','56.9:100','0.569')
P(r'Divide $11\div 7$. Round to the nearest hundredth.', '1.57', rd(Q(11,7),2)==D('1.57'))
M(r'\ifng{Amina}{Amy} divided like this: \; $4.5\div 0.9=4.5\div 9=0.5$. What went wrong? Write the correct answer.', r'\ifng{Amina}{Amy} moved the point only in the divisor. $4.5\div 0.9=45\div 9=5$', D('4.5')/D('0.9')==5)
W(r'A clinic has 1.5 L of hand gel. It fills small bottles of 0.06 L. How many bottles can it fill?', '25 bottles', D('1.5')/D('0.06')==25)
W(r'A car goes 151.2 km on 8.4 L of fuel. How many kilometers does it go on 1 liter?', '18 km', D('151.2')/D('8.4')==18)
V('Divide','7.2:0.9','8',X)
V('Divide','6.3:0.15','42',X)
X(r'Divide $5\div 9$. Round to the nearest tenth.', '0.6', rd(Q(5,9),1)==D('0.6'))

T('05-05',split=3)
R(r'A fraction is a division: $\frac{a}{b}=a\div b$. A bar marks the digits that repeat: $0.\overline{3}=0.333\ldots$')
F(r'Write $0.\overline{54}$ as a fraction.', [
 (r'x=0.5454\ldots', r'Call it $x$.'),
 (r'\blk\,x=54.5454\ldots', r'2 digits repeat. Multiply by 100.'),
 (r'99x=\blk', r'Subtract $x$. The repeating parts cancel.'),
 (S+r'x=\dfrac{54}{\blk}=\dfrac{\blk}{\blk}', r'Divide by 99. Then divide top and bottom by 9.')], ['100','54','99','6','11'])
P(r'Write $\frac{11}{20}$ as a decimal.', '0.55', Q(11,20)==D('0.55'))
P(r'Write $\frac{13}{8}$ as a decimal.', '1.625', Q(13,8)==D('1.625'))
P(r'Write $4\frac{3}{25}$ as a decimal.', '4.12', 4+Q(3,25)==D('4.12'))
P(r'Write $\frac{8}{9}$ as a decimal.', r'$0.\overline{8}$', rep('0','8')==Q(8,9))
P(r'Write $\frac{7}{11}$ as a decimal.', r'$0.\overline{63}$', rep('0','63')==Q(7,11))
P(r'Write $\frac{1}{6}$ as a decimal.', r'$0.1\overline{6}$', rep('0.1','6')==Q(1,6))
P(r'Write $0.64$ as a fraction.', r'$\dfrac{16}{25}$', D('0.64')==Q(16,25))
P(r'Write $3.85$ as a mixed number.', r'$3\dfrac{17}{20}$', D('3.85')==3+Q(17,20))
P(r'Write $0.\overline{5}$ as a fraction.', r'$\dfrac{5}{9}$', rep('0','5')==Q(5,9))
P(r'Which is greater, $\frac{3}{7}$ or $0.43$?', '0.43', D('0.43')>Q(3,7))
M(r'\ifng{Yusuf}{Josh} wrote $\frac{3}{8}$ as a decimal like this: \; $8\div 3=2.\overline{6}$. What went wrong? Write the correct answer.', r'Divide the top by the bottom. $3\div 8=0.375$', Q(3,8)==D('0.375'))
W(r'A drill bit is $\frac{5}{16}$ inch wide. Write this as a decimal.', '0.3125 inch', Q(5,16)==D('0.3125'))
W(r'Archimedes showed that $\pi$ is a little less than $\frac{22}{7}$. Write $\frac{22}{7}$ as a decimal to 3 decimal places.', '3.143', rd(Q(22,7),3)==D('3.143'))
X(r'Write $\frac{9}{20}$ as a decimal.', '0.45', Q(9,20)==D('0.45'))
X(r'Write $\frac{1}{9}$ as a decimal.', r'$0.\overline{1}$', rep('0','1')==Q(1,9))
X(r'Write $0.32$ as a fraction.', r'$\dfrac{8}{25}$', D('0.32')==Q(8,25))

T('05-06',split=3)
R(r'Undo in reverse order (\textbf{SADMEP}): undo adding or subtracting first, then multiplying or dividing. Do the same to both sides.')
F(r'Solve: \; $1.4x+2.3=7.9$', [
 (r'1.4x=\blk', r'Subtract 2.3 from both sides.'),
 (S+r'\dfrac{1.4x}{\blk}=\dfrac{5.6}{\blk}', r'Divide both sides by the coefficient.'),
 (r'x=\blk', r'$56\div 14$'),
 (r'1.4(\blk)+2.3=7.9', r'Check your answer.')], ['5.6','1.4','1.4','4','4'])
for i,(l,r,v) in enumerate([('x+3.6','8.2','4.6'),('x-2.75','1.5','4.25'),('0.8x','5.6','7'),('-1.2x','9.6','-8'),('x/0.4','7','2.8'),('1.5x-2.4','3.6','4'),('0.6x+1.7','5','5.5'),('x/0.2-1.5','3.5','1'),('0.3(x+4)','2.7','5'),('0.7x+1.5','0.3x+3.9','6')]):
    py=lambda s: eval(re.sub(r'(\d+\.\d+)',r"sp.Rational('\1')",re.sub(r'(\d)([x(])',r'\1*\2',s)))
    P(('Solve: \\; ' if i==0 else '')+'$'+re.sub(r'x/([\d.]+)',r'\\dfrac{x}{\1}',l)+'='+r+'$', f'$x={v}$', solve(Eq(py(l),py(r)),x)==[Rational(v)])
M(r'\ifng{Segun}{Sean} solved $0.2x=6$ like this: \; $x=0.2\times 6=1.2$. What went wrong? Write the correct answer.', r'$x$ is multiplied by 0.2, so divide by 0.2. $x=30$', D('0.2')*30==6)
W(rf'A taxi ride costs {m("2.50",400)} plus {m("1.25",400)} for each kilometer. A ride costs {m("12.50",400)}. How many kilometers is it? Write an equation.', r'\ifng{$500x+1{,}000=5{,}000$}{$1.25x+2.50=12.50$}; 8 km', D('1.25')*8+D('2.5')==D('12.5') and 500*8+1000==5000)
W(r'A spring is 12.4 cm long. Each weight makes it 0.6 cm longer. How many weights make it 16.6 cm long? Write an equation.', r'$0.6x+12.4=16.6$; 7 weights', D('0.6')*7+D('12.4')==D('16.6'))
X(r'Solve $x+4.7=6.1$.', '$x=1.4$', D('1.4')+D('4.7')==D('6.1'))
X(r'Solve $0.6x=4.8$.', '$x=8$', D('0.6')*8==D('4.8'))
X(r'Solve $0.5x-1.2=2.3$.', '$x=7$', D('0.5')*7-D('1.2')==D('2.3'))

T('05-07',split=3)
R(r'To find $\sqrt{a}$, ask: which number times itself is $a$? If $a$ is not a perfect square, find the perfect squares on each side of it.')
F(r'Estimate $\sqrt{30}$ to the nearest tenth.', [
 (r'\blk<\sqrt{30}<\blk', r'$25<30<36$. Take the square roots.'),
 (r'5.4^2=\blk\qquad 5.5^2=\blk', r'Try tenths. 30 is between them.'),
 (r'5.45^2=29.7025<30', r'Try halfway. It is too small, so round up.'),
 (r'\sqrt{30}\approx\blk', r'$\approx$ means “is about.”')], ['5','6','29.16','30.25','5.5'])
assert D('5.45')**2==D('29.7025') and D('5.4')**2==D('29.16') and rd(Q(str(sqrt(30))),1)==D('5.5')
P(r'Find $\sqrt{169}$.', '13', 13**2==169)
P(r'Find $-\sqrt{121}$.', '$-11$', 11**2==121)
P(r'Find $\sqrt{-49}$.', 'not a real number', sp.sqrt(-49).is_real is False)
P(r'Find $\sqrt{\dfrac{36}{49}}$.', r'$\dfrac{6}{7}$', Q(6,7)**2==Q(36,49))
P(r'Find $\sqrt{0.09}$.', '0.3', D('0.3')**2==D('0.09'))
P(r'Between which two whole numbers is $\sqrt{70}$? Put a dot for $\sqrt{70}$ on the line.\\[5pt]\numline[1.1]{6}{10}{1}', 'between 8 and 9; dot at about 8.4', 8<sqrt(70)<9 and near(sqrt(70),8.4,.05))
P(r'Estimate $\sqrt{33}$ to the nearest whole number.', '6', round(sqrt(33))==6)
P(r'Evaluate $\sqrt{81+144}$.', '15', sqrt(81+144)==15)
P(r'Evaluate $\sqrt{81}+\sqrt{144}$.', '21', sqrt(81)+sqrt(144)==21)
P(r'Evaluate $3\sqrt{25}+4$.', '19', 3*sqrt(25)+4==19)
M(r'\ifng{Bisi}{Beth} evaluated like this: \; $\sqrt{144+25}=12+5=17$. What went wrong? Write the correct answer.', r'Do not split a root at a $+$ sign. Add first. $\sqrt{169}=13$', sqrt(144+25)==13)
W(r'A square school garden has an area of 289 m$^2$. How long is one side?', '17 m', 17**2==289)
W(r'A stone falls from a bridge 45 m high. It hits the water after about $\sqrt{45\div 5}$ seconds. Work it out.', '3 seconds', sqrt(45/5)==3)
X(r'Find $\sqrt{400}$.', '20', 20**2==400)
X(r'Find $\sqrt{\dfrac{16}{81}}$.', r'$\dfrac{4}{9}$', Q(4,9)**2==Q(16,81))
X(r'Between which two whole numbers is $\sqrt{110}$?', '10 and 11', 10<sqrt(110)<11)

T('05-08',split=3)
R(r'$a^2+b^2=c^2$. Find the right angle first. The side across from it is $c$, the longest side. To find a leg, subtract the squares.')
F(r'Find $b$. \qquad\raisebox{-.5\height}{'+tri(35,12,'$b$','12','37',4.2)+'}', [
 (r'12^2+b^2=\blk^2', r'37 is across from the right angle, so $c=37$.'),
 (r'144+b^2=\blk', r'Square.'),
 (r'b^2=\blk', r'Subtract 144.'),
 (r'b=\blk', r'Square root.')], ['37','1,369','1,225','35'])
assert 12**2+35**2==37**2==1369 and 1369-144==1225
P(r'Find $x$.\\[4pt]'+tri(16,12,'16','12','$x$'), '20', 12**2+16**2==20**2)
P(r'The legs are 7 cm and 24 cm. Find the hypotenuse.', '25 cm', 7**2+24**2==25**2)
P(r'The legs are 3 and 5. Find the hypotenuse to the nearest tenth.', r'$\sqrt{34}\approx 5.8$', 9+25==34 and rd(Q(str(sqrt(34))),1)==D('5.8'))
P(r'Find $x$.\\[4pt]'+tri(15,8,'$x$','8','17'), '15', 17**2-8**2==15**2)
P(r'The hypotenuse is 20 m. One leg is 12 m. Find the other leg.', '16 m', 20**2-12**2==16**2)
P(r'The hypotenuse is 61. One leg is 11. Find the other leg.', '60', 61**2-11**2==60**2)
P(r'Do the sides 16, 30, 34 form a right triangle?', r'yes ($256+900=1{,}156$)', 256+900==34**2==1156 and 16**2==256)
P(r'Do the sides 6, 7, 9 form a right triangle?', r'no ($36+49=85$, not 81)', 6**2+7**2==85 and 9**2==81)
P(r'A rectangle is 36 cm wide and 15 cm tall. Find its diagonal.', '39 cm', 36**2+15**2==39**2)
P(r'Find the diagonal of a square with side 4 cm, to the nearest tenth.', r'$\sqrt{32}\approx 5.7$ cm', rd(Q(str(sqrt(32))),1)==D('5.7'))
M(r'The hypotenuse is 10 and one leg is 8. \ifng{Ife}{Ivy} found the other leg like this: \; $x^2=10^2+8^2=164$. What went wrong? Write the correct answer.', r'10 is $c$, so subtract: $x^2=100-64=36$, $x=6$', 10**2-8**2==6**2)
W(r'A ladder 6.5 m long leans on a wall. Its base is 2.5 m from the wall. How high up the wall does it reach?', '6 m', D('6.5')**2-D('2.5')**2==36)
W(r'A clay tablet from Babylon, about 3,800 years old, uses the numbers 119, 120 and 169. Do these sides form a right triangle?', r'yes ($14{,}161+14{,}400=28{,}561$)', 119**2==14161 and 120**2==14400 and 169**2==28561==14161+14400)
X(r'The legs are 14 and 48. Find the hypotenuse.', '50', 14**2+48**2==50**2)
X(r'The hypotenuse is 34. One leg is 16. Find the other leg.', '30', 34**2-16**2==30**2)
X(r'Do the sides 5, 7, 9 form a right triangle?', 'no', 25+49!=81)

T('05-09',split=3)
R(r'Significant figures (s.f.) start at the first digit that is \textbf{not zero}. Look at the next digit: 5 or more, round up. 4 or less, leave it.')
F(r'Estimate $\dfrac{58.3\times 4.1}{0.19}$. Round each number to 1 s.f.', [
 (r'58.3\approx\blk\quad 4.1\approx\blk\quad 0.19\approx\blk', r'Round each number to 1 s.f.'),
 (S+r'\dfrac{60\times 4}{0.2}=\dfrac{\blk}{0.2}', r'Multiply the top.'),
 (S+r'=\dfrac{2{,}400}{2}=\blk', r'Multiply top and bottom by 10. Divide.')], ['60','4','0.2','240','1,200'])
assert (sf('58.3',1),sf('4.1',1),sf('0.19',1))==(60,4,D('0.2')) and 60*4/D('0.2')==1200
P(r'Round 7.3862 to 2 decimal places.', '7.39', rd('7.3862',2)==D('7.39'))
P(r'Round 0.9481 to 1 decimal place.', '0.9', rd('0.9481',1)==D('0.9'))
P(r'Round 3.2996 to 3 decimal places.', '3.300', rd('3.2996',3)==D('3.300'))
P(r'How many significant figures are in 0.0408?', '3', len('0.0408'.replace('.','').lstrip('0'))==3)
P(r'Round 63,728 to 2 significant figures.', '64,000', sf(63728,2)==64000)
P(r'Round 8,549 to 1 significant figure.', '9,000', sf(8549,1)==9000)
P(r'Round 0.05263 to 2 significant figures.', '0.053', sf('0.05263',2)==D('0.053'))
P(r'Round 4.0472 to 3 significant figures.', '4.05', sf('4.0472',3)==D('4.05'))
P(r'Estimate $61.8\times 29.3$. Round each number to 1 s.f.', '1,800', sf('61.8',1)*sf('29.3',1)==1800)
P(r'A rope is 7.6 m long, to 1 decimal place. What is the smallest length it could have? What length must it be less than?', '7.55 m; less than 7.65 m', D('7.6')-Q(1,20)==D('7.55') and D('7.6')+Q(1,20)==D('7.65'))
M(r'\ifng{Kunle}{Kyle} rounded 47,382 to 2 significant figures and wrote 47. What went wrong? Write the correct answer.', 'The size changed. Fill the dropped places with zeros: 47,000', sf(47382,2)==47000)
W(r'Light travels 299,792 km in one second. Round this to 1 significant figure.', '300,000 km', sf(299792,1)==300000)
W(r'A doctor works out a dose of 2.6471 mL. The syringe shows 1 decimal place. Round the dose to 1 decimal place.', '2.6 mL', rd('2.6471',1)==D('2.6'))
X(r'Round 0.07149 to 2 significant figures.', '0.071', sf('0.07149',2)==D('0.071'))
X(r'Round 52,861 to 3 significant figures.', '52,900', sf(52861,3)==52900)
X(r'How many significant figures are in 0.0605?', '3', len('0.0605'.replace('.','').lstrip('0'))==3)

T('05-10',split=3)
R(r'Decimal stops or repeats: \textbf{rational}. Never stops and never repeats: \textbf{irrational}. The square root of a whole number is rational only for a perfect square.')
F(r'Write $1.\overline{4}$ as a fraction. Is it rational?', [
 (r'\blk\,x=14.444\ldots', r'Let $x=1.444\ldots$ One digit repeats.'),
 (r'\blk\,x=\blk', r'Subtract $x$: \; $14.444\ldots-1.444\ldots$'),
 (S+r'x=\dfrac{\blk}{\blk}', r'Divide. It is a fraction of two integers, so it is rational.')], ['10','9','13','13','9'])
assert rep('1','4')==Q(13,9)
P(r'Write 0.48 as a fraction in simplest form.', r'$\dfrac{12}{25}$', D('0.48')==Q(12,25))
P(r'Write $-7$ as a fraction of two integers.', r'$\dfrac{-7}{1}$', Q(-7,1)==-7)
P(r'Write $3.\overline{1}$ as a fraction.', r'$\dfrac{28}{9}$', rep('3','1')==Q(28,9))
P(r'Is $\sqrt{100}$ rational or irrational?', 'rational (10)', sp.sqrt(100).is_rational)
P(r'Is $\sqrt{24}$ rational or irrational?', 'irrational', sp.sqrt(24).is_rational is False)
P(r'Is $\sqrt{\dfrac{25}{36}}$ rational or irrational?', r'rational $\left(\dfrac{5}{6}\right)$', sp.sqrt(Rational(25,36))==Rational(5,6))
P(r'Is $0.121212\ldots$ rational or irrational?', 'rational (it repeats)', rep('0','12')==Q(4,33))
P(r'Is $5\pi$ rational or irrational?', 'irrational', (5*sp.pi).is_rational is False)
P(r'Between which two whole numbers is $\sqrt{75}$? Estimate it to 1 decimal place.', '8 and 9; 8.7', 8<sqrt(75)<9 and rd(Q(str(sqrt(75))),1)==D('8.7'))
P(r'Put in order, smallest first: \; $\sqrt{5},\;2.2,\;\dfrac{9}{4}$', r'$2.2,\;\sqrt{5},\;\dfrac{9}{4}$', 2.2<sqrt(5)<9/4)
M(r'\ifng{Obi}{Olivia} says: “$0.333\ldots$ never stops, so it is irrational.” What went wrong? Write the correct answer.', r'It repeats. $0.333\ldots=\dfrac{1}{3}$, so it is rational.', rep('0','3')==Q(1,3))
W(r'A square solar panel has an area of 3 m$^2$. Is the length of its side rational? Estimate it to 1 decimal place.', 'no; about 1.7 m', sp.sqrt(3).is_rational is False and rd(Q(str(sqrt(3))),1)==D('1.7'))
W(r'A sheet of A4 paper is 210 mm by 297 mm. Is $\frac{297}{210}$ rational? Write it to 2 decimal places. Which square root is it close to?', r'yes; 1.41; $\sqrt{2}$', rd(Q(297,210),2)==D('1.41')==rd(Q(str(sqrt(2))),2))
X(r'Is $\sqrt{45}$ rational or irrational?', 'irrational', sp.sqrt(45).is_rational is False)
X(r'Write $0.\overline{1}$ as a fraction.', r'$\dfrac{1}{9}$', rep('0','1')==Q(1,9))
X(r'Between which two whole numbers is $\sqrt{150}$?', '12 and 13', 12<sqrt(150)<13)
