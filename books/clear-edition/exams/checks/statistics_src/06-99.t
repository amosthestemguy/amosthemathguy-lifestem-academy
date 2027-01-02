\input{exams/statistics/stat}
\topic{}{Exam Practice}

\textbf{Multiple choice.} Choose the best answer. Aim for 45 minutes.
\begin{practice}
??6.1 30\% of the homes in a large city have a cat. Random samples of 84 homes are taken. What are the mean and the standard deviation of $\ph$?
= 0.30 and <<sqrt(.21/84)|2>>
- 0.30 and <<sqrt(.21)|2>>
- 25.2 and <<sqrt(84*.21)|2>>
- 0.30 and <<.21/84|4>>
! $\sqrt{\frac{0.3(0.7)}{84}}$
??6.1 For which case is the sampling distribution of $\ph$ approximately normal?
= $n=60$, $p=0.8$
- $n=60$, $p=0.9$
- $n=100$, $p=0.05$
- $n=15$, $p=0.5$
! Both 48 and 12 are at least 10.
??6.1 A statistic has a sampling distribution with mean 15 and very small variability. The parameter is 18. Which is true?
= The statistic is biased, with small variability.
- The statistic is unbiased, with small variability.
- The statistic is biased, with large variability.
- A larger sample would make the statistic unbiased.
! The mean is not equal to the parameter.
@@
s4=sqrt(.5*.5/400)
@@
??6.1 Half of all the voters support a plan. What is the probability that in a random sample of 400 voters fewer than 47\% support it?
= <<Phi(-1.2)|4>>
- <<Phi(1.2)|4>>
- <<Phi(-.06)|4>>
- <<Phi(-2.4)|4>>
! $\sigma_{\ph}=0.025$, $z=-1.2$
??6.2 In a random sample of 200 of a city's many bus drivers, 124 have worked for more than 5 years. Which is a 99\% interval for the proportion of all the drivers?
= $0.62\pm 2.576\sqrt{\frac{0.62(0.38)}{200}}$
- $0.62\pm 1.96\sqrt{\frac{0.62(0.38)}{200}}$
- $0.62\pm 2.576\sqrt{\frac{0.5(0.5)}{124}}$
- $0.62\pm 2.576\cdot\frac{0.62(0.38)}{\sqrt{200}}$
! $z^*=2.576$ for 99\%
??6.2 A 95\% interval for a proportion is $(0.274,\ 0.346)$. What is the margin of error?
= 0.036
- 0.072
- 0.310
- 0.018
! Half of the width
??6.2 Which condition is checked with the counts of successes and failures in the sample?
= the normality condition for a confidence interval
- the randomization condition
- the 10\% condition
- the normality condition for a test
! A test uses $np_0$ and $n(1-p_0)$.
??6.3 A 90\% interval for the proportion of a town's homes with a garden is $(0.38,\ 0.46)$. What is the correct meaning of ``90\%''?
= About 90\% of the intervals made in this way from many random samples would capture the true proportion.
- The true proportion is in $(0.38,\ 0.46)$ with probability 0.90.
- 90\% of the homes are in the interval.
- 90\% of the sample proportions are from 0.38 to 0.46.
! The level describes the method.
??6.3 Which sample size is needed for a margin of error of at most 0.05 with 90\% confidence if no estimate is known?
= <<271>>
- 270
- 385
- 17
! $\frac{1.645^2(0.25)}{0.05^2}\approx <<1.645**2*.25/.0025|1>>$; round up.
??6.3 A store asks 225 customers and gets a margin of error of 0.064. How many customers would give a margin of 0.032, with the same level and $\ph$?
= 900
- 450
- 113
- 675
! 4 times the sample
??6.3 A 95\% interval for the proportion of workers who like a new plan is $(0.48,\ 0.58)$. The boss says that most workers like it. What does the interval show?
= There is not convincing evidence, because values of 0.50 or less are in the interval.
- There is convincing evidence, because 0.53 is greater than 0.50.
- There is convincing evidence, because most of the interval is above 0.50.
- The true proportion is less than 0.50.
! The proportion could be 0.49.
??6.4 In the past, 12\% of a store's orders were late. The owner wants to know if a new delivery company has \emph{reduced} this. Which hypotheses are right?
= $H_0\colon p=0.12$; $H_a\colon p<0.12$
- $H_0\colon p=0.12$; $H_a\colon p\ne 0.12$
- $H_0\colon p<0.12$; $H_a\colon p=0.12$
- $H_0\colon \ph=0.12$; $H_a\colon \ph<0.12$
! Reduced means less than.
??6.4 For the test in question 12, a random sample of 150 orders has 11 late orders. Which counts check the normality condition?
= 18 and 132
- 11 and 139
- 12 and 88
- 15 and 135
! $150(0.12)$ and $150(0.88)$
@@
z14,p14=ztest1(11,150,.12,'<')
@@
??6.5 For the test in question 12, what is the $p$-value?
= <<p14|3>>
- <<2*p14|3>>
- <<1-p14|3>>
- <<Phi((11/150-.12)/sqrt(11/150*139/150/150))|3>>
! $z\approx <<z14|2>>$, left tail; use $p_0$ in the standard deviation.
??6.5 A test has $p$-value 0.034. For which $\alpha$ is $H_0$ rejected?
= 0.05
- 0.01
- 0.02
- 0.03
! $0.034\le 0.05$ only
??6.5 Which sentence is a correct conclusion for a $p$-value of 0.31 and $\alpha=0.05$?
= There is not convincing statistical evidence that more than 40\% of the members would pay more.
- There is convincing statistical evidence that exactly 40\% of the members would pay more.
- We accept that 40\% of the members would pay more.
- There is convincing statistical evidence that more than 40\% of the members would pay more.
! Fail to reject $H_0$. We never accept it.
??6.5 A test of $H_0\colon p=0.5$ against $H_a\colon p\ne 0.5$ gives $z=1.5$. What is the $p$-value?
= <<2*(1-Phi(1.5))|4>>
- <<1-Phi(1.5)|4>>
- <<Phi(1.5)|4>>
- <<2*Phi(1.5)-1|4>>
! $2(0.0668)$
??6.6 A bakery tests $H_0\colon p=0.10$ against $H_a\colon p<0.10$, where $p$ is the proportion of bread that is thrown away with a new plan. What is a Type II error?
= The new plan lowers the proportion, but the test does not find convincing evidence.
- The new plan does not lower the proportion, but the test finds convincing evidence.
- The new plan lowers the proportion, and the test finds convincing evidence.
- The sample was not random.
! $H_0$ is false, but it is not rejected.
??6.6 A test has $\alpha=0.05$ and power 0.70 for a certain true value. What is the probability of a Type II error for that value?
= 0.30
- 0.05
- 0.95
- 0.65
! $1-0.70$
??6.6 Which change makes the power larger without changing $\alpha$?
= Take a larger sample.
- Take a smaller sample.
- Report the $p$-value with more digits.
- Choose a true value closer to the null value.
! Less variability makes a real difference easier to find.
\end{practice}

