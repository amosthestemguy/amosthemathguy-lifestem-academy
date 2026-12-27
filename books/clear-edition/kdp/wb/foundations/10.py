from api import *
m_,k_,p_,q_,r_,u_,v_=symbols('m k p q r u v')
def same(u,v): return expand(u-v)==0
def pic(t): return r'\par\vspace{4pt}\hspace*{1.6em}'+t
def plane(d, x0=-1, x1=6, y0=-1, y1=6, s=.42):
    lab=''.join(r'\node[below,font=\tiny,inner sep=1.5pt] at (%d,0){$%d$};'%(i,i) for i in range(x0,x1+1) if i and i%2==0)+''.join(r'\node[left,font=\tiny,inner sep=1.5pt] at (0,%d){$%d$};'%(i,i) for i in range(y0,y1+1) if i and i%2==0)
    return r'\begin{tikzpicture}[x=%scm,y=%scm,font=\small]\draw[black!35,thin,step=1] (%d,%d) grid (%d,%d);\draw[black,semithick,<->,>=Stealth] (%s,0)--(%s,0) node[right]{\scriptsize$x$};\draw[black,semithick,<->,>=Stealth] (0,%s)--(0,%s) node[above]{\scriptsize$y$};'%(s,s,x0,y0,x1,y1,x0-.8,x1+.8,y0-.8,y1+.8)+lab+d+r'\end{tikzpicture}'
def two(a,b): return r'$\begin{cases}%s\\[2pt] %s\end{cases}$'%(a,b)
def sol(*e):
    "solutions of a system written as expressions equal to 0, as a set of (x,y)"
    return set(solve(e,[x,y],dict=False)) if isinstance(solve(e,[x,y]),list) else {tuple(solve(e,[x,y])[w] for w in (x,y))}

T('10-01',split=3)
R(r'\textbf{Expand:} multiply every term inside by the number outside. \textbf{Factor:} write the GCF outside. Divide each term by it to find what goes inside. \quad $a(b+c)=ab+ac$')
F(r'Factor $12x^2y+18xy^2$.', [
 (r'\text{GCF}=\blk\,xy', r'GCF of 12 and 18. Both terms have $x$ and $y$.'),
 (r'12x^2y\div 6xy=\blk\,x', r'Divide the first term.'),
 (r'18xy^2\div 6xy=\blk\,y', r'Divide the second term.'),
 (r'=\blk\,xy(2x+3y)', r'GCF outside, answers inside')], ['6','2','3','6'])
P(r'Multiply $6a\cdot 4b$.', r'$24ab$', same(6*a_*4*b_,24*a_*b_))
P(r'Divide $28x^2y\div 7x$.', r'$4xy$', simplify(28*x**2*y/(7*x)-4*x*y)==0)
P(r'Expand $6(2x-7)$.', r'$12x-42$', same(6*(2*x-7),12*x-42))
P(r'Expand $-4(3-2y)$.', r'$-12+8y$', same(-4*(3-2*y),-12+8*y))
P(r'Expand and simplify $5(x+2)-3(x-4)$.', r'$2x+22$', same(5*(x+2)-3*(x-4),2*x+22))
P(r'Factor $14n+35$.', r'$7(2n+5)$', same(14*n_+35,7*(2*n_+5)) and gcd(14,35)==7)
P(r'Factor $9y^2-6y$.', r'$3y(3y-2)$', same(9*y**2-6*y,3*y*(3*y-2)))
P(r'Factor $15a^2b+20ab^2-5ab$.', r'$5ab(3a+4b-1)$', same(15*a_**2*b_+20*a_*b_**2-5*a_*b_,5*a_*b_*(3*a_+4*b_-1)))
P(r'Factor $x(p+q)-8(p+q)$.', r'$(p+q)(x-8)$', same(x*(p_+q_)-8*(p_+q_),(p_+q_)*(x-8)))
P(r'Name the property: \; $6+(x+2)=(x+2)+6$.', r'commutative property of addition', 'hand: only the order changed')
M(r'Rosa factored $8x^2+4x=4x(2x)$. What went wrong? Write the correct answer. Check it by expanding.', r'$4x\div 4x=1$, not 0. Rosa lost the 1: $4x(2x+1)$', same(8*x**2+4*x,4*x*(2*x+1)) and not same(8*x**2+4*x,4*x*2*x))
W(r'A clinic buys 36 thermometers at \ifng{\naira 1,700}{\$17} each and 36 boxes of gloves at \ifng{\naira 1,300}{\$13} each. Find the total cost with only one multiplication by 36.', r'\ifng{$36(1{,}700+1{,}300)=108{,}000$; \naira 108,000}{$36(17+13)=1{,}080$; \$1,080}', 36*1700+36*1300==108000 and 36*17+36*13==1080)
W(r'A path 1 m wide goes along two sides of a garden. Its area is $x\cdot 1+y\cdot 1+1$ square meters. A second path is 3 times as large. Write its area with and without parentheses. Find it when $x=9$ and $y=6$.', r'$3(x+y+1)=3x+3y+3$; 48 square meters', same(3*(x+y+1),3*x+3*y+3) and 3*(9+6+1)==48)
X(r'Expand $-2(5x-3)$.', r'$-10x+6$', same(-2*(5*x-3),-10*x+6))
X(r'Factor $16a+24b$.', r'$8(2a+3b)$', same(16*a_+24*b_,8*(2*a_+3*b_)))
X(r'Factor $x^2-11x$.', r'$x(x-11)$', same(x**2-11*x,x*(x-11)))

