\input{exams/statistics/stat}
\topic{}{Exam Practice}

\textbf{Multiple choice.} Choose the best answer. Aim for 45 minutes.
\begin{practice}
?? A population has mean 60 and standard deviation 15. For random samples of 100, what are the mean and the standard deviation of $\xb$?
= 60 and 1.5
- 60 and 15
- 60 and 0.15
- 6 and 1.5
! $\frac{15}{\sqrt{100}}$
?? A population is strongly skewed right. Which describes the sampling distribution of $\xb$ for $n=100$?
= approximately normal
- strongly skewed right, like the population
- uniform
- skewed left
! central limit theorem
?? Times to run a race are skewed with mean 52 minutes and standard deviation 12 minutes. What is the probability that the mean of 64 random runners is less than 50 minutes?
= <<Phi(-2/1.5)|3>>
- <<Phi(-2/12)|3>>
- <<1-Phi(-2/1.5)|3>>
- <<Phi(-2/(12/64))|3>>
! $\sigma_{\xb}=1.5$, $z\approx -1.33$
?? Two populations have standard deviations 8 and 6. Random samples of 32 and 18 are taken. What is the standard deviation of $\xb_1-\xb_2$?
= 2.00
- 2.83
- 0.00
- 1.98
! $\sqrt{\frac{64}{32}+\frac{36}{18}}=\sqrt 4$
?? Why is a $t$-distribution used for a mean when $\sigma$ is not known?
= The value $s$ varies from sample to sample, which adds uncertainty.
- The sample mean is biased.
- The population must be skewed.
- The sample is larger than 30.
! The tails have more area.
?? A random sample of 22 bags has a mean of 9.6 kg and a standard deviation of 0.9 kg. Which is a 90\% interval for the population mean, if the conditions are met?
= $9.6\pm <<ts(.9,21)|3>>\cdot\frac{0.9}{\sqrt{22}}$
- $9.6\pm <<ts(.95,21)|3>>\cdot\frac{0.9}{\sqrt{22}}$
- $9.6\pm 1.645\cdot\frac{0.9}{\sqrt{22}}$
- $9.6\pm <<ts(.9,21)|3>>\cdot\frac{0.9}{\sqrt{21}}$
! $df=21$, right tail 0.05
?? A 95\% interval for a mean number of visits per day is $(112,\ 128)$. Which is the correct interpretation?
= We are 95\% confident that the interval captures the true mean number of visits per day.
- On 95\% of the days, there are from 112 to 128 visits.
- The sample mean is in the interval with probability 0.95.
- 95\% of all sample means are from 112 to 128.
! The interval is about the population mean.
?? In question 7, what are the sample mean and the margin of error?
= 120 and 8
- 120 and 16
- 128 and 16
- 112 and 8
! center, and half of the width 16
@@
t,p=ttest(31.8,6,36,30,'!=')
@@
?? A test of $H_0\colon\mu=30$ against $H_a\colon\mu\ne 30$ has $\xb=31.8$, $s=6$, and $n=36$. What are $t$ and the $p$-value?
= <<t|2>> and <<p|3>>
- <<t|2>> and <<p/2|3>>
- 0.30 and <<2*tcdf(.3,INF,35)|3>>
- <<t|2>> and <<1-p|3>>
! $df=35$, two tails
?? What is the decision for question 9 at $\alpha=0.05$?
= Fail to reject $H_0$, because $<<p|3>>>0.05$.
- Reject $H_0$, because $<<t|2>>>0.05$.
- Accept $H_0$, because $<<p|3>>>0.05$.
- Reject $H_0$, because $31.8>30$.
! We never accept $H_0$.
?? A histogram of 14 values shows one clear outlier. What does this mean for a one-sample $t$-test?
= The sample data condition is not met.
- The 10\% condition is not met.
- The test can be used, because $n>10$.
- A one-sample $z$-test should be used for the mean.
! $n<30$ with an outlier
?? A runner's club measures the time of each of 20 members with old shoes and with new shoes. Which method tests for a mean difference?
= one-sample $t$-test for a mean difference with $df=19$
- two-sample $t$-test with $df=38$
- one-sample $t$-test for a mean difference with $df=39$
- two-sample $z$-test for a difference of proportions
! 20 pairs
@@
u=ttest(-1.2,2.5,25,0,'<')
@@
?? For 25 pairs, $\xb_d=-1.2$ and $s_d=2.5$. What is the $p$-value for $H_a\colon\mu_d<0$?
= <<u[1]|3>>
- <<2*u[1]|3>>
- <<1-u[1]|3>>
- <<tcdf(-INF,-.48,24)|3>>
! $t=\frac{-1.2}{0.5}=-2.40$, $df=24$
?? Which is a reason to use matched pairs?
= to remove the variation from unit to unit
- to make the sample a random sample
- to have more degrees of freedom
- to avoid checking conditions
! Each unit is compared with its own partner.
@@
w=ttest2(48,10,50,44,9,45,'>')
@@
?? $\xb_1=48$, $s_1=10$, $n_1=50$; $\xb_2=44$, $s_2=9$, $n_2=45$. What is $t$ for $H_0\colon\mu_1=\mu_2$?
= <<w[0]|2>>
- <<4/(10/sqrt(50)+9/sqrt(45))|2>>
- <<4/19|2>>
- <<4/3.8|2>>
! $\sqrt{\frac{100}{50}+\frac{81}{45}}=\sqrt{3.8}$
?? A calculator gives $df$ for the two-sample test in question 15. Which value is possible?
= <<wdf(10,50,9,45)|1>>
- 38.0
- 95.0
- 30.5
! from 44 to 93
?? A 95\% interval for $\mu_1-\mu_2$ is $(1.2,\ 6.4)$. Which statement is correct?
= A two-sided test at $\alpha=0.05$ would reject $H_0\colon\mu_1=\mu_2$.
- A two-sided test at $\alpha=0.05$ would fail to reject $H_0\colon\mu_1=\mu_2$.
- $\mu_2$ is larger than $\mu_1$.
- The sample means are equal.
! 0 is not in the interval.
?? 90 volunteers are assigned at random to two diets. The $p$-value for a difference in the mean loss of weight is 0.01. Which conclusion is best at $\alpha=0.05$?
= There is convincing evidence that the diets cause different mean losses for people like these.
- There is convincing evidence that the diets cause different mean losses for all adults.
- There is evidence of an association, but not of a cause.
- There is not convincing evidence of a difference.
! random assignment, but volunteers
?? A company takes a random sample of phones of each of two models to estimate how much longer one model lasts. Which method fits?
= two-sample $t$-interval for a difference of means
- two-sample $t$-test for a difference of means
- one-sample $t$-interval for a mean difference
- two-sample $z$-interval for a difference of proportions
! ``Estimate how much'', two independent samples, numerical
?? Which change raises the power of a $t$-test?
= a larger sample
- a smaller $\alpha$
- a larger standard deviation
- a true mean closer to $\mu_0$
! A larger sample gives a smaller standard error.
\end{practice}
\textbf{Written questions.} Show your work and write in full sentences.
@@
D=[212,205,218,209,214,221,207,216,210,213,219,208];m,s=mean(D),sd(D);tt,pp=ttest(m,s,12,209,'>');L,U=tint(m,s,12,.95)
a=(14.2,3.6,40,12.1,3.9,40);ta,pa=ttest2(*a,'>');da=wdf(3.6,40,3.9,40)
@@
\begin{practice}[1]
\pr{A machine should make candles that burn for a mean of 209 minutes. A worker thinks that the mean is now more than this. A random sample of 12 of the thousands of candles made this week burns for these times, in minutes: <<lst(D)>>.
(a)~Make a dotplot, and say what it shows about the sample data condition. (2~points)
(b)~Is there convincing statistical evidence at $\alpha=0.05$ that the mean time is more than 209 minutes? (6~points)
(c)~Say which type of error is possible after your decision, and describe it in context. (2~points)}{(a) The dots go from 205 to 221 and are about evenly spread, with no strong skewness and no outliers. So the condition is met although $12<30$. (b) One-sample $t$-test; $\mu=$ the mean time of all candles made this week; $H_0\colon\mu=209$, $H_a\colon\mu>209$. Random sample; 12 is less than 10\% of thousands; sample data condition from (a). $\xb\approx <<m|2>>$, $s\approx <<s|3>>$, $t\approx <<tt|2>>$, $df=11$, $p$-value $\approx <<pp|3>>$. $<<pp|3>>\le 0.05$, so reject $H_0$. There is convincing statistical evidence that the mean time of all candles made this week is more than 209 minutes. (c) A Type I error: we say that the mean is more than 209 minutes, but it is really 209 minutes. \textbf{Scoring:} (a) 1 correct dotplot with a scale; 1 comment on skewness and outliers. (b) 1 names the test; 1 hypotheses with $\mu$ defined; 1 random and 10\%; 1 $t$, $df$, $p$-value; 1 decision with $\alpha$; 1 conclusion in context. (c) 1 Type I; 1 description in context.}
\pr{Eighty volunteers who sleep badly are assigned at random: 40 read a paper book before bed, and 40 use a phone before bed. The table shows the time that they need to fall asleep, in minutes. \par\smallskip{\centering<<tab(['Phone','Book'],['$n$','Mean','SD'],[['40','14.2','3.6'],['40','12.1','3.9']],total=False)>>\par}\smallskip
(a)~Why was random assignment used? (2~points)
(b)~Is there convincing statistical evidence at $\alpha=0.05$ that the mean time is greater with a phone? (6~points)
(c)~To which people can the result be applied? Explain. (2~points)}{(a) To make two groups that are about the same in other ways, such as age and health, so that a difference in the results can be caused by the phone or the book. (b) Two-sample $t$-test; $\mu_P$, $\mu_B=$ the mean times to fall asleep for people like these with a phone and with a book; $H_0\colon\mu_P=\mu_B$, $H_a\colon\mu_P>\mu_B$. Random assignment (no 10\% condition); $40\ge 30$ in each group. $t\approx <<ta|2>>$, $df\approx <<da|1>>$, $p$-value $\approx <<pa|3>>$. $<<pa|3>>\le 0.05$, so reject $H_0$. There is convincing statistical evidence that the mean time to fall asleep is greater with a phone for people like these. (c) To people like these volunteers who sleep badly. They were not chosen at random from all people. \textbf{Scoring:} (a) 1 similar groups; 1 cause of the difference. (b) 1 names the test; 1 hypotheses with parameters; 1 conditions; 1 $t$, $df$, $p$-value; 1 decision with $\alpha$; 1 conclusion in context. (c) 1 people like the volunteers; 1 reason: no random selection.}
\end{practice}
