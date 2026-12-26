\input{exams/statistics/stat}
\topic{}{Exam Practice}

\textbf{Multiple choice.} Choose the best answer. Aim for 45 minutes.
\begin{practice}
@@
T=[[36,84],[54,26]]
@@
??4.1 The table shows 200 patients. Of the patients who got the new drug, what proportion got better? \par\smallskip{\centering<<tab(['New drug','Old drug'],['Better','Not better'],[[72,28],[54,46]])>>\par}
= 0.72
- 0.36
- <<72/126|2>>
- 0.54
! $\frac{72}{100}$: divide by the total for the new drug.
??4.1 Use the table in question 1. Of the patients who got better, what proportion got the old drug?
= <<54/126|3>>
- 0.540
- 0.270
- <<72/126|3>>
! $\frac{54}{126}$
??4.1 A mosaic plot compares two cities. The cuts are at different heights in the two bars, and the bars have the same width. What does this show?
= The groups are the same size, and there is an association.
- The groups are the same size, and there is no association.
- The groups have different sizes, and there is an association.
- The groups have different sizes, and there is no association.
! Width shows size. Different cuts show different conditional proportions.
??4.1 Of 600 students, 45\% take music. Of the students who take music, 40\% also take art. Of the others, 20\% take art. How many students take art?
= <<108+66>>
- 108
- 180
- 360
! $0.40(270)+0.20(330)$
??4.2 A simulation is used to estimate the probability that at least 3 of 8 packages are late when each is late with probability 0.2. What is one trial?
= Choose 8 random digits from 0 to 9 with repeats allowed, and count the digits 0 and 1.
- Choose 3 random digits from 0 to 9 with repeats allowed, and count the digits 0 and 1.
- Choose 8 different digits from 0 to 9, and count the digits 0 and 1.
- Choose random digits until 3 of them are 0 or 1.
! One digit for each package; two of ten digits stand for 0.2.
??4.2 In a simulation with 2,000 trials, an event happened 140 times. Which is the best conclusion?
= The probability of the event is about 0.07.
- The probability of the event is exactly 0.07.
- The event will happen 7 times in the next 100 trials.
- The simulation should be repeated until the event does not happen.
! $\frac{140}{2000}$ is an estimate.
??4.2 Two students estimate the same probability. One uses 100 trials and the other uses 100,000. Which statement follows from the law of large numbers?
= The second estimate is likely to be closer to the true probability.
- The first estimate is always too large.
- Both estimates must be equal.
- The second estimate must be exactly right.
! More trials bring the proportion closer.
??4.3 $P(A)=0.42$, $P(B)=0.33$, $P(A\cap B)=0.12$. What is $P(A\cup B)$?
= <<.63|2>>
- <<.75|2>>
- <<.87|2>>
- <<.51|2>>
! $0.42+0.33-0.12$
??4.3 For the events in question 8, what is the probability that $A$ happens and $B$ does not?
= <<.3|2>>
- <<.42|2>>
- <<.58|2>>
- <<.21|2>>
! $0.42-0.12$
??4.3 $A$ and $B$ are mutually exclusive, $P(A)=0.2$, $P(A\cup B)=0.75$. What is $P(B)$?
= <<.55|2>>
- <<.95|2>>
- <<.15|2>>
- <<.25|2>>
! $0.75-0.20$
??4.3 The probability that a store sells no bicycles on a day is 0.28. What is the probability that it sells at least one?
= 0.72
- 0.28
- 0.14
- 0.56
! The complement
??4.4 65\% of the letters in an office are bills. Of the bills, 30\% are late. Of the other letters, 10\% are late. What proportion of all the letters are late?
= <<.195+.035|3>>
- <<.4|3>>
- <<.195|3>>
- <<.2|3>>
! $0.65(0.30)+0.35(0.10)$
??4.4 In question 12, a letter is late. What is the probability that it is a bill?
= <<.195/.23|3>>
- <<.3|3>>
- <<.65|3>>
- <<.195|3>>
! $\frac{0.195}{0.230}$
??4.4 $P(A\cap B)=0.18$ and $P(A)=0.60$. What is $P(B\mid A)$?
= <<.3|2>>
- <<.42|2>>
- <<.108|3>>
- <<.78|2>>
! $\frac{0.18}{0.60}$
??4.4 A test for a plant disease is positive for 98\% of sick plants and 3\% of healthy plants. In a field, 10\% of the plants are sick. What is the probability that a plant with a positive test is sick?
= <<.098/(.098+.027)|3>>
- 0.980
- 0.098
- <<.98/1.01|3>>
! $\frac{0.098}{0.098+0.027}$
??4.4 Three of the 12 phones in a box are broken. Two phones are taken at random without replacement. What is the probability that both work?
= $\frac{9}{12}\cdot\frac{8}{11}$
- $\frac{9}{12}\cdot\frac{9}{12}$
- $\frac{3}{12}\cdot\frac{2}{11}$
- $\frac{9}{12}+\frac{8}{11}$
! After one working phone is taken, 8 of the 11 left work.
??4.5 $P(A)=0.5$, $P(B)=0.36$, and $P(A\cap B)=0.18$. Which is true?
= $A$ and $B$ are independent.
- $A$ and $B$ are mutually exclusive.
- $P(B\mid A)=0.18$
- $P(A\cup B)=0.86$
! $0.5(0.36)=0.18$
??4.5 A water system has 3 filters that fail independently, each with probability 0.05 in a year. What is the probability that at least one fails?
= <<1-.95**3|3>>
- 0.150
- <<.95**3|3>>
- 0.050
! $1-0.95^3$
??4.5 30\% of all employees at a company work from home. Of the employees in sales, 30\% work from home. Which is true?
= Working from home and being in sales are independent.
- Working from home and being in sales are mutually exclusive.
- 9\% of the employees are in sales.
- 30\% of those who work from home are in sales.
! The conditional probability equals the overall probability.
??4.5 $A$ and $B$ are independent with $P(A)=0.3$ and $P(B)=0.6$. What is $P(A\cup B)$?
= <<.72|2>>
- <<.9|2>>
- <<.18|2>>
- <<.28|2>>
! $0.3+0.6-0.18$
\end{practice}