T('10-02',split=3)
R(r'Put the four terms in two pairs. Take the GCF out of each pair. The two parentheses must match. Take the matching parentheses out as a common factor.')
F(r'Factor $4x+12-xy-3y$.', [
 (r'=\blk(x+3)-y(x+\blk)', r'Take out 4. Take out $-y$.'),
 (r'=(x+3)(\blk-\blk)', r'$(x+3)$ is in both. Take it out.'),
 (r'=4x-xy+12-\blk\,y', r'Check: expand it.')], ['4','3','4','$y$','3'])
def fac(q,a,e,f): P(r'Factor $%s$.'%q, '$%s$'%a, same(e,f))
fac('cx+cy+5x+5y','(x+y)(c+5)',c_*x+c_*y+5*x+5*y,(x+y)*(c_+5))
fac('7a+7b+ma+mb','(a+b)(7+m)',7*a_+7*b_+m_*a_+m_*b_,(a_+b_)*(7+m_))
fac('6x+18+xy+3y','(x+3)(6+y)',6*x+18+x*y+3*y,(x+3)*(6+y))
fac('x^2+4x+7x+28','(x+4)(x+7)',x**2+11*x+28,(x+4)*(x+7))
fac('pq-5p-3q+15','(q-5)(p-3)',p_*q_-5*p_-3*q_+15,(q_-5)*(p_-3))
fac('ab-9a+2b-18','(b-9)(a+2)',a_*b_-9*a_+2*b_-18,(b_-9)*(a_+2))
fac('5x^2+10x+x+2','(x+2)(5x+1)',5*x**2+11*x+2,(x+2)*(5*x+1))
fac('6ax-9ay+2bx-3by','(2x-3y)(3a+b)',6*a_*x-9*a_*y+2*b_*x-3*b_*y,(2*x-3*y)*(3*a_+b_))
fac('4n^3-12n^2-3n+9','(n-3)(4n^2-3)',4*n_**3-12*n_**2-3*n_+9,(n_-3)*(4*n_**2-3))
P(r'Change the order, then factor $mn+20+4n+5m$.', r'$(n+5)(m+4)$', same(m_*n_+20+4*n_+5*m_,(n_+5)*(m_+4)))
M(r'Juan factored $xy+2x-6y-12$ like this: \; $x(y+2)-6(y-2)$. Then the parentheses did not match. What went wrong? Write the correct answer.', r'$-12\div(-6)=+2$. So it is $x(y+2)-6(y+2)=(y+2)(x-6)$.', same(x*y+2*x-6*y-12,(y+2)*(x-6)) and not same(x*y+2*x-6*y-12,x*(y+2)-6*(y-2)))
W(r'Four solar panels fit together into one rectangle. Their areas are $8\cdot 7$, $8\cdot 3$, $2\cdot 7$ and $2\cdot 3$ square meters. Find the sides of the rectangle and its area.', r'$(8+2)(7+3)$: 10 m by 10 m; 100 square meters', 8*7+8*3+2*7+2*3==(8+2)*(7+3)==100)
W(r'The rooms on one floor have areas $x^2$, $6x$, $4x$ and 24 square meters. They make one rectangle. Find its two sides. Find its area when $x=5$.', r'$(x+6)$ m and $(x+4)$ m; $11\cdot 9=99$ square meters', same(x**2+6*x+4*x+24,(x+6)*(x+4)) and 11*9==99==25+30+20+24)
X(r'Factor $nx+ny+3x+3y$.', r'$(x+y)(n+3)$', same(n_*x+n_*y+3*x+3*y,(x+y)*(n_+3)))
X(r'Factor $x^2+6x+2x+12$.', r'$(x+6)(x+2)$', same(x**2+8*x+12,(x+6)*(x+2)))
X(r'Factor $ab-4a-7b+28$.', r'$(b-4)(a-7)$', same(a_*b_-4*a_-7*b_+28,(b_-4)*(a_-7)))

T('10-03',split=3)
R(r'Multiply every term in the first parentheses by every term in the second. \textbf{FOIL:} First, Outer, Inner, Last. Combine like terms.\\ $(a+b)^2=a^2+2ab+b^2$ \qquad $(a-b)^2=a^2-2ab+b^2$ \qquad $(a+b)(a-b)=a^2-b^2$')
F(r'Expand $(3x-4)(x+5)$.', [
 (r'\text{F: }3x\cdot x=\blk\,x^2', r'First terms'),
 (r'\text{O: }3x\cdot 5=\blk\,x\qquad \text{I: }-4\cdot x=-4x', r'Outer terms, then inner terms'),
 (r'\text{L: }-4\cdot 5=\blk', r'Last terms'),
 (r'=3x^2+\blk\,x-20', r'Combine like terms.')], ['3','15','$-20$','11'])
