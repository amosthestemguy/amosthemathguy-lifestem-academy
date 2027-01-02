\input{exams/statistics/stat}
\topic{5.2}{Mean and Standard Deviation of a Random Variable}

\begin{definitions}
\defn{Mean, or expected value}{$\mu_X=E(X)=\sum x_i\cdot P(x_i)$. It is the average value of $X$ in a very large number of trials.}{}
\defn{Standard deviation}{$\sigma_X=\sqrt{\sum (x_i-\mu_X)^2\cdot P(x_i)}$. It is the typical distance of $X$ from its mean.}{}
\defn{Variance}{The square of the standard deviation, $\sigma_X^2$.}{}
\end{definitions}

\key{Multiply each value by its probability and add. The mean does not have to be a possible value of $X$. \; For $Y=a+bX$: \; $\mu_Y=a+b\mu_X$ and $\sigma_Y=|b|\,\sigma_X$.}

@@
x=[0,1,2,3];p=[.2,.4,.3,.1];m,s=rv(x,p)
def pt(x,p,X='x'):return '{\\renewcommand{\\arraystretch}{1.2}\\begin{tabular}{|c|'+'c|'*len(x)+'}\\hline\\rowcolor{tint}$'+X+'$&'+'&'.join(map(str,x))+'\\\\\\hline$P('+X.upper()+'='+X+')$&'+'&'.join((show(q,'2') if not isinstance(q,str) else q) for q in p)+'\\\\\\hline\\end{tabular}}'
@@
\skill{The mean}
\extfig{$X$ is the number of machines that need repair on a day. Find the mean.}{
$0(0.20)+1(0.40)$\newline $+2(0.30)+3(0.10)$ & Each value times its probability\\
$=0+0.40+0.60+0.30$ & \\
$=<<m|1>>$ & Add.}{{\footnotesize\setlength{\tabcolsep}{3.5pt}<<pt(x,p)>>}}
\ext{Interpret the mean in Example 1.}{
Over a very large number of days, the average number of machines that need repair is about 1.3 per day. & Say: a very large number, average, context, unit.\\
It does not mean that 1.3 machines need repair on one day. & }
\ext{A repair costs \$80. What is the expected cost per day?}{
$80(1.3)=<<104>>$ dollars & Each machine costs \$80, so multiply the mean by 80.}

\skill{The standard deviation}
\ext{Find the standard deviation of $X$ in Example 1.}{
$(0-1.3)^2(0.20)=<<1.69*.2|3>>$ & Distance from the mean, squared, times the probability\\
$(1-1.3)^2(0.40)=<<.09*.4|3>>$ & \\
$(2-1.3)^2(0.30)=<<.49*.3|3>>$ & \\
$(3-1.3)^2(0.10)=<<2.89*.1|3>>$ & \\
Variance: $<<s*s|3>>$ & Add the four numbers.\\
$\sigma_X=\sqrt{<<s*s|2>>}=<<s|1>>$ & Take the square root.}
\ext{Interpret the standard deviation.}{
The number of machines that need repair on a day typically differs from the mean of 1.3 by about 0.9. & Typical distance from the mean, in context}
\ext{Which has the larger standard deviation: a variable with $P(0)=0.5$, $P(10)=0.5$, or one with $P(4)=0.5$, $P(6)=0.5$?}{
The first one & Both have mean 5. The values 0 and 10 are farther from 5.}

\skill{Change the unit}
\ext{A taxi trip has mean distance 6 km and standard deviation 2.5 km. The price is $Y=3+1.8X$ dollars. Find the mean and the standard deviation of the price.}{
$\mu_Y=3+1.8(6)=<<13.8|2>>$ dollars & Multiply by 1.8 and add 3.\\
$\sigma_Y=1.8(2.5)=<<4.5|2>>$ dollars & Only multiply. Adding 3 does not change the spread.}
\ext{$X$ has mean 40 and standard deviation 6. $Y=100-2X$. Find $\mu_Y$ and $\sigma_Y$.}{
$\mu_Y=100-2(40)=<<20>>$ & \\
$\sigma_Y=|-2|(6)=<<12>>$ & A standard deviation is never negative.}

