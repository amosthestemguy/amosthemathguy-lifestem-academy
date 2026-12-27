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
def cf(a,b): return r'\dfrac{\rule[-13pt]{0pt}{13pt}\;'+tex(a)+r'\;}{\rule{0pt}{20pt}\;'+tex(b)+r'\;}'
def line(parts,wid,labels,dot=None):
    o=rf'\begin{{tikzpicture}}[font=\small]\draw[semithick](0,0)--({wid},0);'+''.join(rf'\draw[semithick]({i*wid/parts:.3f},.13)--({i*wid/parts:.3f},-.13);' for i in range(parts+1))
    o+=''.join(rf'\node[below] at ({i*wid/parts:.3f},-.12){{{t}}};' for i,t in labels.items())
    return o+(rf'\fill ({dot*wid/parts:.3f},0) circle[radius=2.6pt];' if dot is not None else '')+r'\end{tikzpicture}'
def wall(rows,wid=5.4):
    o=r'\begin{tikzpicture}[font=\small]'
    for r,(n,k) in enumerate(rows):
        for i in range(n): o+=rf'\draw[semithick{",fill=black!20" if i<k else ""}]({i*wid/n:.3f},{-.62*r:.2f}) rectangle ({(i+1)*wid/n:.3f},{-.62*r-.62:.2f});\node at ({(i+.5)*wid/n:.3f},{-.62*r-.31:.2f}){{$\frac{{1}}{{{n}}}$}};'
    return o+r'\end{tikzpicture}'
BR=r'\\[5pt]'
def eq(l,r,v): return solve(Eq(sp.nsimplify(l),sp.nsimplify(r)),x)==[v]
R_=Rational

T('04-01',split=3)
R(r'Multiply or divide the top \textbf{and} the bottom by the same number. To compare, write the fractions with the same denominator.')
F(r'Simplify: \; $\dfrac{42}{56}$', [
 (r'\text{GCF of 42 and 56 is }\blk', r'Greatest number that divides both.'),
 (S+r'\dfrac{42\div\blk}{56\div\blk}', r'Divide top and bottom by the GCF.'),
 (S+r'=\dfrac{\blk}{\blk}', r'Lowest terms.')], ['14','14','14','3','4'])
C('Simplify','18/24','3/4')
C('Simplify','28/42','2/3')
P(r'Find the missing number: \; $\dfrac{3}{8}=\dfrac{?}{40}$', '15', Q(15,40)==Q(3,8))
P(r'Find the missing number: \; $\dfrac{5}{9}=\dfrac{35}{?}$', '63', Q(35,63)==Q(5,9))
P(r'Cross multiply. Is $\dfrac{6}{9}=\dfrac{10}{15}$?', r'yes ($90=90$)', 6*15==90 and 9*10==90)
P(r'Cross multiply. Is $\dfrac{5}{8}=\dfrac{12}{20}$?', r'no ($100\neq 96$)', 5*20==100 and 8*12==96)
P(r'Write $\dfrac{23}{4}$ as a mixed number.', r'$5\dfrac{3}{4}$', Q(23,4)==5+Q(3,4))
P(r'Write $4\dfrac{5}{6}$ as an improper fraction.', r'$\dfrac{29}{6}$', 4+Q(5,6)==Q(29,6))
P(r'Which is greater, $\dfrac{5}{6}$ or $\dfrac{7}{9}$?', r'$\dfrac{5}{6}$', Q(5,6)>Q(7,9))
P(r'Order from least to greatest: \; $\dfrac{2}{3},\;\dfrac{5}{8},\;\dfrac{7}{12}$', r'$\dfrac{7}{12},\;\dfrac{5}{8},\;\dfrac{2}{3}$', sorted([Q(2,3),Q(5,8),Q(7,12)])==[Q(7,12),Q(5,8),Q(2,3)])
M(r'\ifng{Dayo}{Dylan} simplified like this: \; $\dfrac{8}{12}=\dfrac{8-4}{12-4}=\dfrac{4}{8}$. What went wrong? Write the correct answer.', r'\ifng{Dayo}{Dylan} subtracted 4. You must divide by 4. $\dfrac{8}{12}=\dfrac{2}{3}$', Q(8,12)==Q(2,3) and Q(4,8)!=Q(8,12))
W(r'A pack holds 60 tablets. A nurse has 45 tablets left. What fraction of the pack is left? Write it in lowest terms.', r'$\dfrac{3}{4}$', Q(45,60)==Q(3,4))
W(r'Three drill bits measure $\frac{3}{8}$ inch, $\frac{5}{16}$ inch and $\frac{1}{4}$ inch. Write them in order, smallest first.', r'$\dfrac{1}{4}$ inch, $\dfrac{5}{16}$ inch, $\dfrac{3}{8}$ inch', Q(1,4)<Q(5,16)<Q(3,8))
C('Simplify','30/45','2/3',to=X)
X(r'Write $\dfrac{31}{7}$ as a mixed number.', r'$4\dfrac{3}{7}$', Q(31,7)==4+Q(3,7))
X(r'Which is greater, $\dfrac{3}{5}$ or $\dfrac{4}{7}$?', r'$\dfrac{3}{5}$', Q(3,5)>Q(4,7))

