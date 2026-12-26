\input{exams/statistics/stat}
\topic{5.3}{The Binomial Distribution}

\begin{definitions}
\defn{Binomial setting}{A fixed number $n$ of independent trials. Each trial is a success or a failure, and the probability $p$ of a success is the same each time.}{}
\defn{Binomial random variable}{$X$, the number of successes in $n$ trials.}{}
\defn{Binomial formula}{$P(X=x)=\binom nx p^x(1-p)^{n-x}$, \; $x=0,1,\dots,n$}{}
\defn{Mean and standard deviation}{$\mu_X=np$ \; and \; $\sigma_X=\sqrt{np(1-p)}$}{}
\end{definitions}

\key{Check four things: \textbf{two} outcomes, \textbf{independent} trials, a \textbf{fixed number} of trials, and the \textbf{same probability}. In a written answer, say ``binomial'' and give $n$, $p$, and the value or values of $X$.}

\skill{Is it binomial?}
\ext{A phone center answers 85\% of calls within a minute, independently. $X$ is the number of the next 12 calls that are answered within a minute. Is $X$ binomial?}{
Two outcomes: within a minute, or not & Success = within a minute\\
Independent: given & \\
Fixed number: $n=12$ & \\
Same probability: $p=0.85$ & All four are true, so $X$ is binomial.}
\ext{A worker calls people until 5 have agreed to an interview. $X$ is the number of calls. Is $X$ binomial?}{
No & The number of trials is not fixed.}
\ext{A box has 20 lamps, and 6 do not work. You take 5 without replacement. $X$ is the number that do not work. Is $X$ binomial?}{
No & The probability changes after each lamp is taken. The trials are not independent.\\
If the box had 2,000 lamps, it would be close to binomial. & When the sample is at most 10\% of the population, we treat the trials as independent.}

\skill{The formula}
\ext{Each of 5 patients gets better with probability 0.6, independently. Find the probability that exactly 3 get better.}{
$n=5$, \; $p=0.6$, \; $x=3$ & Name the numbers.\\
$\binom53(0.6)^3(0.4)^2$ & 3 successes, 2 failures\\
$=10(0.216)(0.16)=<<binompdf(5,.6,3)|4>>$ & $\binom53=\frac{5!}{3!\,2!}=10$ ways to choose which 3}
\ext{Use Example 4. Find the probability that at least 4 get better.}{
$P(X=4)+P(X=5)$ & At least 4 means 4 or 5.\\
$=5(0.6)^4(0.4)+(0.6)^5$ & \\
$=<<binompdf(5,.6,4)|4>>+<<binompdf(5,.6,5)|4>>\approx <<binompdf(5,.6,4)+binompdf(5,.6,5)|3>>$ & }
\extfig{Describe the graph for $n=5$, $p=0.6$.}{
Peak at 3 & The mean is $5(0.6)=3$.\\
A little skewed left & $p>0.5$: skewed left\newline $p=0.5$: symmetric\newline $p<0.5$: skewed right}{<<bars([str(i) for i in range(6)],[binompdf(5,.6,i) for i in range(6)],.4,.1,'Number who get better','Probability',w=4.4,h=2.2)>>}

\skill{With a calculator}
@@
A=binomcdf(30,.2,4);B=1-binomcdf(30,.2,8)
@@
\ext{20\% of the shoppers in a store use a coupon. Thirty shoppers are chosen at random. Find the probability that at most 4 use a coupon.}{
Binomial, $n=30$, $p=0.2$ & Write this first.\\
$P(X\le 4)=\ky{binomcdf(30,0.2,4)}$ & \ky{cdf} adds from 0 up to 4.\\
$\approx <<A|4>>$ & }
\ext{Use Example 7. Find the probability that more than 8 use a coupon.}{
$P(X>8)=1-P(X\le 8)$ & The complement of ``more than 8'' is ``8 or less''.\\
$=1-\ky{binomcdf(30,0.2,8)}\approx <<B|4>>$ & }
\ext{Use Example 7. Find $P(5\le X\le 8)$.}{
$P(X\le 8)-P(X\le 4)$ & Keep 5, so subtract up to 4.\\
$\approx <<1-B|4>>-<<A|4>>=<<1-B-A|4>>$ & }

\skill{Mean and standard deviation}
\ext{Find the mean and the standard deviation of the number of shoppers with a coupon in Example 7, and interpret the mean.}{
$\mu=30(0.2)=<<6>>$ & $np$\\
$\sigma=\sqrt{30(0.2)(0.8)}\approx <<sqrt(4.8)|2>>$ & $\sqrt{np(1-p)}$\\
In a very large number of groups of 30 shoppers, the average number with a coupon is about 6. & Interpret in context.}

\skill{Is the result a surprise?}
@@
C1=1-binomcdf(30,.2,11)
@@
\ext{In a new store, 12 of 30 random shoppers use a coupon. Is this surprising if the true proportion is 0.2?}{
$P(X\ge 12)=1-\ky{binomcdf(30,0.2,11)}\approx <<C1|4>>$ & Find the probability of 12 \textbf{or more}.\\
Yes. A result this large would happen by chance in less than 1\% of samples. & The proportion in the new store may be greater than 0.2.}

