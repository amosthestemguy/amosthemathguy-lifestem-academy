from api import *
B=(True,False)
imp=lambda p,q:(not p) or q
row=lambda f:''.join('T' if f(p,q) else 'F' for p in B for q in B)
def venn2(l='A',r='B',a='',b='',m='',o='',s='.8'): return (r'\par\smallskip\centering\begin{tikzpicture}[scale=%s,font=\small]\draw (-2.3,-1.6) rectangle (2.3,1.75);\draw[thick] (-.62,0) circle (1.1);\draw[thick] (.62,0) circle (1.1);\node at (-1.35,1.2) {%s};\node at (1.35,1.2) {%s};\node at (-1.1,0) {%s};\node at (1.1,0) {%s};\node at (0,0) {%s};\node at (1.9,-1.3) {%s};\end{tikzpicture}'%(s,l,r,a,b,m,o))
def venn3(A,B_,C,v,s='.8'):
    pos=[(-1.25,.85),(1.25,.85),(0,-1.4),(0,.95),(-.72,-.25),(.72,-.25),(0,.1),(2.05,-2.0)]
    return (r'\par\smallskip\centering\begin{tikzpicture}[scale=%s,font=\small]\draw (-2.4,-2.3) rectangle (2.4,2.1);\foreach\x/\y in{-.65/.42,.65/.42,0/-.7}\draw[thick] (\x,\y) circle (1.2);\node at (-1.75,1.6) {%s};\node at (1.75,1.6) {%s};\node at (-1.75,-1.75) {%s};'%(s,A,B_,C)+''.join(r'\node at (%s,%s) {%s};'%(p[0],p[1],t) for p,t in zip(pos,v))+r'\end{tikzpicture}')

T('03-01',split=3)
R(r'$\cap$ = in both. \quad $\cup$ = in one or the other or both. \quad $A^\prime$ = in $U$ but not in $A$. \quad $n(A\cup B)=n(A)+n(B)-n(A\cap B)$')
F(r'Of 50 students, 28 play football, 24 play volleyball and 9 play both. How many play neither?', [
 (r'28-9=\blk', r'Football only'),
 (r'24-9=\blk', r'Volleyball only'),
 (r'19+9+15=\blk', r'Football or volleyball or both'),
 (r'50-43=\blk', r'Neither')], ['19','15','43','7'])
P(r'List the set of prime numbers between 10 and 25.', r'$\{11,13,17,19,23\}$', [k for k in range(11,25) if sp.isprime(k)]==[11,13,17,19,23])
P(r'$P=\{2,5,7,9\}$ and $Q=\{1,5,8,9\}$. Find $P\cup Q$.', r'$\{1,2,5,7,8,9\}$', {2,5,7,9}|{1,5,8,9}=={1,2,5,7,8,9})
P(r'Use $P$ and $Q$ from Problem 2. Find $P\cap Q$.', r'$\{5,9\}$', {2,5,7,9}&{1,5,8,9}=={5,9})
P(r'$U=\{1,2,\ldots,10\}$ and $A=\{$factors of 10$\}$. Find $A^\prime$.', r'$\{3,4,6,7,8,9\}$', set(range(1,11))-{k for k in range(1,11) if 10%k==0}=={3,4,6,7,8,9})
P(r'List all the subsets of $\{x,y\}$.', r'$\emptyset$, $\{x\}$, $\{y\}$, $\{x,y\}$', sum(1 for k in range(3) for _ in itertools.combinations('xy',k))==4)
P(r'$n(A)=23$, $n(B)=17$ and $n(A\cap B)=8$. Find $n(A\cup B)$.', r'32', 23+17-8==32)
P(r'Shade $A\cap B^\prime$.'+venn2('$A$','$B$'), r'The part of circle $A$ that is outside circle $B$', 'hand: region in A and not in B')
P(r'$n(U)=60$, $n(A)=35$, $n(B)=30$ and $n(A\cup B)=52$. Find $n(A\cap B)$ and $n((A\cup B)^\prime)$.', r'13; 8', 35+30-52==13 and 60-52==8)
P(r'(WAEC style) In a group of 70 people, 45 speak Hausa and 38 speak Yoruba. Everyone speaks at least one of the two. How many speak both? How many speak Hausa only?', r'13; 32', 45+38-70==13 and 45-13==32)
P(r'(JAMB style) A set has 64 subsets. How many elements has it?\wbopts{5}{6}{8}{32}', r'B, 6', 2**6==64)
M(r'$n(A)=12$, $n(B)=10$ and $n(A\cap B)=4$. Amina wrote $n(A\cup B)=22$. What went wrong? Write the correct answer.', r'The 4 in both sets were counted two times. $12+10-4=18$', 12+10-4==18)
W(r'A clinic tests 80 people. 27 have malaria, 19 have typhoid and 42 have neither. How many have both?', r'8 people', 27+19-(80-42)==8)
W(r'Of 100 farmers, 64 grow cassava. 25 of these also grow maize. 11 farmers grow neither. How many grow maize?', r'50 farmers', 100-11-64+25==50)
X(r'$A=\{1,3,5,7\}$ and $B=\{3,4,5\}$. Find $A\cap B$.', r'$\{3,5\}$', {1,3,5,7}&{3,4,5}=={3,5})
X(r'How many subsets has a set of 4 elements?', r'16', 2**4==16)
X(r'$n(A)=15$, $n(B)=9$, $n(A\cap B)=6$. Find $n(A\cup B)$.', r'18', 15+9-6==18)