T('04-02',split=3)
R(r'Cancel first. Then multiply top by top and bottom by bottom. “Of” means multiply.')
F(r'Multiply: \; $\dfrac{5}{12}\times\dfrac{8}{15}$', [
 (S+r'\dfrac{1}{12}\times\dfrac{8}{\blk}', r'Divide 5 and 15 by 5.'),
 (S+r'=\dfrac{1}{\blk}\times\dfrac{\blk}{3}', r'Divide 8 and 12 by 4.'),
 (S+r'=\dfrac{\blk}{\blk}', r'Multiply what is left.')], ['3','3','2','2','9'])
C('Multiply','3/7*2/5','6/35')
C('Multiply','4/9*3/8','1/6')
C('Multiply','9/16*10/27','5/24')
C('Multiply','2/5*5/6*3/7','1/7')
P(r'Find $\dfrac{4}{7}$ of 35.', '20', Q(4,7)*35==20)
C('Multiply','5/12*9','15/4')
C('Multiply','-7/8*4/21','-1/6')
C('Multiply','(-5/9)@(-6/25)','2/15')
C('Evaluate','(4/5)^2','16/25')
C('Evaluate','(-2/5)^3','-8/125')
M(r'\ifng{Kemi}{Kayla} worked out $\dfrac{2}{3}\times 12$ like this: \; $\dfrac{2\times 12}{3\times 12}=\dfrac{24}{36}$. What went wrong? Write the correct answer.', r'12 is $\dfrac{12}{1}$. Multiply only the top by 12. $\dfrac{24}{3}=8$', Q(2,3)*12==8 and Q(24,36)!=8)
W(r'An adult has about 5 liters of blood. About $\frac{11}{20}$ of blood is plasma. How many liters of plasma is that?', r'$\dfrac{11}{4}=2\dfrac{3}{4}$ liters', Q(11,20)*5==Q(11,4)==2+Q(3,4))
W(r'A board is $\frac{3}{4}$ m long. A carpenter uses $\frac{2}{3}$ of it. How many meters does the carpenter use?', r'$\dfrac{1}{2}$ m', Q(3,4)*Q(2,3)==Q(1,2))
C('Multiply','5/6*9/20','3/8',to=X)
X(r'Find $\dfrac{5}{8}$ of 48.', '30', Q(5,8)*48==30)
C('Evaluate','(3/4)^3','27/64',to=X)