def ex(q,a,e,f): P(r'Expand $%s$.'%q, '$%s$'%a, same(e,f))
ex('(x+4)(x+9)','x^2+13x+36',(x+4)*(x+9),x**2+13*x+36)
ex('(x-7)(x+2)','x^2-5x-14',(x-7)*(x+2),x**2-5*x-14)
ex('(x-6)(x-9)','x^2-15x+54',(x-6)*(x-9),x**2-15*x+54)
ex('(4x+1)(2x-3)','8x^2-10x-3',(4*x+1)*(2*x-3),8*x**2-10*x-3)
ex('(x+8)^2','x^2+16x+64',(x+8)**2,x**2+16*x+64)
ex('(2x-5)^2','4x^2-20x+25',(2*x-5)**2,4*x**2-20*x+25)
ex('(7+y)(7-y)','49-y^2',(7+y)*(7-y),49-y**2)
P(r'Use a special product to work out $104\cdot 96$.', r'$100^2-4^2=9{,}984$', 104*96==100**2-4**2==9984)
ex('(x-2)(x^2+3x-4)','x^3+x^2-10x+8',(x-2)*(x**2+3*x-4),x**3+x**2-10*x+8)
P(r'Expand and simplify $(x+5)(x-1)-(x-3)^2$.', r'$10x-14$', same((x+5)*(x-1)-(x-3)**2,10*x-14))
M(r'Femi wrote $(x+6)^2=x^2+36$. What went wrong? Write the correct answer. Test both with $x=1$.', r'Femi forgot the middle term. $(x+6)^2=x^2+12x+36$. When $x=1$ both are 49, but $1+36=37$.', same((x+6)**2,x**2+12*x+36) and (1+6)**2==1+12+36!=1+36)
W(r'A \ifng{football}{soccer} field is 100 m by 60 m. A running lane $x$ m wide goes all the way round it. Write the total area without parentheses. Find it when $x=2$.', r'$4x^2+320x+6{,}000$; 6,656 square meters', same((100+2*x)*(60+2*x),4*x**2+320*x+6000) and 104*64==6656)
W(r'A square metal plate has sides of $x$ cm. Heat makes each side 0.1 cm longer. Write the new area without parentheses. How much does the area grow when $x=20$?', r'$x^2+0.2x+0.01$; 4.01 square cm', same((x+Rational(1,10))**2,x**2+Rational(1,5)*x+Rational(1,100)) and (Q(201,10))**2-400==Q('4.01'))
X(r'Expand $(x+3)(x-10)$.', r'$x^2-7x-30$', same((x+3)*(x-10),x**2-7*x-30))
X(r'Expand $(x-9)^2$.', r'$x^2-18x+81$', same((x-9)**2,x**2-18*x+81))
X(r'Expand $(5x+2)(5x-2)$.', r'$25x^2-4$', same((5*x+2)*(5*x-2),25*x**2-4))

T('10-04',split=3)
R(r'To factor $x^2+bx+c$, find two numbers that \textbf{multiply to give $c$} and \textbf{add to give $b$}. Take out a GCF first. Check by expanding.')
F(r'Factor $x^2-3x-28$.', [
 (r'(-7)(\blk)=-28', r'Multiply to $-28$.'),
 (r'-7+4=\blk', r'Add to give $b$.'),
 (r'=(x-\blk)(x+\blk)', r'Put the two numbers into the factors.'),
 (r'=x^2+4x-7x-28', r'Check: $4x-7x=\blk\,x$')], ['4','$-3$','7','4','$-3$'])
fac('x^2+8x+15','(x+3)(x+5)',x**2+8*x+15,(x+3)*(x+5))
fac('x^2+12x+32','(x+4)(x+8)',x**2+12*x+32,(x+4)*(x+8))
fac('x^2-9x+14','(x-2)(x-7)',x**2-9*x+14,(x-2)*(x-7))
fac('x^2-12x+36','(x-6)^2',x**2-12*x+36,(x-6)**2)
fac('x^2+5x-24','(x+8)(x-3)',x**2+5*x-24,(x+8)*(x-3))
fac('x^2-7x-18','(x-9)(x+2)',x**2-7*x-18,(x-9)*(x+2))
fac('x^2-x-30','(x-6)(x+5)',x**2-x-30,(x-6)*(x+5))
fac('5x^2-5x-60','5(x-4)(x+3)',5*x**2-5*x-60,5*(x-4)*(x+3))
fac('a^2-9ab+20b^2','(a-4b)(a-5b)',a_**2-9*a_*b_+20*b_**2,(a_-4*b_)*(a_-5*b_))
P(r'Write $x^2+10x+18$ in the form $(x+p)^2+q$.', r'$(x+5)^2-7$', same(x**2+10*x+18,(x+5)**2-7))
M(r'Kim factored $x^2-5x-14=(x+7)(x-2)$. What went wrong? Write the correct answer.', r'$7-2=+5$, not $-5$. The larger number must be negative: $(x-7)(x+2)$', same(x**2-5*x-14,(x-7)*(x+2)) and not same(x**2-5*x-14,(x+7)*(x-2)))
W(r'The floor of a workshop is a rectangle with area $x^2+14x+40$ square meters. It is $x+4$ meters wide. How long is it? Find the length and the width when $x=6$.', r'$x+10$ meters; 16 m by 10 m', same(x**2+14*x+40,(x+4)*(x+10)) and 16*10==36+84+40)
W(r'An engineer writes the height of a cable above a road as $x^2-8x+21$ meters, where $x$ is the distance along the road. Write it in the form $(x+p)^2+q$. What is the lowest height?', r'$(x-4)^2+5$; 5 m, at $x=4$', same(x**2-8*x+21,(x-4)**2+5))
X(r'Factor $x^2+10x+21$.', r'$(x+3)(x+7)$', same(x**2+10*x+21,(x+3)*(x+7)))
X(r'Factor $x^2-11x+18$.', r'$(x-2)(x-9)$', same(x**2-11*x+18,(x-2)*(x-9)))
X(r'Factor $x^2+4x-32$.', r'$(x+8)(x-4)$', same(x**2+4*x-32,(x+8)*(x-4)))

T('10-05',split=3)
R(r'For $ax^2+bx+c$: find two numbers that multiply to give $a\cdot c$ and add to give $b$. Split the middle term. Factor by grouping. \quad Two squares: $a^2-b^2=(a+b)(a-b)$')
F(r'Factor $2x^2+11x+12$.', [
 (r'a\cdot c=2\cdot 12=\blk', r'Multiply to this. Add to 11.'),
 (r'8\cdot\blk=24,\quad 8+3=11', r'Find the two numbers.'),
 (r'=2x^2+8x+3x+12', r'Split the middle term.'),
 (r'=\blk\,x(x+4)+\blk(x+4)', r'Factor each pair.'),
 (r'=(x+4)(2x+\blk)', r'Take out $(x+4)$.')], ['24','3','2','3','3'])