\textbf{Written questions.} Show your work and write in full sentences.
\begin{practice}[1]
@@
M=[[48,72],[132,148]]
@@
\pr{A library asks 400 visitors if they read on paper only or also read on a screen.

\smallskip{\centering<<tab(['Under 18','18 or older'],['Paper only','Also screen'],M)>>\par}\smallskip
One visitor is chosen at random.
(a)~Find the probability that the visitor reads on paper only. (1 point)
(b)~Find the probability that the visitor is under 18 or reads on paper only. (2 points)
(c)~Find the probability that the visitor reads on paper only, given that the visitor is under 18. (2 points)
(d)~Are ``under 18'' and ``paper only'' independent for these visitors? Give numbers. (3 points)
(e)~Two visitors are chosen at random without replacement. Find the probability that both are under 18. (2 points)}{(a) $\frac{180}{400}=0.45$. (b) $\frac{120+180-48}{400}=\frac{252}{400}=<<252/400|2>>$. (c) $\frac{48}{120}=0.40$. (d) No. $P(\text{paper only}\mid\text{under 18})=0.40$, but $P(\text{paper only})=0.45$. They are not equal. (e) $\frac{120}{400}\cdot\frac{119}{399}\approx <<120*119/400/399|4>>$. \textbf{Scoring:} (a) 1; (b) 1 subtracts the overlap, 1 answer; (c) 1 denominator 120, 1 answer; (d) 1 compares two correct probabilities, 1 states that they differ, 1 conclusion in context; (e) 1 second factor $\frac{119}{399}$, 1 answer.}
@@
a=.7*.02;b2=.3*.09
@@
\pr{A company buys 70\% of its screens from Company P and 30\% from Company Q. Of the screens from P, 2\% have a fault. Of those from Q, 9\% have a fault.
(a)~Draw a tree diagram with all the probabilities. (2 points)
(b)~Find the probability that a screen has a fault. (2 points)
(c)~A screen has a fault. Find the probability that it came from Q. (2 points)
(d)~Ten screens from Company Q are chosen at random. Find the probability that at least one has a fault. (2 points)
(e)~Describe one trial of a simulation for part (d) with random whole numbers from 1 to 100. (2 points)}{(a) P 0.70, Q 0.30; then fault 0.02 and no fault 0.98, and fault 0.09 and no fault 0.91. (b) $0.70(0.02)+0.30(0.09)=0.014+0.027=<<a+b2|3>>$. (c) $\frac{0.027}{0.041}\approx <<b2/(a+b2)|3>>$. (d) $1-0.91^{10}\approx <<1-.91**10|3>>$. (e) Let 1 to 9 mean ``fault'' and 10 to 100 mean ``no fault''. Choose 10 numbers from 1 to 100 with repeats allowed. Record whether at least one is from 1 to 9. \textbf{Scoring:} (a) 1 first branches, 1 second branches; (b) 1 two correct products, 1 sum; (c) 1 divides by the answer to (b), 1 answer; (d) 1 uses the complement, 1 answer; (e) 1 numbers matched with outcomes, 1 ten numbers and what is recorded.}
\end{practice}