T('04-03',split=3)
R(r'\textbf{Keep, change, flip.} Keep the first fraction. Change $\div$ to $\times$. Flip the second fraction. Then multiply.')
F(r'Divide: \; $\dfrac{4}{9}\div\dfrac{8}{15}$', [
 (S+r'\dfrac{4}{9}\times\dfrac{\blk}{\blk}', r'Keep $\frac{4}{9}$. Change to $\times$. Flip $\frac{8}{15}$.'),
 (S+r'=\dfrac{4\times 15}{9\times 8}=\dfrac{60}{\blk}', r'Multiply across.'),
 (S+r'=\dfrac{\blk}{\blk}', r'Divide top and bottom by 12.')], ['15','8','72','5','6'])
C('Divide','2/3:1/9','6')
C('Divide','3/10:6/5','1/4')
C('Divide','7/12:14/15','5/8')
C('Divide','5/8:3/4','5/6')
C('Divide','3/5:2/7','21/10')
C('Divide','5/7:10','1/14')
C('Divide','9:3/5','15')
C('Divide','-8/15:4/5','-2/3')
C('Divide','-5/12:(-5/6)','1/2')
C('Divide','4/7:(-8/3)','-3/14')
M(r'\ifng{Sola}{Sam} divided $\dfrac{3}{8}\div\dfrac{1}{2}$ like this: \; $\dfrac{8}{3}\times\dfrac{1}{2}=\dfrac{8}{6}=\dfrac{4}{3}$. What went wrong? Write the correct answer.', r'\ifng{Sola}{Sam} flipped the first fraction. Flip the second. $\dfrac{3}{8}\times\dfrac{2}{1}=\dfrac{3}{4}$', Q(3,8)/Q(1,2)==Q(3,4))
W(r'A bottle holds 6 liters of water. One cup holds $\frac{3}{8}$ liter. How many cups can you fill?', r'16 cups', 6/Q(3,8)==16)
W(r'An electrician cuts $\frac{9}{10}$ m of wire into pieces. Each piece is $\frac{3}{20}$ m long. How many pieces are there?', r'6 pieces', Q(9,10)/Q(3,20)==6)
C('Divide','4/5:2/15','6',to=X)
C('Divide','7/8:14','1/16',to=X)
C('Divide','12:3/7','28',to=X)

T('04-04',split=3)
R(r'Find the LCD. Write each fraction with the LCD. Add or subtract the tops. Keep the bottom. Simplify.')
F(r'Subtract: \; $\dfrac{5}{6}-\dfrac{3}{10}$', [
 (r'\text{LCD is }\blk', r'LCM of 6 and 10.'),
 (S+r'\dfrac{\blk}{30}-\dfrac{\blk}{30}', r'$5\times 5$ and $3\times 3$'),
 (S+r'=\dfrac{\blk}{30}=\dfrac{\blk}{\blk}', r'Subtract the tops. Simplify.')], ['30','25','9','16','8','15'])
C('Add','4/11+5/11','9/11')
C('Subtract','13/15-4/15','3/5')
C('Add','1/6+2/3','5/6')
C('Add','3/5+1/4','17/20')
C('Add','5/9+5/6','25/18')
C('Subtract','7/12-1/3','1/4')
C('Subtract','9/10-5/6','1/15')
C('Subtract','1-5/12','7/12')
C('Evaluate','-3/4+2/5','-7/20')
C('Evaluate','1/3-3/4+5/6','5/12')
M(r'\ifng{Bayo}{Ben} added like this: \; $\dfrac{2}{5}+\dfrac{1}{3}=\dfrac{3}{8}$. What went wrong? Write the correct answer.', r'\ifng{Bayo}{Ben} added the bottoms. Use the LCD, 15. $\dfrac{6}{15}+\dfrac{5}{15}=\dfrac{11}{15}$', Q(2,5)+Q(1,3)==Q(11,15))
W(r'A farmer plants \ifng{maize}{corn} on $\frac{2}{5}$ of a field and beans on $\frac{1}{4}$ of it. What fraction of the field is left?', r'$\dfrac{7}{20}$', 1-Q(2,5)-Q(1,4)==Q(7,20))
W(r'The Rhind Papyrus, a \ifng{maths}{math} book from ancient Egypt, writes $\frac{2}{5}$ as $\frac{1}{3}+\frac{1}{15}$. Add the two fractions. Is it correct?', r'$\dfrac{5}{15}+\dfrac{1}{15}=\dfrac{6}{15}=\dfrac{2}{5}$; yes', Q(1,3)+Q(1,15)==Q(2,5))
C('Add','3/8+1/6','13/24',to=X)
C('Subtract','7/9-1/2','5/18',to=X)
C('Evaluate','-2/5+1/2','1/10',to=X)