fac('2x^2+9x+4','(x+4)(2x+1)',2*x**2+9*x+4,(x+4)*(2*x+1))
fac('3x^2+11x+6','(x+3)(3x+2)',3*x**2+11*x+6,(x+3)*(3*x+2))
fac('5x^2-12x+4','(x-2)(5x-2)',5*x**2-12*x+4,(x-2)*(5*x-2))
fac('2x^2+5x-12','(x+4)(2x-3)',2*x**2+5*x-12,(x+4)*(2*x-3))
fac('6x^2-x-2','(3x-2)(2x+1)',6*x**2-x-2,(3*x-2)*(2*x+1))
fac('9x^3+21x^2+6x','3x(x+2)(3x+1)',9*x**3+21*x**2+6*x,3*x*(x+2)*(3*x+1))
fac('x^2-100','(x+10)(x-10)',x**2-100,(x+10)*(x-10))
fac('9x^2-16y^2','(3x+4y)(3x-4y)',9*x**2-16*y**2,(3*x+4*y)*(3*x-4*y))
fac('5x^2-20','5(x+2)(x-2)',5*x**2-20,5*(x+2)*(x-2))
P(r'Work out $73^2-27^2$ without squaring.', r'$100\cdot 46=4{,}600$', 73**2-27**2==100*46==4600)
M(r'Amy factored $x^2-36=(x-6)^2$. What went wrong? Write the correct answer.', r'$(x-6)^2=x^2-12x+36$. Two squares need one plus and one minus: $(x+6)(x-6)$', same(x**2-36,(x+6)*(x-6)) and same((x-6)**2,x**2-12*x+36))
W(r'A steel pipe has an outside radius of 13 cm and an inside radius of 8 cm. Find the area of the ring at its end. Use $\pi=\frac{22}{7}$. Do not square 13 or 8.', r'$\frac{22}{7}(13+8)(13-8)=\frac{22}{7}\cdot 21\cdot 5=330$ square cm', Q(22,7)*(13**2-8**2)==330)
W(r'A square plot of land has side 58 m. A square house on it has side 12 m. Find the area of land left, without squaring.', r'$(58+12)(58-12)=70\cdot 46=3{,}220$ square meters', 58**2-12**2==70*46==3220)
X(r'Factor $3x^2+10x+3$.', r'$(x+3)(3x+1)$', same(3*x**2+10*x+3,(x+3)*(3*x+1)))
X(r'Factor $49x^2-4$.', r'$(7x+2)(7x-2)$', same(49*x**2-4,(7*x+2)*(7*x-2)))
X(r'Factor $4x^2-36$.', r'$4(x+3)(x-3)$', same(4*x**2-36,4*(x+3)*(x-3)))

T('10-06',split=3)
R(r'\textbf{Simplify:} factor, then cancel factors only. \textbf{Add or subtract:} change every fraction to the LCM of the bottoms. \textbf{Multiply:} tops together, bottoms together. \textbf{Divide:} multiply by the reciprocal.')
F(r'Write $\dfrac{x+3}{2}-\dfrac{x-1}{5}$ as one fraction.', [
 (r'=\dfrac{5(x+3)-\blk(x-1)}{10}', r'The LCM of 2 and 5 is 10. Keep the parentheses.'),
 (r'=\dfrac{5x+15-2x+\blk}{10}', r'$-2\cdot(-1)=+2$'),
 (r'=\dfrac{\blk\,x+\blk}{10}', r'Combine like terms.')], ['2','2','3','17'])
