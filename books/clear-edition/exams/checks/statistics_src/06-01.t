\input{exams/statistics/stat}
\topic{6.1}{Estimators and the Sampling Distribution of a Proportion}

\begin{definitions}
\defn{Population proportion $p$}{The proportion of the whole population with a feature. It is a parameter.}{}
\defn{Sample proportion $\ph$}{$\ph=\dfrac{x}{n}$, the proportion in the sample. It is a statistic that estimates $p$.}{}
\defn{Unbiased estimator}{A statistic whose sampling distribution has its mean equal to the parameter.}{}
\defn{10\% condition}{When sampling without replacement, the sample is at most 10\% of the population: $n\le 0.10N$.}{}
\end{definitions}

\key{For random samples of size $n$: \; $\mu_{\ph}=p$ \; and \; $\sigma_{\ph}=\sqrt{\dfrac{p(1-p)}{n}}$ (10\% condition). The shape is approximately normal if $np\ge 10$ and $n(1-p)\ge 10$.}

\skill{Biased or unbiased}
\extfig{The dots show four estimates of the center of each target. Which estimator is unbiased with small variability?}{
C & The dots are around the center (unbiased) and close together (small variability).\\
A is biased. B is unbiased, but it varies a lot. & We want both: no bias and small variability.}{\begin{tikzpicture}[font=\scriptsize]\foreach \x/\n in {0/A,1.75/B,3.5/C}{\foreach \r in {.7,.45,.2}\draw[navy](\x,0)circle(\r);\node at(\x,-1){\n};}\foreach \p in {(.45,.4),(.55,.3),(.4,.28),(.52,.45),(1.35,.3),(2.2,.25),(1.45,-.45),(2.1,-.4),(3.42,.05),(3.57,.06),(3.5,-.09),(3.46,-.02)}\fill[orange]\p circle(.055);\end{tikzpicture}}
@@
Q=[3,5,8,12];from itertools import combinations
mx=[max(c) for c in combinations(Q,2)]
@@
\ext{A population is 3, 5, 8, 12. Someone uses the sample maximum of 2 values to estimate the population maximum. Is it unbiased?}{
Sample maxima: 5, 8, 12, 8, 12, 12 & All 6 samples of size 2\\
Mean: $\frac{57}{6}=<<mean(mx)|1>>$ & \\
No. 9.5 is less than the population maximum of 12. & The estimator is too small on average, so it is biased.}
\ext{Does a larger random sample remove bias?}{
No. It makes the variability smaller. & Bias comes from the method. A larger $n$ does not mend it.}

\skill{Center and variability of the sample proportion}
\ext{40\% of the adults in a large city use the library. Random samples of 150 adults are taken. Find the mean and the standard deviation of $\ph$.}{
$\mu_{\ph}=p=<<.4|2>>$ & The center is the true proportion.\\
$150$ is less than 10\% of all adults in the city & Check the 10\% condition before you use the formula.\\
$\sigma_{\ph}=\sqrt{\frac{0.40(0.60)}{150}}=<<sqrt(.24/150)|2>>$ & }
\ext{Interpret $\sigma_{\ph}=0.04$.}{
The proportion of library users in a random sample of 150 adults typically differs from the true proportion of 0.40 by about 0.04. & Name the statistic, the sample size, and the context.}
\ext{How does $\sigma_{\ph}$ change if the sample is 4 times as large?}{
$\sqrt{\frac{0.24}{600}}=<<sqrt(.24/600)|2>>$ & \\
It is divided by $\sqrt4=2$. & $n$ is under the square root.}

\skill{Shape}
\ext{Is the sampling distribution in Example 4 approximately normal?}{
$np=150(0.40)=<<60>>$ & Expected number of successes\\
$n(1-p)=150(0.60)=<<90>>$ & Expected number of failures\\
Both are at least 10, so yes. & Write both numbers.}
\ext{$n=40$ and $p=0.08$. Is $\ph$ approximately normal?}{
$np=40(0.08)=<<3.2|1>>$ & Less than 10\\
No & The distribution is skewed right.}

\skill{Find a probability}
@@
z=(.35-.4)/.04
@@
\extfig{Use Example 4. Find the probability that a random sample of 150 has at most 35\% who use the library.}{
$\ph$ is approximately normal with mean 0.40 and standard deviation 0.04. & Shape, center, variability\\
$z=\frac{0.35-0.40}{0.04}=<<z|2>>$ & \\
$P(\ph\le 0.35)\approx <<Phi(z)|4>>$ & }{<<norm(.4,.04,((0,.35),),'$\\hat p$',[.32,.35,.4,.44,.48],w=5,h=1.6)>>}
@@
s=sqrt(.24/150)
@@
\ext{In one sample of 150, 78 people use the library. Is this surprising if $p=0.40$?}{
$\ph=\frac{78}{150}=<<78/150|2>>$ & \\
$z=\frac{0.52-0.40}{0.04}=<<3|1>>$ & 3 standard deviations above the mean\\
$P(\ph\ge 0.52)\approx <<1-Phi(3)|4>>$. Yes, this is surprising. & The true proportion may be more than 0.40.}