T('04-05',split=3)
R(r'Change every mixed number to an improper fraction. Multiply. To divide: keep, change, flip. Simplify.')
F(r'Divide: \; $4\dfrac{2}{3}\div 1\dfrac{3}{4}$', [
 (S+r'\dfrac{\blk}{3}\div\dfrac{\blk}{4}', r'$4\times 3+2$ and $1\times 4+3$'),
 (S+r'=\dfrac{14}{3}\times\dfrac{\blk}{\blk}', r'Keep, change, flip.'),
 (S+r'=\dfrac{\blk}{3}=\blk\dfrac{2}{3}', r'Cancel 14 with 7. Write a mixed number.')], ['14','7','4','7','8','2'])
C('Multiply','2_1/3*3','7')
C('Multiply','1_1/4*2_2/5','3')
C('Multiply','5_1/2*4/11','2')
C('Multiply','2_1/2*1_2/3','25/6')
C('Multiply','-2_2/3*1_1/8','-3')
C('Divide','4_1/2:3','3/2')
C('Divide','3_3/4:1_1/4','3')
C('Divide','9:2_1/4','4')
C('Divide','2_4/5:4_2/3','3/5')
C('Divide','-5_1/4:1_1/2','-7/2')
M(r'\ifng{Ngozi}{Nora} multiplied like this: \; $2\dfrac{1}{2}\times 3\dfrac{1}{3}=6\dfrac{1}{6}$. What went wrong? Write the correct answer.', r'\ifng{Ngozi}{Nora} multiplied the wholes and the fractions apart. Use $\dfrac{5}{2}\times\dfrac{10}{3}=\dfrac{25}{3}=8\dfrac{1}{3}$.', Q(5,2)*Q(10,3)==Q(25,3)==8+Q(1,3))
W(r'A plank is $10\frac{1}{2}$ m long. A builder cuts it into shelves $1\frac{3}{4}$ m long. How many shelves are there?', r'6 shelves', Q(21,2)/Q(7,4)==6)
W(r'One batch of bread needs $2\frac{3}{4}$ cups of flour. How much flour do 3 batches need?', r'$8\dfrac{1}{4}$ cups', 3*Q(11,4)==8+Q(1,4))
C('Multiply','1_3/5*2_1/2','4',to=X)
C('Divide','6_2/3:5','4/3',to=X)
C('Divide','3_1/2:1_3/4','2',to=X)

T('04-06',split=3)
R(r'Use the LCD. Add or subtract the fractions, then the wholes. If the top fraction is too small, take 1 from the whole number.')
F(r'Subtract: \; $8\dfrac{1}{4}-3\dfrac{5}{6}$', [
 (S+r'8\dfrac{\blk}{12}-3\dfrac{\blk}{12}', r'The LCD is 12.'),
 (S+r'=7\dfrac{\blk}{12}-3\dfrac{10}{12}', r'$\frac{3}{12}$ is too small. Take 1 from 8: $\frac{12}{12}+\frac{3}{12}$'),
 (S+r'=\blk\dfrac{\blk}{12}', r'Subtract the fractions. Subtract the wholes.')], ['3','10','15','4','5'])