def one(i,q,a,e,f,t=''): P(r'%s $%s$%s.'%(i,q,t), '$%s$'%a, simplify(e-f)==0)
one('Simplify',r'\dfrac{15a^2b}{20ab}',r'\frac{3a}{4}',15*a_**2*b_/(20*a_*b_),3*a_/4)
one('Simplify',r'\dfrac{6x-18}{x-3}','6',(6*x-18)/(x-3),6)
one('Simplify',r'\dfrac{x^2-25}{3x+15}',r'\frac{x-5}{3}',(x**2-25)/(3*x+15),(x-5)/3)
one('Simplify',r'\dfrac{x^2+7x+10}{x^2-4}',r'\frac{x+5}{x-2}',(x**2+7*x+10)/(x**2-4),(x+5)/(x-2))
one('Write',r'\dfrac{x}{3}+\dfrac{x}{5}',r'\frac{8x}{15}',x/3+x/5,8*x/15,' as one fraction')
one('Write',r'\dfrac{x+4}{2}-\dfrac{x-2}{3}',r'\frac{x+16}{6}',(x+4)/2-(x-2)/3,(x+16)/6,' as one fraction')
one('Write',r'\dfrac{4}{x}-\dfrac{5}{3x}',r'\frac{7}{3x}',4/x-5/(3*x),7/(3*x),' as one fraction')
one('Simplify',r'\dfrac{2a}{9}\cdot\dfrac{3}{8a^2}',r'\frac{1}{12a}',2*a_/9*3/(8*a_**2),1/(12*a_))
one('Simplify',r'\dfrac{5x}{6}\div\dfrac{10x^2}{9}',r'\frac{3}{4x}',5*x/6/(10*x**2/9),3/(4*x))
P(r'Solve $\dfrac{4}{x}=\dfrac{6}{x+3}$.', r'$x=6$', solve(4*(x+3)-6*x)==[6])
M(r'Ali wrote $\dfrac{x+8}{8}=x$ because ``the 8s cancel.\textquotedblright\ What went wrong? Test it with $x=8$. Can the fraction be simplified?', r'8 is a term on top, not a factor. When $x=8$ the value is $\frac{16}{8}=2$, not 8. It cannot be simplified.', Q(8+8,8)==2)
W(r'A nurse walks $d$ km to a village at 4 km/h and comes back by bicycle at 12 km/h. Write the total time as one fraction. The whole trip takes 2 hours. Find $d$.', r'$\frac{d}{4}+\frac{d}{12}=\frac{d}{3}$; $d=6$ km', simplify(x/4+x/12-x/3)==0 and solve(x/3-2)==[6])
W(r'Pump A fills a tank in $x$ hours. Pump B takes $2x$ hours. In 1 hour they fill $\frac{1}{x}+\frac{1}{2x}$ of the tank. Write this as one fraction. Together they fill the tank in 4 hours. Find $x$.', r'$\frac{3}{2x}$; $\frac{3}{2x}=\frac14$, so $x=6$', simplify(1/x+1/(2*x)-3/(2*x))==0 and solve(3*4-2*x)==[6])
X(r'Simplify $\dfrac{10xy}{25x}$.', r'$\frac{2y}{5}$', simplify(10*x*y/(25*x)-2*y/5)==0)
X(r'Write $\dfrac{x}{4}+\dfrac{x}{6}$ as one fraction.', r'$\frac{5x}{12}$', simplify(x/4+x/6-5*x/12)==0)
X(r'Simplify $\dfrac{x^2-1}{x+1}$.', r'$x-1$', simplify((x**2-1)/(x+1)-(x-1))==0)

T('10-07',split=3)
R(r'Make one side 0. Factor. Set each factor equal to 0 and solve. Check. Never divide both sides by $x$.\\ If it does not factor: $x=\dfrac{-b\pm\sqrt{b^2-4ac}}{2a}$')
F(r'Solve $x^2=3x+28$.', [
 (r'x^2-3x-\blk=0', r'Subtract $3x$ and 28.'),
 (r'(x-7)(x+\blk)=0', r'Multiply to $-28$. Add to $-3$.'),
 (r'x-7=0\text{ or }x+4=0', r'One factor must be 0.'),
 (r'x=\blk\text{ or }x=\blk', r'Solve each one.')], ['28','4','7','$-4$'])
def qu(q,a,e,s): P(q if q.startswith('Use') else r'Solve $%s$.'%q, a, set(solve(e,x))==set(s))
qu('(x-9)(x+2)=0',r'$x=9$ or $x=-2$',(x-9)*(x+2),[9,-2])
qu('x^2-9x+20=0',r'$x=4$ or $x=5$',x**2-9*x+20,[4,5])
qu('x^2+3x-18=0',r'$x=3$ or $x=-6$',x**2+3*x-18,[3,-6])
qu('x^2-49=0',r'$x=7$ or $x=-7$',x**2-49,[7,-7])
qu('x^2-14x+49=0',r'$x=7$',x**2-14*x+49,[7])
qu('x^2=6x',r'$x=0$ or $x=6$',x**2-6*x,[0,6])
qu('x^2=5x+24',r'$x=8$ or $x=-3$',x**2-5*x-24,[8,-3])
qu('3x^2-10x+3=0',r'$x=3$ or $x=\frac13$',3*x**2-10*x+3,[3,Rational(1,3)])
qu('(x+1)(x+6)=24',r'$x=2$ or $x=-9$',(x+1)*(x+6)-24,[2,-9])
P(r'Use the formula to solve $x^2-2x-5=0$ to two decimal places.', r'$x\approx 3.45$ or $x\approx -1.45$', [round(float(v),2) for v in sorted(solve(x**2-2*x-5))]==[-1.45,3.45])
M(r'Uche solved $x^2=8x$ by dividing both sides by $x$. Uche got $x=8$ only. What went wrong? Write the correct answer.', r'Dividing by $x$ loses the root 0. $x(x-8)=0$, so $x=0$ or $x=8$', set(solve(x**2-8*x))=={0,8})
W(r'A ball is thrown up from the ground. After $t$ seconds its height is about $15t-5t^2$ meters. When does it land? At what times is it 10 m high?', r'after 3 seconds; at 1 second and at 2 seconds', set(solve(15*x-5*x**2))=={0,3} and set(solve(15*x-5*x**2-10))=={1,2})
W(r'A solar panel is 6 dm longer than it is wide. Its area is 160 square dm. Write an equation. Find its sides.', r'$w(w+6)=160$; 10 dm by 16 dm', set(solve(x*(x+6)-160))=={10,-16})
X(r'Solve $x^2+6x+8=0$.', r'$x=-2$ or $x=-4$', set(solve(x**2+6*x+8))=={-2,-4})
X(r'Solve $x^2=100$.', r'$x=10$ or $x=-10$', set(solve(x**2-100))=={10,-10})
X(r'Solve $x^2-4x=0$.', r'$x=0$ or $x=4$', set(solve(x**2-4*x))=={0,4})

T('10-08',split=3)
R(r'Get one letter alone in one equation. Put what it equals, in parentheses, into the \textbf{other} equation. Solve. Put that value back to find the other letter. Check in both equations.')
F(r'Solve: '+two('y=2x-5','3x+4y=13'), [
 (r'3x+4(\blkl)=13', r'Put $2x-5$ in place of $y$.'),
 (r'3x+8x-\blk=13', r'Multiply both terms by 4.'),
 (r'11x=33,\quad x=\blk', r'Combine. Add 20. Divide by 11.'),
 (r'y=2(3)-5=\blk', r'Put $x=3$ into $y=2x-5$.')], ['$2x-5$','20','3','1'])
