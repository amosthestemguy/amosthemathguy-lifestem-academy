from api import *
NM={2:'two',3:'three',4:'four',5:'five',6:'six',7:'seven',8:'eight',9:'nine',16:'sixteen'}
def b(s,k): return r'%s_{\text{%s}}'%(s,NM[k])
def to(n,k):
    s=''
    while n: s='0123456789ABCDEF'[n%k]+s; n//=k
    return s or '0'
V=int   # V('101',2) = 5
LG=r'Use $\log 2=0.3010$ and $\log 3=0.4771$. '

T('09-01',split=3)
R(r'With the \textbf{same base}: multiply, add the exponents. Divide, subtract them. Power of a power, multiply them.\\ $a^m\times a^n=a^{m+n}$ \qquad $a^m\div a^n=a^{m-n}$ \qquad $(a^m)^n=a^{mn}$')
F(r'Simplify $\dfrac{(3x^2)^2\times x^5}{x^3}$.', [
 (r'(3x^2)^2=\blk\,x^4', r'Square every factor.'),
 (r'9x^4\times x^5=9x^{\blk}', r'Multiply: add the exponents.'),
 (r'9x^{9}\div x^3=9x^{\blk}', r'Divide: subtract the exponents.')], ['9','9','6'])
P(r'Find $3^5$.', r'243', 3**5==243)
P(r'Find $4^3-2^5$.', r'32', 4**3-2**5==32)
P(r'Write 108 as a product of primes with exponents.', r'$2^2\times 3^3$', sp.factorint(108)=={2:2,3:3})
P(r'Simplify $b^6\times b^3$.', r'$b^9$', simplify(b_**6*b_**3-b_**9)==0)
P(r'Simplify $4x^3\times 7x^5$.', r'$28x^8$', simplify(4*x**3*7*x**5-28*x**8)==0)
P(r'Simplify $n^9\div n^4$.', r'$n^5$', simplify(n_**9/n_**4-n_**5)==0)
P(r'Simplify $18a^7b^3\div 6a^4b^2$.', r'$3a^3b$', simplify(18*a_**7*b_**3/(6*a_**4*b_**2)-3*a_**3*b_)==0)
P(r'Simplify $(y^4)^3$.', r'$y^{12}$', simplify((y**4)**3-y**12)==0)
P(r'Simplify $(5c^2d)^2$.', r'$25c^4d^2$', expand((5*c_**2*z)**2)==25*c_**4*z**2)
P(r'Simplify $\dfrac{x^6\times x^2}{(x^2)^3}$.', r'$x^2$', simplify(x**6*x**2/(x**2)**3-x**2)==0)
M(r'Leo wrote $x^3\times x^4=x^{12}$. What went wrong? Write the correct answer. Test it with $x=2$.', r'Leo multiplied the exponents. Add them: $x^7$. Test: $8\times 16=128=2^7$', 2**3*2**4==2**7!=2**12)
W(r'A cube-shaped water tank has sides of $10^2$ cm. Find its volume in cm$^3$ as a power of 10. $10^3$ cm$^3$ is 1 liter. How many liters does the tank hold?', r'$(10^2)^3=10^6$ cm$^3$; $10^3=1{,}000$ liters', (10**2)**3==10**6 and 10**6//10**3==1000)
W(r'One person sends a health message to 3 people. Each of them sends it to 3 new people, and so on. How many new people get it in round 6? Write a power and a number.', r'$3^6=729$ people', 3**6==729)
X(r'Find $(-4)^2$ and $-4^2$.', r'16 and $-16$', (-4)**2==16 and -4**2==-16)
X(r'Simplify $2a^4\times 6a^2$.', r'$12a^6$', simplify(2*a_**4*6*a_**2-12*a_**6)==0)
X(r'Simplify $(3m^5)^2$.', r'$9m^{10}$', expand((3*x**5)**2)==9*x**10)

T('09-02',split=3)
R(r'$a^0=1$ \qquad $a^{-n}=\dfrac{1}{a^n}$ \qquad $a^{\frac1n}=\sqrt[n]{a}$ \qquad $a^{\frac mn}=\left(\sqrt[n]{a}\right)^m$: root first, then power.')
F(r'Find $81^{-\frac34}$.', [
 (r'\dfrac{1}{81^{\frac34}}', r'Negative exponent: one over.'),
 (r'\sqrt[4]{81}=\blk', r'The bottom of $\frac34$ is the root.'),
 (r'\blk^{3}=\blk', r'The top of $\frac34$ is the power.'),
 (r'81^{-\frac34}=\dfrac{1}{\blk}', r'Put it under 1.')], ['3','3','27','27'])
P(r'Find $12^0$.', r'1', 12**0==1)
P(r'Find $4^{-2}$.', r'$\frac{1}{16}$', Q(4)**-2==Q(1,16))
P(r'Write $10^{-4}$ as a decimal.', r'0.0001', Q(10)**-4==Q('0.0001'))
P(r'Find $6^0+2^{-1}$.', r'$\frac32$', 6**0+Q(2)**-1==Q(3,2))
P(r'Find $\left(\frac34\right)^{-2}$.', r'$\frac{16}{9}$', Q(3,4)**-2==Q(16,9))
P(r'Simplify $n^2\div n^8$. Use a positive exponent.', r'$\frac{1}{n^6}$', simplify(n_**2/n_**8-1/n_**6)==0)
P(r'Find $36^{\frac12}$.', r'6', S(36)**Rational(1,2)==6)
P(r'Find $125^{\frac23}$.', r'25', S(125)**Rational(2,3)==25)
P(r'Find $49^{-\frac12}$.', r'$\frac17$', S(49)**Rational(-1,2)==Rational(1,7))
P(r'Find $\left(\frac{16}{81}\right)^{-\frac34}$.', r'$\frac{27}{8}$', Rational(16,81)**Rational(-3,4)==Rational(27,8))
M(r'Nia wrote $5^{-2}=-25$. What went wrong? Write the correct answer.', r'A negative exponent means ``one over.\textquotedblright\ It does not make the number negative. $\frac{1}{25}$', Q(5)**-2==Q(1,25))
W(r'A cube-shaped store room has a volume of 216 cubic meters. Its side is $216^{\frac13}$ meters. Find the side. Find the area of the floor.', r'6 m; 36 square meters', 6**3==216 and 6**2==36)
W(r'A virus is about $10^{-7}$ m wide. A hair is about $10^{-4}$ m wide. How many viruses fit side by side across the hair?', r'$10^{-4}\div 10^{-7}=10^3=1{,}000$', Q(10)**-4/Q(10)**-7==1000)
X(r'Find $8^0+8^1$.', r'9', 8**0+8**1==9)
X(r'Find $2^{-5}$.', r'$\frac{1}{32}$', Q(2)**-5==Q(1,32))
X(r'Find $1{,}000^{\frac23}$.', r'100', S(1000)**Rational(2,3)==100)

T('09-03',split=3)
R(r'Standard form is $a\times 10^n$, with $a$ from 1 up to (but not including) 10. Big number: positive exponent. Small number (less than 1): negative exponent.')
F(r'Work out $(8\times 10^6)\times(3\times 10^{-2})$.', [
 (r'8\times 3=\blk', r'Multiply the numbers.'),
 (r'10^{6+(-2)}=10^{\blk}', r'Add the exponents.'),
 (r'24\times 10^4=\blk\times 10\times 10^4', r'24 is not between 1 and 10.'),
 (r'2.4\times 10^{\blk}', r'Add the exponents again.')], ['24','4','2.4','5'])
P(r'Write 52{,}000 in standard form.', r'$5.2\times 10^4$', Q('5.2')*10**4==52000)
P(r'Write 0.0083 in standard form.', r'$8.3\times 10^{-3}$', Q('8.3')/10**3==Q('0.0083'))
P(r'Write 0.00000409 in standard form.', r'$4.09\times 10^{-6}$', Q('4.09')/10**6==Q('0.00000409'))
P(r'Write $4.05\times 10^4$ as an ordinary number.', r'40,500', Q('4.05')*10**4==40500)
P(r'Write $2.7\times 10^{-5}$ as an ordinary number.', r'0.000027', Q('2.7')/10**5==Q('0.000027'))
P(r'Which is larger, $5\times 10^{-4}$ or $3\times 10^{-3}$?', r'$3\times 10^{-3}$', Q(3,1000)>Q(5,10000))
P(r'Work out $(2\times 10^6)\times(3.5\times 10^2)$.', r'$7\times 10^8$', 2*10**6*Q('3.5')*100==7*10**8)
P(r'Work out $(5\times 10^7)\times(8\times 10^{-3})$.', r'$4\times 10^5$', 5*10**7*Q(8,1000)==4*10**5)
P(r'Work out $(9.6\times 10^9)\div(3\times 10^4)$.', r'$3.2\times 10^5$', Q('9.6')*10**9/(3*10**4)==Q('3.2')*10**5)
P(r'Work out $(2\times 10^2)\div(5\times 10^6)$.', r'$4\times 10^{-5}$', Q(200,5*10**6)==Q(4,10**5))
M(r'Omar worked out $(9\times 10^2)\times(4\times 10^2)=36\times 10^4$ and stopped. What must Omar still do? Write the answer in standard form.', r'36 is not less than 10. $36=3.6\times 10$, so the answer is $3.6\times 10^5$.', 900*400==Q('3.6')*10**5)
W(r'A red blood cell is about $8\times 10^{-6}$ m wide. 5{,}000 cells lie side by side in a row. How long is the row? Use standard form. Then write it in cm.', r'$4\times 10^{-2}$ m; 4 cm', Q(8,10**6)*5000==Q(4,100))
W(r'The Moon is about $3.84\times 10^5$ km from Earth. A radio signal travels $3\times 10^5$ km each second. How many seconds does it take to reach the Moon?', r'1.28 seconds', Q('3.84')/3==Q('1.28'))
X(r'Write 6{,}040{,}000 in standard form.', r'$6.04\times 10^6$', Q('6.04')*10**6==6040000)
X(r'Write $7.5\times 10^{-3}$ as an ordinary number.', r'0.0075', Q('7.5')/1000==Q('0.0075'))
X(r'Work out $(4\times 10^3)\times(6\times 10^2)$.', r'$2.4\times 10^6$', 4000*600==Q('2.4')*10**6)

T('09-04',split=3)
R(r'Base two place values, from the \textbf{right}: 1, 2, 4, 8, 16, 32, 64, \dots\\ To base two: divide by 2 until 0. Read the remainders \textbf{up}.')
F(r'Change 29 to base two.', [
 (r'29\div 2=14\text{ r }\blk', r'Divide by 2. Write the remainder.'),
 (r'14\div 2=7\text{ r }\blk', r'Divide the answer by 2.'),
 (r'7\div 2=\blk\text{ r }1', r'Keep going.'),
 (r'3\div 2=1\text{ r }1,\qquad 1\div 2=0\text{ r }\blk', r'Stop at 0.'),
 (r'29=\blkl{}_{\text{two}}', r'Read the remainders up.')], ['1','0','3','1','11101'])
for s,v in (('111',7),('1001',9),('10101',21),('100110',38),('1011001',89)):
    P(r'Change $%s$ to base ten.'%b(s,2), str(v), V(s,2)==v)
for v,s in ((12,'1100'),(23,'10111'),(50,'110010'),(97,'1100001')):
    P(r'Change %d to base two.'%v, '$%s$'%b(s,2), V(s,2)==v)
P(r'Which is larger, $%s$ or 33? By how much?'%b('100011',2), r'$%s$, by 2'%b('100011',2), V('100011',2)-33==2)
M(r'Bola changed 18 to base two. The remainders, from first to last, were 0, 1, 0, 0, 1. Bola wrote $%s$. What went wrong? Write the correct answer.'%b('01001',2), r'Bola read the remainders down. Read them up: $%s$. Check: $16+2=18$'%b('10010',2), V('10010',2)==18 and V('01001',2)!=18 and '01001'[::-1]=='10010')
W(r'Computers store each letter as a number in base two. In the ASCII code, A is 65 and C is 67. Write both numbers in base two.', r'A: $%s$; C: $%s$'%(b('1000001',2),b('1000011',2)), ord('A')==V('1000001',2) and ord('C')==V('1000011',2))
W(r'A shop has one weight of each size: 1 kg, 2 kg, 4 kg, 8 kg and 16 kg. Which weights make 25 kg? Write 25 in base two.', r'16 kg, 8 kg and 1 kg; $%s$'%b('11001',2), 16+8+1==25==V('11001',2))
X(r'Change $%s$ to base ten.'%b('11001',2), r'25', V('11001',2)==25)
X(r'Change 14 to base two.', r'$%s$'%b('1110',2), V('1110',2)==14)
X(r'Change 35 to base two.', r'$%s$'%b('100011',2), V('100011',2)==35)

T('09-05',split=3)
R(r'\textbf{To base ten:} multiply each digit by its place value and add. \textbf{From base ten:} divide by the new base until 0. Read the remainders up. \textbf{One base to another:} go through base ten.')
F(r'Change $%s$ to base eight.'%b('324',5), [
 (r'3\times 25+2\times\blk+4\times 1=\blk', r'Place values 25, 5, 1. First to base ten'),
 (r'89\div 8=11\text{ r }\blk', r'Then divide by 8.'),
 (r'11\div 8=1\text{ r }\blk,\qquad 1\div 8=0\text{ r }1', r'Stop at 0.'),
 (r'\blkl{}_{\text{eight}}', r'Read the remainders up.')], ['5','89','1','3','131'])
P(r'Change $%s$ to base ten.'%b('31',5), '16', V('31',5)==16)
P(r'Change $%s$ to base ten.'%b('2012',3), '59', V('2012',3)==59)
P(r'Change $%s$ to base ten.'%b('346',7), '181', V('346',7)==181)
P(r'Change 29 to base three.', '$%s$'%b('1002',3), V('1002',3)==29)
P(r'Change 83 to base five.', '$%s$'%b('313',5), V('313',5)==83)
P(r'Change 200 to base eight.', '$%s$'%b('310',8), V('310',8)==200)
P(r'Change $%s$ to base four.'%b('1110',2), '$%s$'%b('32',4), V('1110',2)==V('32',4))
P(r'Change $%s$ to base nine.'%b('253',6), '$%s$'%b('126',9), V('253',6)==V('126',9)==105)
P(r'Change 90 to base sixteen. (A is 10.)', r'$5\text{A}_{\text{sixteen}}$', V('5A',16)==90)
P(r'52 in base $x$ is equal to 37 in base ten. Find $x$.', r'7', solve(5*x+2-37)==[7])
M(r'Eze changed 38 to base four: \; $38\div 4=9$ r 2, so $%s$. What went wrong? Write the correct answer.'%b('92',4), r'Eze stopped too soon. 9 is not a digit in base four. Divide until 0: $%s$'%b('212',4), V('212',4)==38 and divmod(38,4)==(9,2))
W(r'We count time in base sixty. A runner finishes a marathon in 3 hours 25 minutes 10 seconds. How many seconds is that?', r'$3\times 3{,}600+25\times 60+10=12{,}310$ seconds', 3*3600+25*60+10==12310)
W(r'Fasteners are packed 8 to a bag, 8 bags to a box and 8 boxes to a crate. A builder needs 700 fasteners. Write 700 in base eight. How many crates, boxes, bags and single fasteners is that?', r'$%s$: 1 crate, 2 boxes, 7 bags, 4 single'%b('1274',8), V('1274',8)==700)
X(r'Change $%s$ to base ten.'%b('214',5), r'59', V('214',5)==59)
X(r'Change 50 to base six.', r'$%s$'%b('122',6), V('122',6)==50)
X(r'Why is $%s$ not possible?'%b('263',6), r'6 is not allowed in base six. The digits are 0 to 5.', '6' not in '012345')

T('09-06',split=3)
R(r'Work in columns, as in base ten. \textbf{Carry} when a column reaches the base. When you \textbf{borrow}, you get the base, not 10.')
F(r'Add $%s+%s$.'%(b('324',5),b('143',5)), [
 (r'4+3=7=%s'%b(r'1\blk',5), r'1s: 7 is one 5 and 2. Carry 1.'),
 (r'2+4+1=7=%s'%b(r'1\blk',5), r'5s: carry 1 again.'),
 (r'3+1+1=5=%s'%b(r'\blk\,0',5), r'25s: one group of 5, and 0'),
 (r'\blkl{}_{\text{five}}', r'Check in base ten: $89+48=137$.')], ['2','2','1','1022'])
def ops(i,s,op,t,k,a,sign):
    v={'+':V(s,k)+V(t,k),'-':V(s,k)-V(t,k),'*':V(s,k)*V(t,k),'/':Q(V(s,k),V(t,k))}[op]
    P(i+' $%s%s%s$.'%(b(s,k),sign,b(t,k)), '$%s$'%b(a,k), v==V(a,k))
ops('Add','110','+','10',2,'1000','+')
ops('Add','1011','+','110',2,'10001','+')
ops('Add','254','+','135',6,'433','+')
ops('Subtract','1011','-','101',2,'110','-')
ops('Subtract','10010','-','111',2,'1011','-')
ops('Subtract','321','-','133',4,'122','-')
ops('Multiply','42','*','3',5,'231',r'\times ')
ops('Multiply','110','*','101',2,'11110',r'\times ')
ops('Divide','100100','/','110',2,'110',r'\div ')
P(r'In base $b$, $25+36=64$. Find $b$.', r'7', solve((2*x+5)+(3*x+6)-(6*x+4))==[7])
M(r'Zara wrote $%s+%s=%s$. What went wrong? Write the correct answer.'%(b('11',2),b('1',2),b('12',2)), r'2 is not a digit in base two. $1+1=10_{\text{two}}$, so write 0 and carry 1: $%s$'%b('100',2), V('11',2)+V('1',2)==V('100',2))
W(r'There are 7 days in a week. One job takes 3 weeks 5 days. The next job takes 2 weeks 4 days. Add $%s+%s$. How many weeks and days is that?'%(b('35',7),b('24',7)), r'$%s$: 6 weeks 2 days'%b('62',7), V('35',7)+V('24',7)==V('62',7)==44)
W(r'A computer chip multiplies $%s$ by $%s$. Find the answer in base two. Check it in base ten.'%(b('1011',2),b('100',2)), r'$%s$; $11\times 4=44$'%b('101100',2), V('1011',2)*V('100',2)==V('101100',2)==44)
X(r'Add $%s+%s$.'%(b('101',2),b('101',2)), r'$%s$'%b('1010',2), 5+5==V('1010',2)==2*V('101',2))
X(r'Subtract $%s-%s$.'%(b('31',5),b('12',5)), r'$%s$'%b('14',5), V('31',5)-V('12',5)==V('14',5))
X(r'Multiply $%s\times%s$.'%(b('111',2),b('10',2)), r'$%s$'%b('1110',2), V('111',2)*2==V('1110',2))

T('09-07',split=3)
R(r'$\log_a N=x$ \; means \; $a^x=N$. \quad The base stays the base. The log is the exponent.')
F(r'$\log_x 27=\dfrac32$. Find $x$.', [
 (r'x^{\blk}=27', r'Write it with an exponent.'),
 (r'x^{\frac32}=3^{\blk}', r'Write 27 as a power of 3.'),
 (r'x^{\frac12}=\blk', r'Take the cube root of both sides.'),
 (r'x=\blk', r'Square both sides.')], [r'$\frac32$','3','3','9'])
P(r'Write $3^5=243$ as a logarithm.', r'$\log_3 243=5$', 3**5==243)
P(r'Write $10^{-1}=0.1$ as a logarithm.', r'$\log_{10}0.1=-1$', Q(10)**-1==Q('0.1'))
P(r'Write $\log_6 216=3$ with an exponent.', r'$6^3=216$', 6**3==216)
P(r'Find $\log_4 64$.', r'3', 4**3==64)
P(r'Find $\log_{10}1{,}000{,}000$.', r'6', 10**6==1000000)
P(r'Find $\log_7 1$.', r'0', 7**0==1)
P(r'Find $\log_3\dfrac19$.', r'$-2$', Q(3)**-2==Q(1,9))
P(r'Find $\log_{49}7$.', r'$\frac12$', S(49)**Rational(1,2)==7)
P(r'$\log_4 x=3$. Find $x$.', r'64', 4**3==64)
P(r'$\log_x 81=4$. Find $x$.', r'3', 3**4==81)
M(r'Dayo said, ``$\log_2 16=8$, because $2\times 8=16$.\textquotedblright\ What went wrong? Write the correct answer.', r'A log is an exponent, not a factor. $2^4=16$, so $\log_2 16=4$.', 2**4==16 and 2**8!=16)
W(r'The pH of a liquid is the minus log, base 10, of its acid level. Lemon juice has acid level $10^{-2}$. Pure water has $10^{-7}$. Find the pH of each. How many times the acid level of water is that of lemon juice?', r'2 and 7; $10^5=100{,}000$ times', near(-log10(10**-2),2) and near(-log10(10**-7),7) and Q(10)**-2/Q(10)**-7==10**5)
W(r'A phone looks for a name in a sorted list of 1{,}024 names. Each step cuts the list in half. How many steps leave 1 name? Write it as a logarithm.', r'10 steps; $\log_2 1{,}024=10$', 2**10==1024)
X(r'Find $\log_2 32$.', r'5', 2**5==32)
X(r'Write $5^4=625$ as a logarithm.', r'$\log_5 625=4$', 5**4==625)
X(r'$\log_7 x=2$. Find $x$.', r'49', 7**2==49)

T('09-08',split=3)
R(r'With the same base: \; $\log M+\log N=\log(M\times N)$ \qquad $\log M-\log N=\log(M\div N)$\\ $\log M^n=n\log M$ \qquad $\log_a a=1$ \qquad $\log_a 1=0$')
F(r'Find $3\log 2+\log 125$.', [
 (r'\log 2^{\blk}+\log 125', r'The number in front becomes a power.'),
 (r'=\log(\blk\times 125)', r'Add the logs: multiply.'),
 (r'=\log\blkl', r'Work out the product.'),
 (r'=\blk', r'10 to what power?')], ['3','8','1,000','3'])
P(r'Find $\log 5+\log 20$.', r'2', near(log10(5)+log10(20),2))
P(r'Find $\log_3 54-\log_3 2$.', r'3', 3**3==54//2)
P(r'Find $\log_{12}8+\log_{12}18$.', r'2', 8*18==12**2)
P(r'Find $\log_3 9^4$.', r'8', 9**4==3**8)
P(r'Find $2\log 5+\log 40$.', r'3', 5**2*40==10**3)
P(r'Find $\dfrac{\log 16}{\log 64}$.', r'$\frac23$', near(log10(16)/log10(64),2/3))
P(r'Write $\log a+3\log b$ as one log.', r'$\log(ab^3)$', near(log10(2)+3*log10(5),log10(2*5**3)))
P(r'Write $2\log x-\log y$ as one log.', r'$\log\frac{x^2}{y}$', near(2*log10(7)-log10(3),log10(Q(49,3))))
P(LG+r'Find $\log 18$.', r'1.2552', Q('0.3010')+2*Q('0.4771')==Q('1.2552') and 2*3*3==18)
P(LG+r'Find $\log 1.5$.', r'0.1761', Q('0.4771')-Q('0.3010')==Q('0.1761') and Q(3,2)==Q('1.5'))
M(r'Hana wrote $\log 8+\log 2=\log 10=1$. What went wrong? Write the sum as one log.', r'Hana added the numbers. When logs are added, multiply the numbers: $\log 16$', near(log10(8)+log10(2),log10(16)) and not near(log10(16),1))
W(r'A code has 40 places. Each place holds one of 3 symbols. So there are $3^{40}$ codes. How many digits does $3^{40}$ have? Use $\log 3=0.4771$.', r'$40\times 0.4771=19.084$, so 20 digits', 40*Q('0.4771')==Q('19.084') and len(str(3**40))==20)
W(r'A sound that is $n$ times as strong as the faintest sound has a level of $10\log n$ decibels. A quiet room has $n=2{,}000$. Find its level. Use $\log 2=0.3010$.', r'$10(3+0.3010)=33.01$ decibels', 10*(3+Q('0.3010'))==Q('33.01') and near(10*log10(2000),33.01,.01))
X(r'Find $\log 40+\log 25$.', r'3', 40*25==1000)
X(r'Find $\log_2 56-\log_2 7$.', r'3', 2**3==56//7)
X(r'Use $\log 2=0.3010$. Find $\log 200$.', r'2.3010', near(log10(200),2.3010,.0001))

T('09-09',split=3)
R(r'\textbf{Unknown in the exponent:} write both sides with the same base. Then the exponents are equal. \textbf{Unknown inside a log:} write it with an exponent. Then solve and check.')
F(r'Solve $27^x=9^{x+2}$.', [
 (r'3^{\blk x}=3^{2(x+2)}', r'$27=3^3$ and $9=3^2$'),
 (r'3x=2x+\blk', r'Set the exponents equal.'),
 (r'x=\blk', r'Subtract $2x$.'),
 (r'27^4=9^{\blk}=531{,}441', r'Check in the first equation.')], ['3','4','4','6'])
P(r'Solve $5^x=625$.', r'$x=4$', 5**4==625)
P(r'Solve $2^{x-3}=32$.', r'$x=8$', 2**(8-3)==32)
P(r'Solve $3^{2x+1}=243$.', r'$x=2$', 3**(2*2+1)==243)
P(r'Solve $7^x=\dfrac{1}{49}$.', r'$x=-2$', Q(7)**-2==Q(1,49))
P(r'Solve $25^x=125$.', r'$x=1\frac12$', S(25)**Rational(3,2)==125)
P(r'Solve $4^{x+2}=8^{x+1}$.', r'$x=1$', 4**3==8**2 and solve(2*(x+2)-3*(x+1))==[1])
P(r'Solve $2^x\times 4^x=64$.', r'$x=2$', 2**2*4**2==64)
P(r'Solve $\log_4 x=2$.', r'$x=16$', 4**2==16)
P(r'Solve $\log_3(2x+1)=3$.', r'$x=13$', 2*13+1==3**3)
P(r'Solve $\log_2(x+1)+\log_2(x-1)=3$.', r'$x=3$', (3+1)*(3-1)==2**3 and solve(x**2-1-8)==[-3,3])
M(r'Ife solved $\log_6(x+5)+\log_6 x=2$ and got $x^2+5x=36$. Ife wrote $x=4$ or $x=-9$. What went wrong? Write the correct answer.', r'$x=-9$ gives the log of a negative number. Not allowed. Only $x=4$', solve(x**2+5*x-36)==[-9,4] and (4+5)*4==6**2)
W(r'The body removes half of the caffeine in the blood about every 5 hours. A drink has 160 mg of caffeine. After how many hours are 20 mg left?', r'$\frac{160}{20}=8=2^3$; 3 halvings; 15 hours', Q(160,2**3)==20 and 3*5==15)
W(r'Money in a savings plan grows 8\% each year. It doubles when $1.08^x=2$. Take logs and find $x$ to the nearest year. Use $\log 2=0.3010$ and $\log 1.08=0.0334$.', r'$x=\frac{0.3010}{0.0334}\approx 9$ years', round(0.3010/0.0334)==9 and near(log10(1.08),.0334,.0001) and round(log10(2)/log10(1.08))==9)
X(r'Solve $2^{x+2}=64$.', r'$x=4$', 2**6==64)
X(r'Solve $9^x=243$.', r'$x=2\frac12$', S(9)**Rational(5,2)==243)
X(r'Solve $\log_5(x-1)=2$.', r'$x=26$', 26-1==5**2)