C('Add','1_2/9+3_5/9','4_7/9','m')
C('Add','2_1/5+3_3/10','5_1/2','m')
C('Add','4_3/4+2_5/8','7_3/8','m')
C('Add','3_5/6+1_3/5','5_13/30','m')
C('Subtract','7_7/8-2_5/8','5_1/4','m')
C('Subtract','9_3/5-4_1/3','5_4/15','m')
C('Subtract','7-2_3/8','4_5/8','m')
C('Subtract','8_2/7-3_5/7','4_4/7','m')
C('Subtract','6_1/3-2_3/4','3_7/12','m')
C('Evaluate','10-3_1/4-2_1/2','4_1/4','m')
M(r'\ifng{Uche}{Owen} subtracted like this: \; $7\dfrac{1}{5}-4\dfrac{3}{5}=3\dfrac{2}{5}$. What went wrong? Write the correct answer.', r'\ifng{Uche}{Owen} did $\dfrac{3}{5}-\dfrac{1}{5}$, the wrong way around. Regroup: $6\dfrac{6}{5}-4\dfrac{3}{5}=2\dfrac{3}{5}$', Q(36,5)-Q(23,5)==2+Q(3,5) and Q(36,5)==6+Q(6,5))
W(r'A baby weighed $3\frac{1}{4}$ kg at birth. At two months the baby weighs $5\frac{1}{8}$ kg. How much weight did the baby gain?', r'$1\dfrac{7}{8}$ kg', Q(41,8)-Q(13,4)==1+Q(7,8))
W(r'A truck is $3\frac{4}{5}$ m tall. A bridge is $4\frac{1}{4}$ m above the road. How much space is above the truck?', r'$\dfrac{9}{20}$ m', Q(17,4)-Q(19,5)==Q(9,20))
C('Add','2_3/4+1_5/6','4_7/12','m',to=X)
C('Subtract','9-4_5/7','4_2/7','m',to=X)
C('Subtract','5_1/6-2_1/2','2_2/3','m',to=X)

T('04-07',split=3)
R(r'\textbf{PEMDAS}: Parentheses, Exponents, $\times$ and $\div$ from left to right, then $+$ and $-$ from left to right.')
F(r'Evaluate: \; $\left(\dfrac{3}{4}\right)^2-\dfrac{1}{2}\div 4$', [
 (S+r'\dfrac{\blk}{\blk}-\dfrac{1}{2}\div 4', r'Exponent first.'),
 (S+r'=\dfrac{9}{16}-\dfrac{1}{\blk}', r'Then divide: $\frac{1}{2}\times\frac{1}{4}$'),
 (S+r'=\dfrac{9}{16}-\dfrac{\blk}{16}=\dfrac{\blk}{16}', r'Then subtract. The LCD is 16.')], ['9','16','8','2','7'])
C('Evaluate','1/3+1/2*4/5','11/15')
C('Evaluate','5/8:5/6-1/4','1/2')
C('Evaluate','9/10-3/5:2','3/5')
C('Evaluate','(5/6-1/2)*6/7','2/7')
C('Evaluate','(1/3+1/4):7/8','2/3')
C('Evaluate','(1+1/5)@(1-1/6)','1')
C('Evaluate','(2/5)^2+3/25','7/25')
C('Evaluate','(3/4-1/3)^2','25/144')
P(f"Simplify ${cf('5/6','10/9')}$.", an(Q(3,4)), ev('5/6')/ev('10/9')==Q(3,4))
P(f"Simplify ${cf('1/2+1/4','1-2/5')}$.", an(Q(5,4)), ev('1/2+1/4')/ev('1-2/5')==Q(5,4))
M(r'\ifng{Zainab}{Zoe} evaluated $\dfrac{1}{2}+\dfrac{1}{2}\times\dfrac{2}{3}$ like this: \; $1\times\dfrac{2}{3}=\dfrac{2}{3}$. What went wrong? Write the correct answer.', r'\ifng{Zainab}{Zoe} added first. Multiply first: $\dfrac{1}{2}+\dfrac{1}{3}=\dfrac{5}{6}$', ev('1/2+1/2*2/3')==Q(5,6))
W(r'Two resistors in a circuit are 4 ohms and 12 ohms. Side by side they act like one resistor of $1\div\left(\frac{1}{4}+\frac{1}{12}\right)$ ohms. Work it out.', r'3 ohms', 1/(Q(1,4)+Q(1,12))==3)
W(r'A lens in a camera has a focal length of $1\div\left(\frac{1}{30}+\frac{1}{15}\right)$ cm. Work it out.', r'10 cm', 1/(Q(1,30)+Q(1,15))==10)
C('Evaluate','3/4+1/4*2/3','11/12',to=X)
C('Evaluate','(1/2-1/5)^2','9/100',to=X)
C('Evaluate','7/8-3/4:2','1/2',to=X)