def sy(a,b,e1,e2,s,ans=None): P(r'Solve: '+two(a,b), ans or '$x=%s$, $y=%s$'%s, sol(e1,e2)=={s} if ans is None else sol(e1,e2)==s)
sy('y=3x','x+y=20',y-3*x,x+y-20,(5,15))
sy('x=y+4','x+3y=16',x-y-4,x+3*y-16,(7,3))
sy('y=x-1','y=-3x+11',y-x+1,y+3*x-11,(3,2))
sy('y=2x+3','4x-y=5',y-2*x-3,4*x-y-5,(4,11))
sy('x+y=10','2x-y=8',x+y-10,2*x-y-8,(6,4))
sy('3x+y=5','2x+5y=-1',3*x+y-5,2*x+5*y+1,(2,-1))
sy('x-2y=9','3x+4y=-3',x-2*y-9,3*x+4*y+3,(3,-3))
sy(r'\frac{x}{2}+\frac{y}{4}=5','y=x+2',x/2+y/4-5,y-x-2,(6,8))
sy('y=x+6','y=x^2',y-x-6,y-x**2,{(3,9),(-2,4)},r'$x=3$, $y=9$ or $x=-2$, $y=4$')
sy('y=2x-1','y=x^2-4',y-2*x+1,y-x**2+4,{(3,5),(-1,-3)},r'$x=3$, $y=5$ or $x=-1$, $y=-3$')
M(r'Bayo solved $y=x-4$ and $5x-2y=17$ like this: \; $5x-2x-4=17$, so $x=7$. What went wrong? Write the correct answer.', r'Bayo did not use parentheses. $5x-2(x-4)=17$ gives $3x+8=17$, so $x=3$, $y=-1$', sol(y-x+4,5*x-2*y-17)=={(3,-1)} and 5*7-2*7-4==17)
W(r'A hospital has 63 doctors and nurses altogether. There are 6 times as many nurses as doctors. How many of each are there?', r'9 doctors, 54 nurses', sol(x+y-63,y-6*x)=={(9,54)})
W(r'A phone case costs \ifng{\naira 1,500}{\$15} less than a charger. Together they cost \ifng{\naira 6,500}{\$65}. Write two equations. Find each price.', r'\ifng{$c=p+1{,}500$, $c+p=6{,}500$; case \naira 2,500, charger \naira 4,000}{$c=p+15$, $c+p=65$; case \$25, charger \$40}', sol(y-x-1500,x+y-6500)=={(2500,4000)} and sol(y-x-15,x+y-65)=={(25,40)})
X(r'Solve $y=4x$ and $x+y=30$.', r'$x=6$, $y=24$', sol(y-4*x,x+y-30)=={(6,24)})
X(r'Solve $x=y+1$ and $x+2y=13$.', r'$x=5$, $y=4$', sol(x-y-1,x+2*y-13)=={(5,4)})
X(r'Solve $y=x-6$ and $y=-x+2$.', r'$x=4$, $y=-2$', sol(y-x+6,y+x-2)=={(4,-2)})

T('10-09',split=3)
R(r'Make the coefficients of one letter match. \textbf{Opposite signs: add} the equations. \textbf{Same sign: subtract} them. Solve. Put the value back to find the other letter.')
F(r'Solve: '+two('4x+3y=17','3x-2y=0'), [
 (r'8x+6y=\blk', r'Equation 1 times 2'),
 (r'9x-6y=\blk', r'Equation 2 times 3'),
 (r'\blk\,x=34,\quad x=\blk', r'Add. The $y$ terms are gone.'),
 (r'4(2)+3y=17,\quad y=\blk', r'Put $x=2$ into equation 1.')], ['34','0','17','2','3'])
sy('x+y=14','x-y=6',x+y-14,x-y-6,(10,4))
sy('4x+3y=24','2x-3y=-6',4*x+3*y-24,2*x-3*y+6,(3,4))
sy('5x+y=17','2x+y=8',5*x+y-17,2*x+y-8,(3,2))
sy('3x+4y=11','3x-y=1',3*x+4*y-11,3*x-y-1,(1,2))
sy('3x+2y=19','2x-y=1',3*x+2*y-19,2*x-y-1,(3,5))
sy('x+3y=10','4x+5y=19',x+3*y-10,4*x+5*y-19,(1,3))
sy('2x+5y=16','3x-4y=1',2*x+5*y-16,3*x-4*y-1,(3,2))
sy('5x+3y=1','2x+7y=12',5*x+3*y-1,2*x+7*y-12,(-1,2))
P(r'Solve: '+two(r'\frac{6}{x}+\frac{4}{y}=4',r'\frac{3}{x}-\frac{4}{y}=-1'), r'$x=3$, $y=2$', Q(6,3)+Q(4,2)==4 and Q(3,3)-Q(4,2)==-1)
P(r'Use the formula to solve: '+two('2x+y=8','x+3y=9'), r'$D=5$; $x=3$, $y=2$', 2*3-1*1==5 and sol(2*x+y-8,x+3*y-9)=={(3,2)})
M(r'Ngozi subtracted $2x-3y=1$ from $2x+5y=17$. Ngozi wrote $2y=16$. What went wrong? Write the correct answer for $x$ and $y$.', r'$5y-(-3y)=8y$, not $2y$. $8y=16$, so $y=2$ and $x=\frac72$', sol(2*x-3*y-1,2*x+5*y-17)=={(Rational(7,2),2)})
W(r'A nurse orders 4 boxes of masks and 3 bottles of hand gel for \ifng{\naira 11,000}{\$55}. Another order is 2 boxes and 3 bottles for \ifng{\naira 7,000}{\$35}. Find the price of a box and of a bottle.', r'\ifng{box \naira 2,000, bottle \naira 1,000}{box \$10, bottle \$5}', sol(4*x+3*y-11000,2*x+3*y-7000)=={(2000,1000)} and sol(4*x+3*y-55,2*x+3*y-35)=={(10,5)})
W(r'2 kg of copper wire and 5 kg of steel wire have a volume of 864 cm$^3$. 1 kg of copper wire and 2 kg of steel wire have a volume of 368 cm$^3$. Find the volume of 1 kg of each.', r'copper 112 cm$^3$, steel 128 cm$^3$', sol(2*x+5*y-864,x+2*y-368)=={(112,128)})
X(r'Solve $x+y=17$ and $x-y=1$.', r'$x=9$, $y=8$', sol(x+y-17,x-y-1)=={(9,8)})
X(r'Solve $4x+y=15$ and $x+y=6$.', r'$x=3$, $y=3$', sol(4*x+y-15,x+y-6)=={(3,3)})
X(r'Solve $3x+2y=12$ and $5x-2y=4$.', r'$x=2$, $y=3$', sol(3*x+2*y-12,5*x-2*y-4)=={(2,3)})