\calc{\ky{2nd} \ky{VARS} opens \ky{DISTR}. One value: \ky{binompdf(n,p,x)}. From 0 up to $x$: \ky{binomcdf(n,p,x)}. For ``at least $x$'': \ky{1-binomcdf(n,p,x-1)}. In a written answer, also say what each number is: binomial, $n=30$, $p=0.2$, $P(X\ge 12)$.}
@@
D1=binompdf(8,.9,8);D2=binompdf(8,.9,7)
@@
\world{Vaccines, Rwanda}{syringe}{A vaccine protects 90\% of the people who get it, independently. Eight people in a family get it. Find the probability that at least 7 are protected.}{$P(X=7)+P(X=8)=8(0.9)^7(0.1)+(0.9)^8\approx <<D2|4>>+<<D1|4>>=<<D1+D2|4>>$.}
\storynote{The numbers $\binom nx$ are in a triangle that is often named after Blaise Pascal, who wrote about it in the 1650s. The same triangle was known long before in China, Persia, and India.}{Factories use the binomial distribution to choose how many parts to check and how many bad parts to accept.}

\begin{practice}
>> Name the four conditions of a binomial setting. || two outcomes; independent trials; a fixed number of trials; the same probability of success
>> Find $\binom62$. || <<15>>
>> $n=4$, $p=0.3$. Find $P(X=2)$. || $6(0.09)(0.49)=<<binompdf(4,.3,2)|4>>$
>> $n=6$, $p=0.5$. Find $P(X=6)$. || <<.5**6|4>>
>> $n=3$, $p=0.8$. Find $P(X\ge 2)$. || $0.384+0.512=<<.896|3>>$
>> $n=50$, $p=0.3$. Find the mean and the standard deviation. || 15; $\sqrt{10.5}\approx <<sqrt(10.5)|2>>$
>> $n=25$, $p=0.4$. Use a calculator for $P(X\le 7)$. || <<binomcdf(25,.4,7)|4>>
>> $n=25$, $p=0.4$. Find $P(X\ge 14)$. || $1-P(X\le 13)\approx <<1-binomcdf(25,.4,13)|4>>$
>> $n=25$, $p=0.4$. Find $P(X=10)$. || <<binompdf(25,.4,10)|4>>
>> Rain falls on 10\% of days. $X$ is the number of days until the next rain. Is $X$ binomial? || No. The number of trials is not fixed.
>> A binomial variable has $n=40$ and mean 26. Find $p$. || <<.65|2>>
?? 35\% of the people in a city ride a bus. Seven people are chosen at random. Which expression is the probability that exactly 2 ride a bus?
= $\binom72(0.35)^2(0.65)^5$
- $\binom72(0.35)^5(0.65)^2$
- $(0.35)^2(0.65)^5$
- $\binom72(0.35)^2$
! 2 successes and 5 failures, in any order
?? $X$ is binomial with $n=20$ and $p=0.6$. Which gives $P(X\ge 13)$?
= \ky{1-binomcdf(20,0.6,12)}
- \ky{1-binomcdf(20,0.6,13)}
- \ky{binomcdf(20,0.6,13)}
- \ky{1-binompdf(20,0.6,13)}
! The complement of 13 or more is 12 or less.
?? $X$ is binomial with $n=100$ and $p=0.1$. What is the standard deviation of $X$?
= 3
- 9
- 10
- <<sqrt(10)|2>>
! $\sqrt{100(0.1)(0.9)}$
?? Which is a binomial random variable?
= the number of the 15 babies born today in a large hospital who weigh more than 4 kg, if the births are independent
- the number of cars that pass until a red one passes
- the total weight of 15 babies
- the number of teachers in a group of 5 people taken from a room with 6 teachers and 4 parents
! Fixed $n$, two outcomes, independent, and the same $p$
?? A test has 10 questions with 4 choices each. A student guesses every answer. What is the probability of at least one right answer?
= $1-(0.75)^{10}$
- $1-(0.25)^{10}$
- $10(0.25)(0.75)^9$
- $(0.75)^{10}$
! The complement is ``none right''.
?? $X$ is binomial with $n=12$ and $p=0.85$. What is the shape of the distribution?
= skewed left
- skewed right
- symmetric
- uniform
! Most values are near 12, with a tail to the left.
?? A maker says that 5\% of its cups are broken. In a random sample of 60 cups, 8 are broken. $P(X\ge 8)\approx <<1-binomcdf(60,.05,7)|3>>$ if the maker is right. What should we think?
= The result is unusual, so the true proportion may be more than 5\%.
- The result is common, so the maker is right.
- The maker is right with probability 0.01.
- Exactly 1\% of the cups are broken.
! The value is less than 0.05.
?? The mean of a binomial variable is 12, and its variance is 3. What is $p$?
= <<.75|2>>
- <<.25|2>>
- <<.5|2>>
- 4
! $1-p=\frac{np(1-p)}{np}=\frac{3}{12}$
>> A baker knows that 12\% of his cakes crack, independently. He bakes 15 cakes. (a) Explain why the number of cracked cakes is binomial. (b) Find the probability that no cake cracks. (c) Find the probability that at least 4 crack. (d) Find and interpret the mean. || (a) Each cake cracks or does not; the cakes are independent; $n=15$ is fixed; $p=0.12$ for each cake. (b) $0.88^{15}\approx <<.88**15|3>>$. (c) $1-P(X\le 3)\approx <<1-binomcdf(15,.12,3)|3>>$. (d) $15(0.12)=<<1.8|1>>$. In a very large number of groups of 15 cakes, the average number that crack is about 1.8.
\end{practice}