T('04-08',split=3)
R(r'Undo adding or subtracting first. Then multiply both sides by the \textbf{reciprocal} of the coefficient. Or multiply every term by the LCD.')
F(r'Solve: \; $\dfrac{3}{5}x-4=8$', [
 (S+r'\dfrac{3}{5}x=\blk', r'Add 4 to both sides.'),
 (S+r'x=\dfrac{\blk}{\blk}\cdot 12', r'Multiply both sides by the reciprocal of $\frac{3}{5}$.'),
 (S+r'x=\dfrac{\blk}{3}=\blk', r'Multiply. Then divide.'),
 (S+r'\dfrac{3}{5}(\blk)-4=8', r'Check your answer.')], ['12','5','3','60','20','20'])
P(r'Solve $\dfrac{x}{7}=6$.', r'$x=42$', eq(x/7,6,42))
P(r'Solve $\dfrac{5}{8}x=25$.', r'$x=40$', eq(R_(5,8)*x,25,40))
P(r'Solve $-\dfrac{4}{9}x=12$.', r'$x=-27$', eq(-R_(4,9)*x,12,-27))
P(r'Solve $x+\dfrac{2}{7}=\dfrac{6}{7}$.', r'$x=\dfrac{4}{7}$', eq(x+R_(2,7),R_(6,7),R_(4,7)))
P(r'Solve $x-\dfrac{3}{4}=\dfrac{1}{6}$.', r'$x=\dfrac{11}{12}$', eq(x-R_(3,4),R_(1,6),R_(11,12)))
P(r'Solve $\dfrac{x}{4}-5=2$.', r'$x=28$', eq(x/4-5,2,28))
P(r'Solve $\dfrac{5}{6}x+3=18$.', r'$x=18$', eq(R_(5,6)*x+3,18,18))
P(r'Solve $\dfrac{2}{3}x-\dfrac{1}{2}=\dfrac{5}{6}$.', r'$x=2$', eq(R_(2,3)*x-R_(1,2),R_(5,6),2))
P(r'Solve $\dfrac{x}{2}+\dfrac{x}{5}=7$.', r'$x=10$', eq(x/2+x/5,7,10))
P(r'Solve $\dfrac{x+5}{4}=\dfrac{x-1}{2}$.', r'$x=7$', eq((x+5)/4,(x-1)/2,7))
M(r'\ifng{Tunde}{Tyler} solved $\dfrac{2}{3}x=12$ like this: \; $x=\dfrac{2}{3}\cdot 12=8$. What went wrong? Write the correct answer.', r'Multiply by the reciprocal, $\dfrac{3}{2}$, not by $\dfrac{2}{3}$. $x=\dfrac{3}{2}\cdot 12=18$', eq(R_(2,3)*x,12,18))
W(r'A patient has taken $\frac{2}{5}$ of a box of tablets. That is 12 tablets. Write an equation. How many tablets were in the full box?', r'$\dfrac{2}{5}x=12$; 30 tablets', eq(R_(2,5)*x,12,30))
W(r'A problem from ancient Egypt: a number and $\frac{1}{7}$ of it add up to 19. Solve $x+\dfrac{x}{7}=19$.', r'$x=\dfrac{133}{8}=16\dfrac{5}{8}$', eq(x+x/7,19,R_(133,8)) and Q(133,8)==16+Q(5,8))
X(r'Solve $\dfrac{3}{7}x=9$.', r'$x=21$', eq(R_(3,7)*x,9,21))
X(r'Solve $x-\dfrac{1}{5}=\dfrac{1}{2}$.', r'$x=\dfrac{7}{10}$', eq(x-R_(1,5),R_(1,2),R_(7,10)))
X(r'Solve $\dfrac{x}{6}+2=7$.', r'$x=30$', eq(x/6+2,7,30))