T('10-10',split=2)
R(r'The point where two lines \textbf{cross} makes \textbf{both} equations true. Make a table for each line. Draw both lines. Read the crossing point. Check it in both equations. Lines with the same slope never cross.')
F(r'Solve $y=x+2$ and $y=8-2x$ from tables.', [
 (r'\begin{array}{|c|c|c|c|}\hline x&0&2&4\\\hline x+2&2&\blk&6\\\hline 8-2x&8&\blk&\blk\\\hline\end{array}', r'Put each $x$ into both rules.'),
 (r'x=2,\quad y=\blk', r'The two rows match here. The lines cross at this point.')], ['4','4','0','4'])
ln=lambda a,b: r'\draw[very thick] %s--%s;'%(a,b)
P(r'Use the graph to solve $y=x+1$ and $y=5-x$. Check in both equations.'+pic(plane(ln('(-1,0)','(5,6)')+ln('(-1,6)','(6,-1)')+r'\node[right,font=\scriptsize] at (4.1,4.7){$y=x+1$};\node[right,font=\scriptsize] at (4.6,.8){$y=5-x$};')), r'$x=2$, $y=3$', sol(y-x-1,y-5+x)=={(2,3)})
P(r'Draw graphs to solve $y=x-2$ and $y=4-x$.'+pic(plane('',-2,5,-3,5)), r'$x=3$, $y=1$', sol(y-x+2,y-4+x)=={(3,1)})
P(r'Draw graphs to solve $y=2x+1$ and $y=x+3$.'+pic(plane('',-1,5,-1,6)), r'$x=2$, $y=5$', sol(y-2*x-1,y-x-3)=={(2,5)})
P(r'Draw graphs to solve $x+y=4$ and $y=3x$.'+pic(plane('',-1,5,-1,6)), r'$x=1$, $y=3$', sol(x+y-4,y-3*x)=={(1,3)})
P(r'Do $y=3x+4$ and $y=3x-1$ cross? Why?', r'No. Both slopes are 3, so the lines are parallel.', solve([y-3*x-4,y-3*x+1],[x,y])==[])
P(r'Do $y=2x+5$ and $y=-2x+5$ cross? If so, where?', r'Yes, at $(0,5)$', sol(y-2*x-5,y+2*x-5)=={(0,5)})
P(r'Find where $y=x^2$ meets $y=3x-2$. Use algebra.', r'$(1,1)$ and $(2,4)$', sol(y-x**2,y-3*x+2)=={(1,1),(2,4)})
P(r'Find where $y=x^2$ meets $y=x+12$. Use algebra.', r'$(-3,9)$ and $(4,16)$', sol(y-x**2,y-x-12)=={(-3,9),(4,16)})
P(r'Where do $y=x+3$ and $y=9-x$ cross? Where does each line meet the $x$-axis?', r'$(3,6)$; $(-3,0)$ and $(9,0)$', sol(y-x-3,y-9+x)=={(3,6)})
P(r'Use Problem 9. The two lines and the $x$-axis make a triangle. Find its area.', r'36 square units', Q(1,2)*(9+3)*6==36)
M(r'Carla read the crossing point of $y=x+1$ and $y=2x-1$ as $(3,2)$. Check it in both equations. What went wrong? Write the correct point.', r'Carla wrote $y$ first. $2\ne 3+1$. The point is $(2,3)$.', sol(y-x-1,y-2*x+1)=={(2,3)})
W(r'Plan A costs \ifng{\naira 3,000 plus \naira 500}{\$30 plus \$5} for each GB of data. Plan B costs \ifng{\naira 1,000 plus \naira 1,000}{\$10 plus \$10} for each GB. For how many GB do they cost the same? Which is cheaper for 6 GB?', r'4 GB (\ifng{\naira 5,000}{\$50}); plan A', solve(3000+500*x-1000-1000*x)==[4] and solve(30+5*x-10-10*x)==[4] and 3000+500*6<1000+1000*6 and 30+5*4==50 and 30+30<10+60)
W(r'Tank A has 90 liters and loses 6 liters a minute. Tank B has 10 liters and gains 4 liters a minute. When do they hold the same amount? How much?', r'after 8 minutes; 42 liters', sol(y-90+6*x,y-10-4*x)=={(8,42)})
X(r'Do $y=x+7$ and $y=x-7$ cross?', r'No. They are parallel.', solve([y-x-7,y-x+7],[x,y])==[])
X(r'Where do $y=x$ and $y=10-x$ cross?', r'$(5,5)$', sol(y-x,y-10+x)=={(5,5)})
X(r'Is $(2,7)$ on both $y=3x+1$ and $y=9-x$?', r'yes', 3*2+1==7==9-2)

