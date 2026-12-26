\input{exams/statistics/stat}
\topic{}{Exam Practice}

\textbf{Multiple choice.} Choose the best answer. Aim for 45 minutes.
\begin{practice}
@@
x=[0,1,2,3];p=[.15,.35,.3,.2];m,s=rv(x,p)
@@
??5.1 $P(X=0)=0.15$, $P(X=1)=0.35$, $P(X=2)=0.30$, and 3 is the only other value. What is $P(X\ge 2)$?
= <<.5|2>>
- <<.3|2>>
- <<.2|2>>
- <<.8|2>>
! $P(X=3)=0.20$; $0.30+0.20$
??5.1 For the variable in question 1, what is $P(X=3\mid X\ge 1)$?
= <<.2/.85|3>>
- 0.200
- <<.2/.5|3>>
- <<.2/.65|3>>
! $\frac{0.20}{0.85}$
??5.2 For the variable in question 1, what is the mean?
= <<m|2>>
- 1.50
- 0.95
- 2.00
! $0.35+0.60+0.60$
??5.2 The number of visitors in an hour has mean 24 and standard deviation 5. Each visitor pays \$8, and the guide costs \$50 an hour. What are the mean and the standard deviation of the profit for an hour, in dollars?
= 142 and 40
- 142 and $-10$
- 192 and 40
- 142 and 90
! $8(24)-50$ and $8(5)$
??5.2 A phone repair costs \$120 with probability 0.08 and \$45 with probability 0.15. In all other cases it costs nothing. What is the expected cost?
= \$<<9.6+6.75|2>>
- \$82.50
- \$<<165*.23|2>>
- \$<<9.6|2>>
! $120(0.08)+45(0.15)$
??5.3 Which is \emph{not} needed for a binomial variable?
= The probability of a success is 0.5.
- The trials are independent.
- The number of trials is fixed.
- Each trial has two outcomes.
! $p$ can be any number from 0 to 1, but it must be the same each time.
??5.3 18\% of the adults in a country speak Spanish. What is the probability that exactly 3 of 10 random adults speak Spanish?
= <<binompdf(10,.18,3)|3>>
- <<.18**3*.82**7|3>>
- <<binomcdf(10,.18,3)|3>>
- <<1-binomcdf(10,.18,3)|3>>
! $\binom{10}{3}(0.18)^3(0.82)^7$
??5.3 $X$ is binomial with $n=48$ and $p=0.25$. What are the mean and the standard deviation?
= 12 and 3
- 12 and 9
- 36 and 3
- 12 and 6
! $48(0.25)$ and $\sqrt{48(0.25)(0.75)}$
??5.3 A train is on time with probability 0.92, independently. What is the probability that at least one of the next 6 trains is late?
= <<1-.92**6|3>>
- <<.92**6|3>>
- <<.08**6|3>>
- 0.480
! $1-0.92^6$
??5.4 The masses of oranges are normal with mean 180 g and standard deviation 15 g. About what percent have a mass from 165 g to 210 g?
= 81.5\%
- 95\%
- 68\%
- 47.5\%
! $34\%+47.5\%$
??5.4 In a normal distribution, 2.5\% of the values are above 74 and 16\% are below 50. What is the mean?
= 58
- 62
- 60
- 66
! 74 is $\mu+2\sigma$ and 50 is $\mu-\sigma$, so $3\sigma=24$.
??5.5 The time for a phone to charge is normal with mean 65 minutes and standard deviation 8 minutes. What is the probability that it takes more than 75 minutes?
= <<1-Phi(1.25)|4>>
- <<Phi(1.25)|4>>
- <<1-Phi(.8)|4>>
- <<Phi(-.1)|4>>
! $z=\frac{10}{8}=1.25$
??5.5 What proportion of a standard normal distribution is from $-0.5$ to $1.5$?
= <<Phi(1.5)-Phi(-.5)|4>>
- <<Phi(1.5)|4>>
- <<Phi(1.5)-Phi(.5)|4>>
- <<Phi(1.5)+Phi(-.5)-.5|4>>
! $<<Phi(1.5)|4>>-<<Phi(-.5)|4>>$
??5.6 The lengths of a fish are normal with mean 34 cm and standard deviation 5 cm. What length is at the 30th percentile?
= <<34-.52*5|1>> cm
- <<34+.52*5|1>> cm
- <<34*.3|1>> cm
- <<34-.3*5|1>> cm
! $z\approx -0.52$
??5.6 The weights of boxes are normal with mean 12 kg. 10\% weigh more than 13.6 kg. What is the standard deviation?
= <<1.6/1.28|2>> kg
- <<1.6*1.28|2>> kg
- <<1.6/.1|2>> kg
- <<1.6/1.645|2>> kg
! $1.28=\frac{1.6}{\sigma}$
??5.7 What does the central limit theorem say?
= For large samples, the sampling distribution of the mean is approximately normal.
- For large samples, the data in the sample are approximately normal.
- All large populations are approximately normal.
- The sample mean is equal to the population mean for large samples.
! It is about the shape of the distribution of sample means.
??5.7 A population is skewed left. Many random samples of size 80 are taken. Which graph is most likely skewed left?
= a histogram of the values in one of the samples
- a histogram of the sample means
- a normal curve
- a histogram of the differences between pairs of sample means
! One sample looks like the population.
??5.7 In 1,000 simulated random assignments with no effect, 37 gave a difference at least as large as the one in the experiment. What is the best conclusion?
= The result would happen by chance alone in about 3.7\% of assignments, so it is evidence of an effect.
- The treatment had an effect on 3.7\% of the subjects.
- The probability that the treatment works is 0.963.
- The result is very common by chance alone.
! $\frac{37}{1000}=0.037$
??5.3 A seed company says that 95\% of its seeds grow. A gardener plants 40, and 33 grow. If the claim is true, $P(X\le 33)\approx <<binomcdf(40,.95,33)|3>>$. What should the gardener think?
= The claim is probably too high, because this result is very unlikely if it is true.
- The claim is true, because 33 is most of 40.
- The claim is true with probability <<binomcdf(40,.95,33)|3>>.
- Exactly 82.5\% of all the company's seeds grow.
! A small probability is evidence against the claim.
??5.5 The weights of adults on a boat are normal with mean 76 kg and standard deviation 12 kg. Two adults are chosen at random. What is the probability that both weigh more than 88 kg?
= <<(1-Phi(1))**2|4>>
- <<(1-Phi(1))|4>>
- <<Phi(1)**2|4>>
- <<2*(1-Phi(1))|4>>
! $(0.1587)^2$
\end{practice}