T('04-09',split=3)
R(r'The bottom number tells how many equal parts to cut each whole into. The top number tells how many parts to count.')
F(r'Put a dot at $\frac{5}{3}$. \qquad '+line(6,8.4,{0:'0',3:'1',6:'2'}), [
 (r'\text{Cut each whole into }\blk', r'Look at the bottom number.'),
 (r'\text{Count }\blk\text{ parts from 0}', r'Look at the top number.'),
 (S+r'\dfrac{5}{3}=1\dfrac{\blk}{\blk}', r'$5\div 3=1$ R 2'),
 (r'\text{The dot is between }\blk\text{ and }\blk', r'Look at the whole numbers.')], ['3','5','2','3','1','2'])
P(r'What fraction is at the dot?'+BR+line(5,5.6,{0:'0',5:'1'},3), r'$\dfrac{3}{5}$', 'hand: read from the drawing, dot at the 3rd of 5 parts')
P(r'Put a dot at $\frac{5}{8}$.'+BR+line(8,5.6,{0:'0',8:'1'}), r'dot on the 5th mark after 0', Q(5,8)*8==5)
P(r'What fraction is at the dot? Write it as a mixed number too.'+BR+line(8,5.6,{0:'0',4:'1',8:'2'},7), r'$\dfrac{7}{4}=1\dfrac{3}{4}$', Q(7*2,8)==Q(7,4)==1+Q(3,4))
P(r'Which is greater, $\frac{5}{11}$ or $\frac{8}{11}$?', r'$\dfrac{8}{11}$', Q(8,11)>Q(5,11))
P(r'Which is smaller, $\frac{1}{7}$ or $\frac{1}{5}$?', r'$\dfrac{1}{7}$', Q(1,7)<Q(1,5))
P(r'Write in order, smallest first: \; $\frac{1}{6},\;\frac{1}{10},\;\frac{1}{4}$', r'$\dfrac{1}{10},\;\dfrac{1}{6},\;\dfrac{1}{4}$', Q(1,10)<Q(1,6)<Q(1,4))
P(r'Use the wall. Fill the box: \; $\dfrac{3}{6}=\dfrac{1}{\square}$'+BR+wall([(2,1),(6,3)]), '2', Q(3,6)==Q(1,2))
P(r'Use the wall. Fill the box: \; $\dfrac{6}{8}=\dfrac{\square}{4}$'+BR+wall([(4,3),(8,6)]), '3', Q(6,8)==Q(3,4))
C('Add','3/10+5/10','4/5')
C('Subtract','8/9-5/9','1/3')
M(r'\ifng{Sade}{Sadie} says: “8 is more than 5, so $\frac{1}{8}$ is greater than $\frac{1}{5}$.” What went wrong? Which is greater?', r'A bigger bottom number means smaller parts. $\dfrac{1}{5}$ is greater.', Q(1,5)>Q(1,8))
W(r'In a bar of music, the notes add up to 1 whole. A bar has one half note. The rest are quarter notes. How many quarter notes are there?', r'2 quarter notes', (1-Q(1,2))/Q(1,4)==2)
W(r'A jug is full. \ifng{Zainab}{Emma} pours out $\frac{2}{7}$ of the water, then $\frac{3}{7}$ of the full jug. What fraction is left?', r'$\dfrac{2}{7}$', 1-Q(2,7)-Q(3,7)==Q(2,7))
X(r'Which is greater, $\frac{1}{6}$ or $\frac{1}{9}$?', r'$\dfrac{1}{6}$', Q(1,6)>Q(1,9))
C('Add','2/11+6/11','8/11',to=X)
X(r'Between which two whole numbers is $\frac{7}{3}$?', '2 and 3', 2<Q(7,3)<3)