T('03-02',split=3)
R(r'Fill the middle first. Then fill the parts for two sets. Then fill the parts for one set. All the parts add up to the total.\\$n(A\cup B\cup C)=n(A)+n(B)+n(C)-n(A\cap B)-n(B\cap C)-n(A\cap C)+n(A\cap B\cap C)$')
F(r'$n(A)=20$, $n(A\cap B)=9$, $n(A\cap C)=7$ and $n(A\cap B\cap C)=4$. How many are in $A$ only?', [
 (r'9-4=\blk', r'In $A$ and $B$ but not in $C$'),
 (r'7-4=\blk', r'In $A$ and $C$ but not in $B$'),
 (r'20-(5+3+\blk)=\blk', r'Subtract all three parts from $n(A)$.')], ['5','3','4','8'])
V=venn3('$P$','$Q$','$R$',(7,5,6,4,2,3,1,8),'.95')
P(r'Use this diagram for Problems 1 to 5. Find $n(P)$.'+V, r'14', 7+4+2+1==14)
P(r'Find $n(Q\cap R)$.', r'4', 3+1==4)
P(r'How many are in exactly two of the sets?', r'9', 4+2+3==9)
P(r'How many are in exactly one of the sets?', r'18', 7+5+6==18)
P(r'Find $n(P\cup Q\cup R)$ and $n(U)$.', r'28; 36', 7+5+6+4+2+3+1==28 and 28+8==36)
P(r'$n(A)=18$, $n(B)=15$, $n(C)=12$, $n(A\cap B)=6$, $n(B\cap C)=5$, $n(A\cap C)=4$ and $n(A\cap B\cap C)=2$. Find $n(A\cup B\cup C)$.', r'32', 18+15+12-6-5-4+2==32)
P(r'(WAEC style) 60 students each take at least one of Art, Biology and Chemistry. 30 take Art, 28 take Biology and 26 take Chemistry. 11 take Art and Biology, 10 take Biology and Chemistry, and 9 take Art and Chemistry. How many take all three?', r'6', 60-(30+28+26-11-10-9)==6)
P(r'Use Problem 7. Fill in the Venn diagram.'+venn3('Art','Bio','Chem',['']*8,'1.1'), r'All 6; Art and Bio only 5; Bio and Chem only 4; Art and Chem only 3; Art only 16; Bio only 13; Chem only 13', (11-6,10-6,9-6,30-14,28-15,26-13)==(5,4,3,16,13,13) and 6+5+4+3+16+13+13==60)
P(r'In a Venn diagram of three sets, the seven inside parts are $2x$, $x$, $3x$, 4, 5, 6 and 3. Their total is 48. Find $x$.', r'$x=5$', solve(6*x+4+5+6+3-48)==[5])
P(r'(JAMB style) Everyone in a club of 40 plays at least one of 3 games. 22 play exactly one. 5 play all three. How many play exactly two?\wbopts{8}{13}{17}{18}', r'B, 13', 40-22-5==13)
M(r'$n(A\cap B)=10$ and $n(A\cap B\cap C)=3$. Efe says that 10 are in $A$ and $B$ only. What went wrong? Write the correct answer.', r'The 10 include the 3 who are in all three sets. $10-3=7$', 10-3==7)
W(r'A shop asks 90 customers what they buy. 40 buy bread, 35 buy milk and 30 buy eggs. 12 buy bread and milk, 10 buy milk and eggs, and 11 buy bread and eggs. 4 buy all three. How many buy none of them?', r'14 customers', 90-(40+35+30-12-10-11+4)==14)
X(r'$n(P\cap Q)=12$ and $n(P\cap Q\cap R)=5$. How many in $P$ and $Q$ only?', r'7', 12-5==7)
X(r'50 people: 21 like one fruit, 14 like two, 6 like three. How many like none?', r'9', 50-21-14-6==9)
X(r'$n(A)=16$, $n(B)=11$, $n(A\cup B)=22$. Find $n(A\cap B)$.', r'5', 16+11-22==5)