\textbf{Written questions.} Show your work and write in full sentences.
\begin{practice}[1]
@@
xx=[1,2,3,4,5];pp=[.3,.25,.2,.15,.1];M,S=rv(xx,pp)
@@
\pr{$X$ is the number of nights that a guest stays at a hotel: $P(1)=0.30$, $P(2)=0.25$, $P(3)=0.20$, $P(4)=0.15$, $P(5)=0.10$.
(a)~Find the probability that a guest stays at least 3 nights. (1 point)
(b)~Find and interpret the mean of $X$. (3 points)
(c)~Find the standard deviation of $X$. (2 points)
(d)~The price is \$20 for cleaning and \$75 for each night. Find the mean and the standard deviation of the price. (2 points)
(e)~Eight guests are chosen at random. Find the probability that at least 5 of them stay 3 or more nights. (2 points)}{(a) $0.20+0.15+0.10=0.45$. (b) $1(0.30)+2(0.25)+3(0.20)+4(0.15)+5(0.10)=<<M|1>>$. Over a very large number of guests, the average stay is about 2.5 nights. (c) $\sqrt{<<S**2|2>>}\approx <<S|3>>$ nights. (d) mean $20+75(2.5)=<<20+75*M|2>>$ dollars; standard deviation $75(<<S|3>>)\approx <<75*S|2>>$ dollars. (e) binomial, $n=8$, $p=0.45$; $P(X\ge 5)=1-P(X\le 4)\approx <<1-binomcdf(8,.45,4)|3>>$. \textbf{Scoring:} (a) 1; (b) 1 sum shown, 1 answer, 1 long-run interpretation in context; (c) 1 work, 1 answer; (d) 1 mean, 1 standard deviation; (e) 1 binomial with $n$ and $p$, 1 answer.}
@@
z1=(46-40)/6;pa=1-Phi(1);z2=round(invnorm(.05),3)
@@
\pr{The time to load a truck is approximately normal with mean 40 minutes and standard deviation 6 minutes.
(a)~Find the probability that a truck takes more than 46 minutes to load. (3 points)
(b)~Find the probability that a truck takes from 34 to 43 minutes. (2 points)
(c)~The fastest 5\% of the loading times earn a prize. Find the longest time that earns a prize. (2 points)
(d)~Six trucks are chosen at random. Find the probability that exactly 2 of them take more than 46 minutes. (3 points)}{(a) normal, $\mu=40$, $\sigma=6$; $z=\frac{46-40}{6}=1$; $P(X>46)\approx <<pa|4>>$. (b) $z=-1$ and $z=0.5$; $<<Phi(.5)|4>>-<<Phi(-1)|4>>=<<Phi(.5)-Phi(-1)|4>>$. (c) $z\approx <<z2|3>>$; $40-1.645(6)\approx <<40-1.645*6|1>>$ minutes. (d) binomial, $n=6$, $p\approx <<pa|4>>$; $\binom62(<<pa|4>>)^2(<<1-pa|4>>)^4\approx <<binompdf(6,pa,2)|3>>$. \textbf{Scoring:} (a) 1 normal with $\mu$ and $\sigma$, 1 boundary and direction, 1 answer; (b) 1 both boundaries, 1 answer; (c) 1 correct $z$, 1 answer in minutes; (d) 1 binomial, 1 $n$ and $p$ from part (a), 1 answer.}
\end{practice}