\skill{Use the mean to decide}
@@
r=[60,20,-15];q=[.5,.3,.2];e,_=rv(r,q)
@@
\ext{A food stand earns \$60 on a dry day, earns \$20 on a cloudy day, and loses \$15 on a wet day. The probabilities are 0.5, 0.3, and 0.2. Find the expected earnings for a day.}{
$60(0.5)+20(0.3)+(-15)(0.2)$ & A loss is negative.\\
$=30+6-3=<<e|0>>$ dollars & }
\ext{Would the owner in Example 9 earn \$33 on each day?}{
No. The owner earns \$60, \$20, or loses \$15. & 33 is the long-run average.\\
Over 100 days, the owner can expect about \$3,300. & $100(33)$}
@@
a=[1,2,3];b=[.25,.5,.25];v=rv(a,b)
@@
\ext{A graph of a distribution is symmetric about 2: $P(1)=0.25$, $P(2)=0.50$, $P(3)=0.25$. Find the mean and the standard deviation.}{
$\mu=<<v[0]|0>>$ & The center of a symmetric distribution\\
$\sigma=\sqrt{1(0.25)+0(0.50)+1(0.25)}\approx <<v[1]|3>>$ & }

\calc{Put the values in \ky{L1} and the probabilities in \ky{L2}. Then \ky{STAT}, \ky{CALC}, \ky{1:1-Var Stats}, with List: \ky{L1} and FreqList: \ky{L2}. Read $\xb$ for $\mu_X$ and $\sigma x$ for $\sigma_X$. On a written answer, also show the sum, such as $0(0.20)+1(0.40)+\cdots=1.3$.}
@@
wx=[0,1,2,3,4];wp=[.05,.15,.3,.35,.15];W=rv(wx,wp)
@@
\world{Delivery vans, Brazil}{delivery-truck}{$X$ is the number of vans that a company uses in a day: $P(0)=0.05$, $P(1)=0.15$, $P(2)=0.30$, $P(3)=0.35$, $P(4)=0.15$. Each van costs \$90 a day, and the garage costs \$40 a day. Find the expected cost for a day.}{$\mu_X=0+0.15+0.60+1.05+0.60=<<W[0]|1>>$ vans. The cost is $Y=40+90X$, so $\mu_Y=40+90(2.4)=<<40+90*W[0]|0>>$ dollars.}
\storynote{Karl Pearson used the name \emph{standard deviation} in the 1890s. The idea of an average weighted by probability is much older. It was in the book of Christiaan Huygens from 1657.}{A company that sells a promise to repair phones uses the expected cost of a repair to set the price of the promise.}