tt=r'\par\smallskip{\centering\renewcommand{\arraystretch}{1.25}\begin{tabular}{|c|c|p{1.1cm}|p{1.5cm}|}\hline $p$&$q$&%s&%s\\\hline T&T&&\\\hline T&F&&\\\hline F&T&&\\\hline F&F&&\\\hline\end{tabular}\par}'
T('03-03',split=3)
R(r'$\sim$ not. \; $\wedge$ and. \; $\vee$ or. \; $p\Rightarrow q$ is false only when $p$ is true and $q$ is false.\\Not ``all\textquotedblright{} = ``some \ldots\ not\textquotedblright{}. \; Not ``some\textquotedblright{} = ``no\textquotedblright{}. \; $p\Rightarrow q$ has the contrapositive $\sim q\Rightarrow\,\sim p$.')
F(r'$p$ is true and $q$ is false. Find the truth value of $(p\vee q)\Rightarrow q$. Write T or F.', [
 (r'p\vee q:\;\blk', r'One true part is enough for ``or\textquotedblright{}.'),
 (r'q:\;\blk', r'This is given.'),
 (r'(p\vee q)\Rightarrow q:\;\blk', r'True $\Rightarrow$ false')], ['T','F','F'])
assert (True or False) and not imp(True or False,False)
P(r'Is ``Open the window.\textquotedblright{} a statement in logic? Give a reason.', r'No. It is a command. It is not true or false', 'hand: a command has no truth value')
P(r'Write the negation: ``The road is wet.\textquotedblright{}', r'The road is not wet', 'hand: put not')
P(r'Write the negation: ``All the books are new.\textquotedblright{}', r'Some of the books are not new', all((not all(v))==any(not k for k in v) for v in itertools.product(B,repeat=3)))
P(r'Write the negation: ``Some goats are white.\textquotedblright{}', r'No goats are white', all((not any(v))==all(not k for k in v) for v in itertools.product(B,repeat=3)))
P(r'$p$: ``9 is even.\textquotedblright{}\ \; $q$: ``9 is a square number.\textquotedblright{}\ \; Give the truth values of $p\wedge q$ and $p\vee q$.', r'$p\wedge q$ is false; $p\vee q$ is true', (not (9%2==0 and math.isqrt(9)**2==9)) and (9%2==0 or math.isqrt(9)**2==9))
P(r'Complete the truth table.'+tt%(r'$\sim q$',r'$p\wedge\!\sim q$'), r'$\sim q$: F T F T; \; $p\wedge\!\sim q$: F T F F', row(lambda p,q:not q)=='FTFT' and row(lambda p,q:p and not q)=='FTFF')
P(r'Complete the truth table.'+tt%(r'$\sim p$',r'$\sim p\vee q$'), r'$\sim p$: F F T T; \; $\sim p\vee q$: T F T T', row(lambda p,q:not p)=='FFTT' and row(lambda p,q:(not p) or q)=='TFTT')
P(r'Compare the last column of Problem 7 with $p\Rightarrow q$. What do you see?', r'They are the same: T F T T. So $\sim p\vee q$ is equivalent to $p\Rightarrow q$', row(lambda p,q:(not p) or q)==row(imp)=='TFTT')
P(r'Write the converse and the contrapositive: ``If it is a cow, then it eats grass.\textquotedblright{}', r'Converse: If it eats grass, then it is a cow. Contrapositive: If it does not eat grass, then it is not a cow', all(imp(p,q)==imp(not q,not p) for p in B for q in B))
P(r'(JAMB style) Which one is equivalent to $\sim(p\vee q)$?\wbopts{$\sim p\,\vee\sim q$}{$\sim p\,\wedge\sim q$}{$p\,\wedge\sim q$}{$\sim p\vee q$}', r'B, $\sim p\,\wedge\sim q$', [row(f)==row(lambda p,q:not(p or q)) for f in (lambda p,q:not p or not q,lambda p,q:not p and not q,lambda p,q:p and not q,lambda p,q:not p or q)]==[False,True,False,False])
M(r'``All nurses work hard. Bisi works hard.\textquotedblright{}\ Femi says that Bisi must be a nurse. What went wrong? Say what we can know.', r'Femi used the converse. People who are not nurses can work hard too. We cannot tell if Bisi is a nurse', any(imp(p,q) and q and not p for p in B for q in B))
W(r'(WAEC style) A machine has this rule: ``If the door is open, then the motor is off.\textquotedblright{}\ The motor is on. What can you say about the door? Give a reason.', r'The door is not open (contrapositive)', all(not p for p in B for q in B if imp(p,q) and not q))
W(r'One of two students broke a window. Obi says: ``Ada broke it.\textquotedblright{}\ Ada says: ``Obi is lying.\textquotedblright{}\ Only one of them tells the truth. Can you tell who broke it? Try both cases.', r'No. If Ada broke it, only Obi tells the truth. If Obi broke it, only Ada tells the truth. Both cases fit', all((ada + (not ada))==1 for ada in B))
X(r'Write the negation: ``All birds can fly.\textquotedblright{}', r'Some birds cannot fly', all((not all(v))==any(not k for k in v) for v in itertools.product(B,repeat=2)))
X(r'$p$ is true and $q$ is false. Is $p\Rightarrow q$ true or false?', r'False', imp(True,False) is False)
X(r'$p$ is false and $q$ is true. Is $p\vee q$ true or false?', r'True', (False or True) is True)