\calc{Example 9: \ky{normalcdf(-1E99,0.35,0.40,0.04)}. Example 10: \ky{normalcdf(0.52,1E99,0.40,0.04)}. In writing: say that $\ph$ is approximately normal, and give its mean and standard deviation.}
@@
sw=sqrt(.7*.3/210)
@@
\world{Clean stoves, India}{hut}{A program says that 70\% of the homes in a region use a clean stove. A random sample of 210 homes is taken. Find the probability that fewer than 65\% of the sample use one, if the program is right.}{$\mu=0.70$, $\sigma=\sqrt{\frac{0.7(0.3)}{210}}\approx <<sw|4>>$. $np=147$ and $n(1-p)=63$, so $\ph$ is approximately normal. $z=\frac{0.65-0.70}{0.0316}\approx <<-.05/sw|2>>$. $P\approx <<Phi(round(-.05/sw,2))|4>>$.}
\storynote{In 1662 John Graunt used church records of births and deaths to estimate the number of people in London. He reasoned from a part of the city to the whole.}{Before an election, a sample of about 1,000 people can estimate the opinion of millions.}

\begin{practice}
>> $x=54$ and $n=120$. Find $\ph$. || <<.45|2>>
>> $p=0.5$, $n=100$. Find $\mu_{\ph}$ and $\sigma_{\ph}$. || 0.5; <<.05|2>>
>> $p=0.2$, $n=64$. Find $\sigma_{\ph}$. || $\sqrt{\frac{0.16}{64}}=<<.05|2>>$
>> $p=0.9$, $n=80$. Is $\ph$ approximately normal? || No. $n(1-p)=8$, which is less than 10.
>> $p=0.3$, $n=50$. Is $\ph$ approximately normal? || Yes. 15 and 35 are at least 10.
>> A town has 900 adults. A sample of 120 is taken without replacement. Is the 10\% condition met? || No. 120 is more than 90.
>> The sampling distribution of a statistic has mean 48. The parameter is 50. Is the statistic unbiased? || No. The mean is not equal to the parameter.
>> $\sigma_{\ph}=0.06$ for $n=60$. Find it for $n=540$ with the same $p$. || $\frac{0.06}{3}=<<.02|2>>$
>> $\ph$ is approximately normal with mean 0.62 and standard deviation 0.02. Find $P(\ph>0.65)$. || $z=1.5$; <<1-Phi(1.5)|4>>
>> In problem 9, find $P(0.60<\ph<0.64)$. || about 0.68
>> For which value of $p$ is $\sigma_{\ph}$ the largest, for a fixed $n$? || $p=0.5$
?? 25\% of a large group of students have a part-time job. Random samples of 75 are taken. What is the standard deviation of $\ph$?
= <<sqrt(.1875/75)|3>>
- <<sqrt(.1875)|3>>
- <<sqrt(.25/75)|3>>
- <<sqrt(75*.1875)|3>>
! $\sqrt{\frac{0.25(0.75)}{75}}$
?? What does ``$\ph$ is an unbiased estimator of $p$'' mean?
= The mean of $\ph$ over all possible samples is $p$.
- Each sample gives $\ph=p$.
- $\ph$ gets smaller as $n$ gets larger.
- The people in the sample told the truth.
! It is about the center of the sampling distribution.
?? Why do we check that $np\ge 10$ and $n(1-p)\ge 10$?
= to know that the sampling distribution of $\ph$ is approximately normal
- to know that the sample is random
- to know that the values are independent
- to know that $\ph$ is unbiased
! It is the normality condition.
?? Why do we check that the sample is at most 10\% of the population?
= so that the formula for $\sigma_{\ph}$ works when we sample without replacement
- so that the sample is large enough
- so that the distribution is normal
- so that the sample is random
! It keeps the trials close to independent.
?? Two companies sample from the same population, with $n=400$ and $n=1600$. How do the standard deviations of $\ph$ compare?
= The first is 2 times the second.
- The first is 4 times the second.
- The second is 2 times the first.
- They are equal.
! $\sqrt{\frac{1600}{400}}=2$
@@
s4=sqrt(.6*.4/96)
@@
?? In a state, 60\% of drivers wear glasses. What is the probability that more than 70\% of a random sample of 96 drivers wear glasses?
= <<1-Phi(2)|4>>
- <<Phi(2)|4>>
- <<1-Phi(1)|4>>
- <<1-Phi(.2)|4>>
! $\sigma_{\ph}=0.05$, $z=2$
?? The graph shows sampling distributions of three estimators of a parameter with the value 20. \par\smallskip{\centering<<curves([('n',(20,2.2),'navy','A','(1.6,1.0)'),('n',(20,1.1),'orange','B','(1.85,1.75)'),('n',(24.5,1),'black!55','C','(4.1,1.75)')],14,28,w=4.8,h=2,step=2)>>\par}\smallskip Which is the best estimator?
= B, because it is unbiased and has the least variability of the unbiased ones
- A, because it is unbiased and has the most variability
- C, because it has the least variability
- A and B are equally good, because both are unbiased
! C has its center at 24.5, so it is biased.
?? A sample of 50 is taken without replacement from a club with 200 members. Which condition is not met?
= the 10\% condition
- the condition that $n\ge 30$
- the randomization condition
- the condition that $p<1$
! 50 is more than 20.
@@
s5=sqrt(.15*.85/340)
@@
>> A phone maker says that 15\% of its phones come back for repair. A store takes a random sample of 340 phones. (a) Find the mean and the standard deviation of $\ph$. (b) Check that $\ph$ is approximately normal. (c) In the sample, 68 phones came back. Find the probability of this many or more if the maker is right. (d) What do you think of the claim? || (a) 0.15; $\sqrt{\frac{0.15(0.85)}{340}}\approx <<s5|4>>$. (b) $np=51$ and $n(1-p)=289$ are at least 10. (c) $\ph=0.20$, $z=\frac{0.05}{0.0194}\approx <<.05/s5|2>>$; probability about <<1-Phi(.05/s5)|4>>. (d) The result would be very unusual, so the true proportion is probably more than 15\%.
\end{practice}