\textbf{Written questions.} Show your work and write in full sentences.
\begin{practice}[1]
@@
zq,pq=ztest1(98,350,.23,'>')
@@
\pr{Last year 23\% of the 12,000 members of a sports club used the pool each week. The club made the opening hours longer. In a random sample of 350 members this year, 98 use the pool each week. Is there convincing statistical evidence, at $\alpha=0.05$, that the proportion of all members who use the pool each week is greater than last year?
(a)~Name the method and write the hypotheses. Define the parameter. (3 points)
(b)~Check the conditions. (3 points)
(c)~Find the test statistic and the $p$-value. (2 points)
(d)~Write the conclusion in context. (2 points)}{(a) one-sample $z$-test for a population proportion; $p=$ the proportion of all members who use the pool each week this year; $H_0\colon p=0.23$, $H_a\colon p>0.23$. (b) Random: a random sample of 350 members. 10\%: $350\le 1{,}200$. Normal: $350(0.23)=80.5$ and $350(0.77)=269.5$ are at least 10. (c) $\ph=0.28$; $z=\frac{0.28-0.23}{\sqrt{0.23(0.77)/350}}\approx <<zq|2>>$; $p$-value $\approx <<pq|3>>$. (d) $<<pq|3>>\le 0.05$, so we reject $H_0$. There is convincing statistical evidence that the proportion of all members who use the pool each week this year is greater than 0.23. \textbf{Scoring:} (a) 1 method, 1 parameter, 1 hypotheses; (b) 1 for each condition with numbers; (c) 1 $z$, 1 $p$-value; (d) 1 compares and decides, 1 conclusion about $H_a$ in context.}
@@
i1=zint1(153,340,.95);N=1.96**2*.45*.55/.03**2
@@
\pr{In a random sample of 340 of the 25,000 homes in a county, 153 collect rain water.
(a)~The conditions are met. Find a 95\% confidence interval for the proportion of all homes in the county that collect rain water. (3 points)
(b)~Interpret the interval. (2 points)
(c)~The county says that half of its homes collect rain water. What does the interval show about this claim? (2 points)
(d)~How many homes are needed for a margin of error of at most 0.03 with 95\% confidence? Use the sample proportion. (2 points)
(e)~A second study gives a 95\% interval that does not capture the true proportion. Did the second team make a mistake? (1 point)}{(a) one-sample $z$-interval; $0.45\pm 1.96\sqrt{\frac{0.45(0.55)}{340}}$, or $(<<i1[0]|3>>,\ <<i1[1]|3>>)$. (b) We are 95\% confident that the interval from <<i1[0]|3>> to <<i1[1]|3>> captures the true proportion of all homes in the county that collect rain water. (c) 0.50 is in the interval, so it is a likely value. The interval does not give convincing evidence against the claim, but it does not prove the claim. (d) $\frac{1.96^2(0.45)(0.55)}{0.03^2}\approx <<f'{N:,.1f}'|raw>>$, so 1,057 homes. (e) Not necessarily. About 5\% of such intervals miss the true proportion by chance. \textbf{Scoring:} (a) 1 $\ph=0.45$, 1 formula or command with inputs, 1 interval; (b) 1 level and interval, 1 parameter in context; (c) 1 notes that 0.50 is inside, 1 correct meaning; (d) 1 work, 1 rounds up; (e) 1.}
\end{practice}