T('04-10',split=3)
R(r'“A fraction of the remainder”: first find what is left. Then take the fraction of \textbf{that}. In a complex fraction, the long bar means divide.')
F(r'A tank holds 240 liters. $\frac{1}{3}$ is used on Monday. $\frac{3}{4}$ of the remainder is used on Tuesday. How much is left?', [
 (S+r'\dfrac{1}{3}\times 240=\blk', r'Used on Monday'),
 (r'240-80=\blk', r'The remainder'),
 (S+r'\dfrac{3}{4}\times\blk=\blk', r'Used on Tuesday'),
 (r'160-120=\blk\text{ liters}', r'What is left')], ['80','160','160','120','40'])
P(r'Round $6\frac{4}{7}$ and $9\frac{2}{9}$ to the nearest whole number.', '7 and 9', math.floor(6+Q(4,7)+Q(1,2))==7 and math.floor(9+Q(2,9)+Q(1,2))==9)
P(r'Round each number to estimate \; $7\dfrac{5}{6}-2\dfrac{1}{7}$.', '6', math.floor(7+Q(5,6)+Q(1,2))-math.floor(2+Q(1,7)+Q(1,2))==6)
P(r'Increase 56 by $\dfrac{3}{8}$.', '77', 56+Q(3,8)*56==77)
P(r'Decrease 90 by $\dfrac{4}{9}$.', '50', 90-Q(4,9)*90==50)
P(r'Find $\dfrac{5}{6}$ of 1 hour 30 minutes.', '1 hour 15 minutes', Q(5,6)*90==75)
P(rf'A price is cut by $\frac{{1}}{{5}}$. The new price is {m(24)}. What was the old price?', m(30), 30*(1-Q(1,5))==24)
P(r'\ifng{Sani}{Carlos} has 84 goats. He sells $\frac{1}{4}$ of them. Then he sells $\frac{2}{3}$ of the remainder. How many are left?', '21 goats', 84*Q(3,4)*Q(1,3)==21)
P(rf'Joy spends $\frac{{1}}{{3}}$ of her money on a bag and $\frac{{1}}{{2}}$ of the remainder on shoes. She has {m(12)} left. How much did she have at first?', m(36), 36*Q(2,3)*Q(1,2)==12)
P(f"Simplify ${cf('5/8','15/16')}$.", an(Q(2,3)), ev('5/8')/ev('15/16')==Q(2,3))
P(f"Simplify ${cf('3/4-1/3','1/2+1/3')}$.", an(Q(1,2)), ev('3/4-1/3')/ev('1/2+1/3')==Q(1,2))
M(r'A shop has 60 eggs. It sells $\frac{1}{4}$ of them, then $\frac{1}{3}$ of the remainder. \ifng{Musa}{Max} worked out what is left: \; $60-15-20=25$. What went wrong? Write the correct answer.', r'\ifng{Musa}{Max} took $\dfrac{1}{3}$ of 60, not of the remainder. $\dfrac{1}{3}$ of 45 is 15. 30 eggs are left.', 60*Q(3,4)*Q(2,3)==30)
W(r'A hospital has 360 masks. It uses $\frac{2}{5}$ of them in week 1 and $\frac{5}{6}$ of the remainder in week 2. How many are left?', '36 masks', 360*Q(3,5)*Q(1,6)==36)
W(r'The heart of a runner beats 64 times a minute at rest. In a race this goes up by $\frac{3}{4}$. How many beats a minute is that?', '112 beats a minute', 64*(1+Q(3,4))==112)
X(r'Increase 40 by $\dfrac{3}{8}$.', '55', 40*(1+Q(3,8))==55)
X(r'Find $\dfrac{3}{4}$ of 1 hour 20 minutes.', '1 hour', Q(3,4)*80==60)
X(f"Simplify ${cf('3','3/7')}$.", '7', 3/Q(3,7)==7)