T('03-04',split=3)
R(r'Put the first number for the first letter and the second number for the second letter. \; \textbf{Identity} $e$: $a\ast e=a$ for every $a$. \; \textbf{Inverse} of $a$: $a\ast a^{-1}=e$.')
F(r'$a\ast b=a+b-6$. Find the identity $e$ and the inverse of 10.', [
 (r'a+e-6=a', r'Write $a\ast e=a$.'),
 (r'e=\blk', r'Solve for $e$.'),
 (r'10+x-6=\blk', r'Write $10\ast x=e$.'),
 (r'x=\blk', r'This is the inverse of 10.')], ['6','6','2'])
assert solve(10+x-6-6)==[2]
P(r'$a\ast b=2a+3b$. Find $5\ast 4$.', r'22', 2*5+3*4==22)
P(r'$a\ast b=a^2-ab$. Find $3\ast(-2)$.', r'15', 9-3*-2==15)
P(r'$a\ast b=ab-a$. Find $(2\ast 5)\ast 3$.', r'16', (lambda f:f(f(2,5),3))(lambda a,b:a*b-a)==16)
P(r'$x\ast y=3x-y$. Find $x$ if $x\ast 7=11$.', r'$x=6$', solve(3*x-7-11)==[6])
P(r'$a\ast b=a+4b$. Is $\ast$ commutative? Use 1 and 2.', r'No. $1\ast 2=9$ but $2\ast 1=6$', (1+4*2,2+4*1)==(9,6))
P(r'$a\ast b=a+b+ab$. Show that $\ast$ is commutative.', r'$b\ast a=b+a+ba=a+b+ab=a\ast b$', expand((a_+b_+a_*b_)-(b_+a_+b_*a_))==0)
P(r'Is the set $\{-1,0,1\}$ closed under multiplication? Is it closed under addition?', r'Yes; no, because $1+1=2$ is not in the set', all(i*j in(-1,0,1) for i in(-1,0,1) for j in(-1,0,1)) and 1+1 not in(-1,0,1))
P(r'$a\ast b=\dfrac{ab}{5}$. Find the identity and the inverse of 2.', r'$e=5$; inverse $\frac{25}{2}$', simplify(a_*5/5-a_)==0 and 2*Q(25,2)/5==5)
P(r'(WAEC style) $a\ast b=a+b+3$ on the real numbers. Find the identity and the inverse of 4.', r'$e=-3$; inverse $-10$', simplify(a_-3+3-a_)==0 and 4-10+3==-3)
P(r'(JAMB style) $p\ast q=p^2-2q$. Find $3\ast(2\ast 1)$.\wbopts{3}{5}{7}{13}', r'B, 5', (lambda f:f(3,f(2,1)))(lambda p,q:p*p-2*q)==5)
M(r'$a\ast b=4a-b$. Chika wrote $2\ast 5=4(5)-2=18$. What went wrong? Write the correct answer.', r'The first number goes in for $a$. $4(2)-5=3$', 4*2-5==3)
W(r'Two resistors in a circuit, side by side, act like one resistor of $a\ast b=\dfrac{ab}{a+b}$ ohms. Find $6\ast 3$ and $12\ast 4$.', r'2 ohms; 3 ohms', Q(18,9)==2 and Q(48,16)==3)
W(r'A wheel can be turned in three ways: $e$ is no turn, $r$ is $\frac13$ of a turn and $s$ is $\frac23$ of a turn. $a\ast b$ means ``do $a$, then $b$.\textquotedblright{} Find $r\ast r$ and the inverse of $r$.', r'$r\ast r=s$; the inverse of $r$ is $s$, because $r\ast s$ is a full turn', (1+1)%3==2 and [k for k in range(3) if (1+k)%3==0]==[2])
X(r'$a\ast b=3a-2b$. Find $4\ast 5$.', r'2', 3*4-2*5==2)
X(r'$a\ast b=a+b-9$. Find the identity.', r'9', simplify(a_+9-9-a_)==0)
X(r'$a\ast b=a^2+b$. Find $b$ if $3\ast b=20$.', r'11', 20-9==11)