\begin{practice}
@@
x1=[1,2,3,4];p1=[.1,.3,.4,.2];m1,s1=rv(x1,p1)
@@
\pr{Use this table for problems 1 to 5. $X$ is the number of courses that a student takes. Find the mean. \par\smallskip{\centering\footnotesize <<pt(x1,p1)>>\par}}{$0.1+0.6+1.2+0.8=<<m1|1>>$}
>> \needstable{}Find the standard deviation. || $\sqrt{<<s1*s1|2>>}=<<s1|1>>$
>> Interpret the mean. || Over a very large number of students, the average number of courses is about 2.7.
>> \needstable{}Each course costs \$300, and each student pays a \$50 fee. Find the mean total cost. || $50+300(2.7)=<<50+300*2.7|0>>$ dollars
>> \needstable{}Find the standard deviation of the total cost. || $300(0.9)=<<270>>$ dollars
>> $X$ is 5 with probability 0.6 and 10 with probability 0.4. Find $\mu_X$. || <<7>>
>> In problem 6, find $\sigma_X$. || $\sqrt{4(0.6)+9(0.4)}\approx <<sqrt(6)|3>>$
>> $\mu_X=12$, $\sigma_X=3$, $Y=5X-10$. Find $\mu_Y$ and $\sigma_Y$. || 50; 15
>> $\mu_X=8$, $\sigma_X=2$, $Y=20-X$. Find $\mu_Y$ and $\sigma_Y$. || 12; 2
>> A repair costs \$200 with probability 0.1 and \$0 with probability 0.9. Find the expected cost. || \$20
>> The mean of $X$ is 2.4 children. A student says, ``This is impossible, because no home has 2.4 children.'' Is the student right? || No. The mean is a long-run average. It need not be a possible value.
@@
x2=[0,1,2];p2=[.5,.3,.2];m2,s2=rv(x2,p2)
@@
?? $P(X=0)=0.5$, $P(X=1)=0.3$, $P(X=2)=0.2$. What is $E(X)$?
= <<m2|1>>
- 1.0
- 0.5
- 0.3
! $0+0.3+0.4$
?? What is the standard deviation of $X$ in question 12?
= <<s2|2>>
- <<s2**2|2>>
- 1.00
- <<sqrt(1.1)|2>>
! $\sqrt{0.61}\approx 0.78$. The variance is 0.61.
?? The mean number of goals in a match is 2.6. What is the best interpretation?
= Over a very large number of matches, the average number of goals is about 2.6.
- Every match has 2 or 3 goals.
- The most common number of goals is 2.6.
- Half of the matches have more than 2.6 goals.
! The expected value is a long-run average.
?? $T$ is a temperature in $^\circ$C with mean 20 and standard deviation 4. $F=1.8T+32$. What are the mean and the standard deviation of $F$?
= 68 and 7.2
- 68 and 39.2
- 36 and 7.2
- 68 and 4
! $1.8(20)+32$ and $1.8(4)$
?? A shop orders 3 cakes each day at \$6 each and sells each for \$15. It sells 1 with probability 0.2, 2 with probability 0.3, and 3 with probability 0.5. What is the expected profit for a day?
= \$16.50
- \$34.50
- \$27.00
- \$2.30
! Mean sold: 2.3. $15(2.3)-18$
?? $X$ and $W$ take the values 1, 2, 3. $X$ has probabilities 0.4, 0.2, 0.4. $W$ has probabilities 0.1, 0.8, 0.1. Which statement is true?
= The means are equal, and $X$ has the larger standard deviation.
- The means are equal, and $W$ has the larger standard deviation.
- The means and the standard deviations are equal.
- $X$ has the larger mean.
! Both means are 2. $X$ is more often far from 2.
?? A phone plan costs $C=25+0.10M$ dollars, where $M$ is the number of extra minutes. $M$ has mean 60 and standard deviation 30. What is the standard deviation of $C$?
= \$3
- \$28
- \$30
- \$31
! $0.10(30)$
?? $E(X)=3.1$ for the values 2, 3, and 4 with $P(X=2)=0.2$. What is $P(X=4)$?
= <<.3|1>>
- <<.5|1>>
- <<.4|1>>
- <<.8|1>>
! $0.4+3(0.8-c)+4c=3.1$ gives $c=0.3$.
>> $X$ is 0 with probability 0.7 and 4 with probability 0.3. Find $\mu_X$. || 1.2
>> $\mu_X=20$ and $\sigma_X=4$. Find the mean and the standard deviation of $Y=2X+3$. || 43; 8
>> $\sigma_X=6$. Find the standard deviation of $X+10$. || 6
@@
x3=[0,1,2,3];p3=[.35,.4,.15,.1];m3,s3=rv(x3,p3)
@@
>> The number of late workers on a day has the probabilities $P(0)=0.35$, $P(1)=0.40$, $P(2)=0.15$, $P(3)=0.10$. (a) Find the mean and interpret it. (b) Find the standard deviation. (c) Each late worker costs the company \$45. Find the mean and the standard deviation of the daily cost. || (a) $\mu=0.40+0.30+0.30=<<m3|1>>$. Over a very large number of days, about 1 worker per day is late on average. (b) $\sigma=\sqrt{<<s3**2|2>>}\approx <<s3|3>>$. (c) mean \$45; standard deviation $45(0.949)\approx <<45*s3|2>>$ dollars
\end{practice}