T('10-11',split=2)
R(r'Two unknowns need two facts. Say what each letter means. Write one equation for each fact. Solve. Answer in words. Check with the story.')
F(r'A school bus lot has cars and tricycles: 15 vehicles and 54 wheels. How many of each?', [
 (r'c+t=\blk', r'How many vehicles'),
 (r'4c+3t=\blk', r'How many wheels'),
 (r'3c+3t=\blk', r'Equation 1 times 3'),
 (r'c=\blk,\quad t=\blk', r'Subtract. Then use $c+t=15$.')], ['15','54','45','9','6'])
assert sol(x+y-15,4*x+3*y-54)=={(9,6)}
P(r'Two numbers add up to 31. Their difference is 7. Find them.', r'19 and 12', sol(x+y-31,x-y-7)=={(19,12)})
P(r'2 pens and 5 notebooks cost \ifng{\naira 3,400}{\$17}. 2 pens and 3 notebooks cost \ifng{\naira 2,200}{\$11}. Find each price.', r'\ifng{pen \naira 200, notebook \naira 600}{pen \$1, notebook \$3}', sol(2*x+5*y-3400,2*x+3*y-2200)=={(200,600)} and sol(2*x+5*y-17,2*x+3*y-11)=={(1,3)})
P(r'150 people visit a museum. Adults pay \ifng{\naira 800 and children pay \naira 300. The total is \naira 85,000}{\$8 and children pay \$3. The total is \$850}. How many adults and how many children?', r'80 adults, 70 children', sol(x+y-150,800*x+300*y-85000)=={(80,70)} and sol(x+y-150,8*x+3*y-850)=={(80,70)})
P(r'The perimeter of a rectangle is 54 cm. It is 7 cm longer than it is wide. Find its sides.', r'17 cm by 10 cm', sol(2*x+2*y-54,x-y-7)=={(17,10)})
P(r'Two angles add up to $90^\circ$. One is 4 times the other. Find them.', r'$18^\circ$ and $72^\circ$', sol(x+y-90,y-4*x)=={(18,72)})
P(r'A mother is 5 times as old as her son. In 6 years she will be 3 times as old. How old are they now?', r'mother 30, son 6', sol(x-5*y,x+6-3*(y+6))=={(30,6)})
P(r'The digits of a two-digit number add up to 12. Turned round, the number is 18 more. Find it.', r'57', [n for n in range(10,100) if n//10+n%10==12 and 10*(n%10)+n//10==n+18]==[57])
P(r'A boat goes 36 km down a river in 2 hours. It comes back in 3 hours. Find the speed of the boat in still water and the speed of the river.', r'boat 15 km/h, river 3 km/h', sol(x+y-18,x-y-12)=={(15,3)})
P(r'\ifng{\naira 500,000}{\$5,000} is saved, part at 4\% and part at 8\% simple interest. One year\textquotesingle s interest is \ifng{\naira 28,000}{\$280}. How much is at each rate?', r'\ifng{\naira 300,000 at 4\%, \naira 200,000 at 8\%}{\$3,000 at 4\%, \$2,000 at 8\%}', sol(x+y-500000,4*x+8*y-2800000)=={(300000,200000)} and sol(x+y-5000,4*x+8*y-28000)=={(3000,2000)})
P(r'A soap maker pays \ifng{\naira 12,000}{\$120} for a stall and \ifng{\naira 200}{\$2} for each bar. A bar sells for \ifng{\naira 500}{\$5}. How many bars must be sold to break even?', r'40 bars', solve(500*x-12000-200*x)==[40] and solve(5*x-120-2*x)==[40])
M(r'A father is 4 times as old as his daughter. In 5 years he will be 3 times as old. Dele wrote $f=4d$ and $f+5=3d$. What went wrong? Write the correct equations. Find both ages now.', r'In 5 years \textbf{both} are 5 years older: $f+5=3(d+5)$. Father 40, daughter 10', sol(x-4*y,x+5-3*(y+5))=={(40,10)})
W(r'A lab has a salt solution of 10\% and one of 30\%. A chemist mixes $x$ mL of the first with $y$ mL of the second. The result is 200 mL at 25\%. Write two equations. Find $x$ and $y$.', r'$x+y=200$, $0.1x+0.3y=50$; 50 mL and 150 mL', sol(x+y-200,x/10+3*y/10-50)=={(50,150)} and Q(25,100)*200==50)
W(r'A basketball team scores 26 baskets, some worth 2 points and some worth 3. The total is 60 points. How many of each?', r'18 two-point, 8 three-point', sol(x+y-26,2*x+3*y-60)=={(18,8)})
X(r'Two numbers add up to 40. Their difference is 12. Find them.', r'26 and 14', sol(x+y-40,x-y-12)=={(26,14)})
X(r'Hens and goats: 12 heads and 34 legs. How many of each?', r'7 hens, 5 goats', sol(x+y-12,2*x+4*y-34)=={(7,5)})
X(r'Two angles add up to $180^\circ$. One is $50^\circ$ more. Find them.', r'$65^\circ$ and $115^\circ$', sol(x+y-180,y-x-50)=={(65,115)})
