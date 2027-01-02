from api import *
def rd(v,shown,d): return near(v,shown,.5*10**-d)
def seq(f,k): return [f(i) for i in range(1,k+1)]
def rec(a,f,k):
    o=[a]
    while len(o)<k: o.append(f(o[-1]))
    return o
FR=lambda a,b: r'\vcenter{\vskip3pt\hbox{$\dfrac{%s}{%s}$}\vskip3pt}'%(a,b)

T('12-097',split=3)
R(r'Explicit rule: put the position $n$ in the formula. Recursive rule: $a_{n-1}$ is the term before $a_n$. Factorial: multiply down to 1, and $0!=1$.')
F(r'Write the first four terms: \; $a_1=3$, \; $a_n=2a_{n-1}+4$', [
 (r'a_1=3', r'Given.'),
 (r'a_2=2(\blk)+4=\blk', r'Use $a_1$.'),
 (r'a_3=2(\blk)+4=24', r'Use $a_2$.'),
 (r'a_4=2(\blk)+4=\blk', r'Use $a_3$.')], ['3','10','10','24','52'])
assert rec(3,lambda a:2*a+4,4)==[3,10,24,52]
P(r'Write the first four terms: \; $a_n=5n-3$', '$2,7,12,17$', seq(lambda n:5*n-3,4)==[2,7,12,17])
P(r'Write the first four terms: \; $a_n=n^2+2$', '$3,6,11,18$', seq(lambda n:n*n+2,4)==[3,6,11,18])
P(r'Write the first four terms: \; $a_n=(-1)^n\cdot 4n$', '$-4,8,-12,16$', seq(lambda n:(-1)**n*4*n,4)==[-4,8,-12,16])
P(r'Find $a_{40}$ for $a_n=3n+8$.', '128', 3*40+8==128)
P(r'Write the first four terms: \newline $a_1=12$, $a_n=a_{n-1}-5$', '$12,7,2,-3$', rec(12,lambda a:a-5,4)==[12,7,2,-3])
P(r'Write the first four terms: \newline $a_1=2$, $a_n=3a_{n-1}-1$', '$2,5,14,41$', rec(2,lambda a:3*a-1,4)==[2,5,14,41])
P(r'Write an explicit rule: \; $8, 14, 20, 26, \ldots$', '$a_n=6n+2$', seq(lambda n:6*n+2,4)==[8,14,20,26])
P(r'Write an explicit rule: \; $\dfrac13,\dfrac25,\dfrac37,\dfrac49,\ldots$', r'$a_n=\frac{n}{2n+1}$', seq(lambda n:Q(n,2*n+1),4)==[Q(1,3),Q(2,5),Q(3,7),Q(4,9)])
P(r'Write a recursive rule: \; $5, 15, 45, 135, \ldots$', '$a_1=5$, $a_n=3a_{n-1}$', rec(5,lambda a:3*a,4)==[5,15,45,135])
P(r'Write a recursive rule: \; $40, 33, 26, 19, \ldots$', '$a_1=40$, $a_n=a_{n-1}-7$', rec(40,lambda a:a-7,4)==[40,33,26,19])
P(r'Evaluate $\dfrac{9!}{6!}$.', '504', factorial(9)//factorial(6)==504)
P(r'Evaluate $\dfrac{10!}{4!\,6!}$.', '210', Q(factorial(10),factorial(4)*factorial(6))==210)
M(r'A student writes $\dfrac{8!}{4!}=2!=2$. What went wrong? Write the correct answer.', r'You cannot divide 8 by 4 inside the factorials. Cancel $4!$: $8\cdot7\cdot6\cdot5=1{,}680$', Q(factorial(8),factorial(4))==1680)
W(r'A book from the year 1202 by Leonardo of Pisa (Fibonacci) has this sequence: $1, 1, 2, 3, 5, 8, \ldots$ Each term is the sum of the two terms before it. Write the next four terms.', '13, 21, 34, 55', (5+8,8+13,13+21,21+34)==(13,21,34,55))
W(r'A water tank holds 100 gallons. Each week half of the water is used. Then 20 gallons are added. So $a_1=100$ and $a_n=\frac12a_{n-1}+20$. Write the first four terms.', '$100, 70, 55, 47.5$ gallons', rec(Q(100),lambda a:a/2+20,4)==[100,70,55,Q(95,2)])
X(r'Find $a_{10}$ for $a_n=7n-5$.','65',7*10-5==65)
X(r'Evaluate $\dfrac{6!}{4!}$.','30',factorial(6)//factorial(4)==30)
X(r'$a_1=4$, $a_n=3a_{n-1}-2$. Find $a_3$.','28',rec(4,lambda a:3*a-2,3)[2]==28)

T('12-098',split=3)
ar=lambda a,d,n:a+(n-1)*d
R(r'Common difference: $d$ = next term $-$ term before. $a_n=a_1+(n-1)d$. \; Sum of $n$ terms: $S_n=\frac{n(a_1+a_n)}{2}$.')
F(r'Find $a_{15}$ for $6, 13, 20, 27, \ldots$', [
 (r'd=13-\blk=\blk', r'Next term minus the term before.'),
 (r'a_{15}=6+(\blk)(7)', r'From $a_1$ to $a_{15}$ there are $n-1$ jumps.'),
 (r'a_{15}=6+\blk=\blk', r'Multiply first. Then add.')], ['6','7','14','98','104'])
assert ar(6,7,15)==104
P(r'Is $9, 15, 21, 27, \ldots$ arithmetic? If so, find $d$.', 'yes; $d=6$', 15-9==21-15==27-21==6)
P(r'Is $2, 6, 18, 54, \ldots$ arithmetic? If so, find $d$.', 'no ($6-2=4$, $18-6=12$)', 6-2!=18-6)
P(r'$a_1=5$, $d=6$. Find $a_{12}$.', '71', ar(5,6,12)==71)
P(r'$a_1=40$, $d=-7$. Find $a_9$.', '$-16$', ar(40,-7,9)==-16)
P(r'Find $a_{30}$ for $3, 3.5, 4, 4.5, \ldots$', '17.5', ar(3,Q(1,2),30)==Q(35,2))
P(r'Write a rule for $a_n$: \; $10, 13, 16, 19, \ldots$', '$a_n=3n+7$', seq(lambda n:3*n+7,4)==[10,13,16,19])
P(r'Write a rule for $a_n$: \; $25, 21, 17, 13, \ldots$', '$a_n=29-4n$', seq(lambda n:29-4*n,4)==[25,21,17,13])
P(r'Which term of $8, 15, 22, \ldots$ is 155?', 'the 22nd', ar(8,7,22)==155)
P(r'$a_3=14$ and $a_9=44$. Find $d$, $a_1$ and the rule.', '$d=5$, $a_1=4$, $a_n=5n-1$', Q(44-14,9-3)==5 and 14-2*5==4 and [5*n-1 for n in(1,3,9)]==[4,14,44])
P(r'Find $1+2+3+\cdots+50$.', '1,275', sum(range(1,51))==1275)
P(r'Find the sum of the first 25 terms of $3, 8, 13, \ldots$', '1,575', sum(ar(3,5,k) for k in range(1,26))==1575)
P(r'Find the sum of the first 10 terms of $60, 55, 50, \ldots$', '375', sum(ar(60,-5,k) for k in range(1,11))==375)
M(r'For $a_1=9$ and $d=5$, a student writes $a_8=9+8(5)=49$. What went wrong? Write the correct answer.', r'From $a_1$ to $a_8$ there are 7 jumps, not 8. $a_8=9+7(5)=44$', ar(9,5,8)==44)
W(r'A worker digs a well. The first meter costs \$40. Each meter after that costs \$12 more than the meter before. Find the cost of the 10th meter. Find the cost of all 10 meters.', r'\$148; \$940', ar(40,12,10)==148 and sum(ar(40,12,k) for k in range(1,11))==940)
W(r'A runner goes 3 km a day in week 1. Each week the daily run is 1.5 km longer. In which week is the daily run 15 km?', 'week 9', ar(3,Q(3,2),9)==15)
X(r'Find $a_{11}$ for $2, 9, 16, \ldots$','72',ar(2,7,11)==72)
X(r'Find $d$: \; $31, 25, 19, 13, \ldots$','$-6$',25-31==19-25==-6)
X(r'Find $1+2+3+\cdots+20$.','210',sum(range(21))==210)

T('12-099',split=3)
ge=lambda a,r,n:a*r**(n-1)
R(r'Common ratio: $r$ = any term $\div$ the term before it. $a_n=a_1r^{\,n-1}$. Power first, then multiply. The formula makes $n-1$ jumps from $a_1$.')
F(r'Find $a_6$ for $2, 6, 18, \ldots$', [
 (r'r=6\div\blk=\blk', r'Second term divided by the first.'),
 (r'a_6=2\cdot 3^{k},\quad k=\blk', r'The exponent is $n-1$.'),
 (r'a_6=2\cdot\blk', r'Power first.'),
 (r'a_6=\blk', r'Then multiply.')], ['2','3','5','243','486'])
assert ge(2,3,6)==486
P(r'Find $r$: \; $5, 20, 80, \ldots$', '4', Q(20,5)==Q(80,20)==4)
P(r'Find $r$: \; $54, 18, 6, \ldots$', r'$\frac13$', Q(18,54)==Q(6,18)==Q(1,3))
P(r'Find $r$: \; $3, -15, 75, \ldots$', '$-5$', Q(-15,3)==Q(75,-15)==-5)
P(r'Is $4, 8, 12, 16, \ldots$ arithmetic, geometric or neither?', 'arithmetic ($d=4$)', 8-4==12-8==16-12 and Q(8,4)!=Q(12,8))
P(r'$a_1=7$, $r=2$. Find $a_5$.', '112', ge(7,2,5)==112)
P(r'$a_1=2$, $r=-3$. Find $a_6$.', '$-486$', ge(2,-3,6)==-486)
P(r'Find $a_6$ for $96, 48, 24, \ldots$', '3', ge(96,Q(1,2),6)==3)
P(r'Write a rule for $a_n$: \; $4, 20, 100, \ldots$', r'$a_n=4\cdot 5^{n-1}$', seq(lambda n:4*5**(n-1),3)==[4,20,100])
P(r'$a_2=10$ and $a_5=80$. Find $r$ and $a_1$.', '$r=2$, $a_1=5$', ge(5,2,2)==10 and ge(5,2,5)==80)
P(r'$a_3=12$ and $a_5=48$. Find $r$ and $a_1$.', '$r=2$ or $r=-2$; $a_1=3$', all((ge(3,r,3),ge(3,r,5))==(12,48) for r in(2,-2)))
P(r'\$3,000 grows 6\% each year. Find its value after 5 years.', r'\$4,014.68', rd(3000*1.06**5,4014.68,2))
P(r'A \$40,000 machine loses 10\% of its value each year. Find its value after 3 years.', r'\$29,160', 40000*Q(9,10)**3==29160)
M(r'For $a_n=3\cdot 2^{n-1}$, a student writes $a_4=6^3=216$. What went wrong? Write the correct answer.', r'The 3 has no exponent. Do the power first: $a_4=3\cdot 2^3=3\cdot 8=24$', ge(3,2,4)==24)
W(r'On a piano, the lowest A makes 27.5 vibrations each second. Each A after it makes 2 times as many as the A before. How many does the 5th A make?', '440 each second', ge(Q(55,2),2,5)==440)
W(r'A copy machine makes a picture 80\% as wide. A picture is 25 cm wide. You copy it, then copy the copy, then copy that copy. How wide is the third copy?', '12.8 cm', 25*Q(8,10)**3==Q(128,10))
X(r'Find $r$: \; $2, 14, 98, \ldots$','7',Q(14,2)==Q(98,14)==7)
X(r'Find $a_5$ for $3, 6, 12, \ldots$','48',ge(3,2,5)==48)
X(r'$a_1=80$, $r=\frac12$. Find $a_4$.','10',ge(80,Q(1,2),4)==10)

T('12-100',split=3)
def si(f,a,b): return sum(f(k) for k in range(a,b+1))
R(r'$\sum$ means add. Arithmetic: $S_n=\frac{n(a_1+a_n)}{2}$. \; Geometric: $S_n=\frac{a_1(r^n-1)}{r-1}$. \; Infinite geometric with $|r|<1$: $S=\frac{a_1}{1-r}$. If $|r|\geq 1$, there is no sum.')
F(r'Find the sum: \; $12+4+\dfrac43+\cdots$', [
 ('r='+FR('4',r'\blk')+r'=\blk', r'Second term over the first. $|r|<1$, so there is a sum.'),
 ('S='+FR('12',r'1-r')+'='+FR('12',r'\blk'), r'Subtract $1-r$.'),
 (r'S=12\cdot\frac32=\blk', r'Multiply by the reciprocal.')], ['12',r'$\frac13$',r'$\frac23$','18'])
assert Q(12)/(1-Q(4,12))==18
SG=lambda a,b,t: r'$\displaystyle\sum_{k=%s}^{%s}%s$'%(a,b,t)
P('Evaluate '+SG(1,4,'(3k-2)')+'.', '22', si(lambda k:3*k-2,1,4)==22)
P('Evaluate '+SG(4,7,'2k')+'.', '44', si(lambda k:2*k,4,7)==44)
P('Evaluate '+SG(1,5,'k^2')+'.', '55', si(lambda k:k*k,1,5)==55)
P(r'Write in sigma notation: \newline $4+8+12+\cdots+80$', r'$\sum_{k=1}^{20}4k$', [4*k for k in(1,2,3,20)]==[4,8,12,80])
P(r'Find the sum: \; $5+8+11+\cdots+62$', '670', sum(range(5,63,3))==670)
P('Evaluate '+SG(1,25,'(2k+3)')+'.', '725', si(lambda k:2*k+3,1,25)==725)
P(r'Find the sum of the first 6 terms of $2, 8, 32, \ldots$', '2,730', si(lambda k:2*4**(k-1),1,6)==2730)
P(r'Find the sum of the first 5 terms of $48, 24, 12, \ldots$', '93', si(lambda k:48*Q(1,2)**(k-1),1,5)==93)
P(r'Find the sum: \; $20+10+5+\cdots$', '40', 20/(1-Q(1,2))==40)
P(r'Find the sum: \; $15-5+\dfrac53-\cdots$', r'$\frac{45}{4}$', 15/(1-Q(-5,15))==Q(45,4))
P(r"Find the sum, or write ``no sum'': \; $3+6+12+\cdots$", 'no sum ($r=2$)', Q(6,3)==Q(12,6)==2)
P(r'Write $0.272727\ldots$ as a fraction.', r'$\frac{3}{11}$', Q(27,100)/(1-Q(1,100))==Q(3,11))
M(r'A student writes $\displaystyle\sum_{k=1}^{3}k^2=(1+2+3)^2=36$. What went wrong? Write the correct answer.', r'Square each $k$ first. Then add. $1+4+9=14$', si(lambda k:k*k,1,3)==14)
W(r"Zeno of Elea, a Greek thinker, asked about a runner. The runner goes $\frac12$ of the way, then $\frac14$ of the way, then $\frac18$, and so on. Find the sum of all the parts.", '1 (the whole way)', Q(1,2)/(1-Q(1,2))==1)
W(r'Kwame saves \$10 the first week. Each week Kwame saves \$4 more than the week before. How much is saved in 12 weeks?', r'\$384', si(lambda k:10+4*(k-1),1,12)==384)
X(r'Evaluate $\displaystyle\sum_{k=1}^{3}(k+4)$.','18',si(lambda k:k+4,1,3)==18)
X(r'Find the sum: \; $9+3+1+\cdots$',r'$\frac{27}{2}$',9/(1-Q(1,3))==Q(27,2))
X(r'Write $0.555\ldots$ as a fraction.',r'$\frac59$',Q(5,10)/(1-Q(1,10))==Q(5,9))

T('12-101',split=3)
R(r'The coefficients of $(a+b)^n$ are row $n$ of Pascal{\textquoteright}s triangle. The term with $b^k$ is $\binom nk a^{n-k}b^k$, where $\binom nk=\frac{n!}{k!\,(n-k)!}$.')
F(r'Expand $(x+4)^3$.', [
 (r'1\quad\blk\quad\blk\quad 1', r'Row 3 of Pascal{\textquoteright}s triangle.'),
 (r'x^3+3x^2(4)+3x(\blk)^2+(4)^3', r'Powers of $x$ go down. Powers of 4 go up.'),
 (r'x^3+\blk x^2+\blk x+\blk', r'Multiply each term.')], ['3','3','4','12','48','64'])
assert expand((x+4)**3-(x**3+12*x**2+48*x+64))==0
P(r'Evaluate $\dbinom72$.', '21', comb(7,2)==21)
P(r'Evaluate $\dbinom{10}{3}$.', '120', comb(10,3)==120)
P(r'Evaluate $\dbinom{12}{10}$.', '66', comb(12,10)==66)
P(r'How many terms does $(a+b)^9$ have?', '10', len(sp.Poly(expand((a_+b_)**9),a_,b_).terms())==10)
P(r'Expand $(x+5)^3$.', '$x^3+15x^2+75x+125$', expand((x+5)**3-(x**3+15*x**2+75*x+125))==0)
P(r'Expand $(x-2)^4$.', '$x^4-8x^3+24x^2-32x+16$', expand((x-2)**4-(x**4-8*x**3+24*x**2-32*x+16))==0)
P(r'Expand $(2x+1)^4$.', '$16x^4+32x^3+24x^2+8x+1$', expand((2*x+1)**4-(16*x**4+32*x**3+24*x**2+8*x+1))==0)
P(r'Expand $(3a-2)^3$.', '$27a^3-54a^2+36a-8$', expand((3*a_-2)**3-(27*a_**3-54*a_**2+36*a_-8))==0)
P(r'Find the term with $x^3$ in $(x+2)^5$.', '$40x^3$', expand((x+2)**5).coeff(x,3)==40)
P(r'Find the coefficient of $x^4$ in $(2x-1)^6$.', '240', expand((2*x-1)**6).coeff(x,4)==240)
P(r'Find the 4th term of $(x+1)^9$.', '$84x^6$', comb(9,3)==84 and expand((x+1)**9).coeff(x,6)==84)
P(r'Find the constant term of $\left(x+\dfrac2x\right)^6$.', '160', expand((x+2/x)**6).coeff(x,0)==160)
M(r'A student writes $(2x+1)^3=2x^3+6x^2+6x+1$. What went wrong? Write the correct answer.', r'The power is on the 2 also: $(2x)^3=8x^3$ and $3(2x)^2=12x^2$. The answer is $8x^3+12x^2+6x+1$', expand((2*x+1)**3-(8*x**3+12*x**2+6*x+1))==0)
W(r'Yang Hui of China drew this triangle in 1261, about 400 years before Pascal wrote about it. Row 7 is $1, 7, 21, 35, 35, 21, 7, 1$. Use it to write row 8.', '$1, 8, 28, 56, 70, 56, 28, 8, 1$', [comb(8,k) for k in range(9)]==[1,8,28,56,70,56,28,8,1])
W(r'A clinic has 9 nurses. The night team needs 4 of them. How many different night teams are possible?', r'$\binom94=126$', comb(9,4)==126)
X(r'Evaluate $\dbinom64$.','15',comb(6,4)==15)
X(r'Expand $(x+2)^3$.','$x^3+6x^2+12x+8$',expand((x+2)**3-(x**3+6*x**2+12*x+8))==0)
X(r'How many terms does $(a+b)^{12}$ have?','13',12+1==13)
