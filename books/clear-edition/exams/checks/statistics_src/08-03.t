\input{exams/statistics/stat}
\topic{8.3}{Test for a Mean}

\begin{definitions}
\defn{Null hypothesis for a mean}{$H_0\colon \mu=\mu_0$, where $\mu_0$ is the claimed value.}{}
\defn{Test statistic}{$t=\dfrac{\xb-\mu_0}{s/\sqrt n}$ with $df=n-1$. It tells how many standard errors $\xb$ is from $\mu_0$.}{}
\end{definitions}

\key{The four steps are the same as for a proportion. The parameter is $\mu$, the statistic is $t$, and the $p$-value comes from a $t$-distribution. Always write $df$.}

\plan{one-sample $t$-test for a population mean; define $\mu$; write $H_0$ and $H_a$}{\textbf{Random}. \textbf{10\%}: $n\le 0.10N$. \textbf{Sample data}: normal population, or $n\ge 30$, or a graph with no strong skewness and no outliers}{$t$, $df$, and the $p$-value}{Compare with $\alpha$, decide, and write about $H_a$ in context.}

\skill{Write the hypotheses}
\ext{A bottle says that it holds 500 mL. A buyer thinks that the mean is \emph{less}. Write the hypotheses.}{
$H_0\colon \mu=500$, \; $H_a\colon \mu<500$ & The claim; the buyer's idea\\
$\mu=$ the mean amount, in mL, in all bottles of this kind & Define $\mu$ with the unit and ``all''.}
\ext{What is wrong with $H_0\colon \xb=500$?}{
A hypothesis is about the population mean $\mu$, not the sample mean $\xb$. & We know $\xb$ from the data.}

\skill{The statistic and the p-value}
@@
t,p=ttest(496.8,7.5,30,500,'<')
@@
\extfig{In a random sample of 30 bottles, $\xb=496.8$ mL and $s=7.5$ mL. Find $t$ and the $p$-value for Example 1.}{
$t=\frac{496.8-500}{7.5/\sqrt{30}}\approx <<t|2>>$ & \\
$df=30-1=<<29>>$ & \\
$P(t\le <<t|2>>)\approx <<p|3>>$ & $H_a$ has $<$: left area}{<<norm(0,1,((-4,t),),'$t$, $df=29$',[-2.34,0,2],w=5,h=1.6,df=29,dec='2z')>>}
\ext{Use the $t$-table for $df=29$: areas 0.025 and 0.01 have the values <<invt(.975,29)|3>> and <<invt(.99,29)|3>>. What does the table say about the $p$-value in Example 3?}{
$<<invt(.975,29)|3>> < <<-t|2>> < <<invt(.99,29)|3>>$ & Use 2.34, because the curve is symmetric.\\
The $p$-value is between 0.01 and 0.025. & A table gives only a range. A calculator gives <<p|3>>.}
\ext{Interpret the $p$-value of <<p|3>>.}{
If the true mean of all the bottles is 500 mL, the probability of a sample mean of 496.8 mL or less in a random sample of 30 is about <<p|3>>. & If $H_0$ is true; statistic; direction}
\ext{$t=1.9$ with $df=14$. Find the $p$-value for (a)~$H_a\colon\mu>\mu_0$; (b)~$H_a\colon\mu\ne\mu_0$.}{
(a) <<tcdf(1.9,INF,14)|4>> & Right area\\
(b) $2(<<tcdf(1.9,INF,14)|4>>)=<<2*round(tcdf(1.9,INF,14),4)|4>>$ & Both tails}

\skill{A full answer with data}
@@
D=[21,25,23,28,26,22,27,24,29,25,30,26];xb,s=mean(D),sd(D);T,P=ttest(xb,s,12,23.5,'!=')
@@
\extfig{Last year the mean age of new cyclists in a large club was 23.5 years. A random sample of 12 of this year's new members has the ages <<lst(D)>>. Is there convincing evidence at $\alpha=0.05$ that the mean has changed?}{
``Changed'': two-sided & \\
$n<30$: draw a graph. & About symmetric, no outliers}{<<dot(D,20,32,2,'Age (years)',w=4.6)>>}
\four{One-sample $t$-test for $\mu$, the mean age of all new members this year. $H_0\colon\mu=23.5$; $H_a\colon\mu\ne 23.5$.}{Random: a random sample of 12 new members. 10\%: 12 is less than 10\% of the new members of a large club. Sample data: $n<30$, but the dotplot shows no strong skewness and no outliers.}{$\xb=<<xb|1>>$, $s\approx <<s|3>>$. \; $t=\dfrac{<<xb|1>>-23.5}{<<s|3>>/\sqrt{12}}\approx <<T|2>>$, \; $df=11$, \; $p$-value $\approx <<P|3>>$.}{Because $<<P|3>>\le 0.05$, we reject $H_0$. There is convincing statistical evidence that the mean age of all new members this year is different from 23.5 years.}
\scoring{6}{\pt{1}{names the test}\pt{1}{correct hypotheses with $\mu$ defined}\pt{1}{checks the conditions, with a graph and a comment}\pt{1}{correct $t$, $df$, and $p$-value}\pt{1}{compares with $\alpha$ and decides}\pt{1}{concludes about $H_a$ in context}}

\skill{Test and interval}
@@
a,b=tint(xb,s,12,.95)
@@
\ext{A 95\% interval for the mean age in Example 7 is $(<<a|2>>,\ <<b|2>>)$. Does it agree with the test?}{
Yes. 23.5 is not in the interval. & A two-sided test at $\alpha=0.05$ and a 95\% $t$-interval always give the same decision.}
\ext{A test of $H_0\colon\mu=8$ against $H_a\colon\mu\ne 8$ has $p$-value 0.20. Is 8 in the 95\% interval?}{
Yes & $0.20>0.05$, so 8 is a likely value.}
\ext{Two samples have the same $\xb$ and the same $n$. Sample A has $s=4$ and sample B has $s=9$. Which gives the smaller $p$-value?}{
Sample A & A smaller $s$ gives a smaller standard error, so $t$ is farther from 0.}

\calc{\ky{STAT}, \ky{TESTS}, \ky{2:T-Test}. Choose \ky{Stats} and type $\mu_0=500$, $\xb=496.8$, $s=7.5$, $n=30$, \ky{<}$\mu_0$, \ky{Calculate}. For a list, choose \ky{Data}. For the area only: \ky{tcdf(-1E99,-2.34,29)}.}
@@
tw,pw=ttest(11.6,3.1,45,10.5,'>')
@@
\world{Air quality, Chile}{cityscape}{A city wants the mean level of dust in the air to be 10.5 units or less. On a random sample of 45 of the last 1,000 days, the mean was 11.6 with standard deviation 3.1. Test at $\alpha=0.05$ whether the mean is more than 10.5.}{One-sample $t$-test, $H_0\colon\mu=10.5$, $H_a\colon\mu>10.5$. Random; $45\le 100$; $45\ge 30$. $t\approx <<tw|2>>$, $df=44$, $p$-value $\approx <<pw|3>>$. Reject $H_0$: there is convincing statistical evidence that the mean dust level for these 1,000 days is more than 10.5 units.}
\storynote{Ronald Fisher and William Gosset wrote letters to each other for years. Fisher proved Gosset's result about $t$ and showed that it can be used for many other problems.}{Food companies test the mean weight of small samples of their packages each day.}

\begin{practice}
>> $\xb=52$, $\mu_0=50$, $s=6$, $n=36$. Find $t$ and $df$. || <<2>>; 35
>> $\xb=17.5$, $\mu_0=19$, $s=3$, $n=16$. Find $t$ and $df$. || $-2$; 15
>> In problem 1, find the $p$-value for $H_a\colon\mu>50$. || <<tcdf(2,INF,35)|3>>
>> In problem 2, find the $p$-value for $H_a\colon\mu\ne 19$. || <<2*tcdf(2,INF,15)|3>>
>> $t=-1.1$, $df=20$, $H_a\colon\mu<\mu_0$. Find the $p$-value. || <<tcdf(-INF,-1.1,20)|3>>
>> $t=2.6$, $df=9$, $H_a\colon\mu>\mu_0$, $\alpha=0.01$. Give the decision. || $p$-value <<tcdf(2.6,INF,9)|3>>; fail to reject $H_0$
>> Write the hypotheses: ``Is the mean time to fix a car more than the 3 hours that the shop promises?'' || $H_0\colon\mu=3$, $H_a\colon\mu>3$, where $\mu$ is the mean time, in hours, for all cars that the shop fixes
>> $n=9$ and the data have no strong skewness and no outliers. Is the sample data condition met? || yes
>> A 99\% interval for $\mu$ is $(61,\ 67)$. Test $H_0\colon\mu=60$ against $\mu\ne 60$ at $\alpha=0.01$. || Reject $H_0$. 60 is not in the interval.
>> $df=24$ and $t=2.0$. The table has <<invt(.95,24)|3>> for area 0.05 and <<invt(.975,24)|3>> for 0.025. Give a range for the $p$-value of $H_a\colon\mu>\mu_0$. || between 0.025 and 0.05
>> A test for a mean gives $p$-value 0.35. May we say that $\mu=\mu_0$? || No. There is not convincing evidence that $\mu$ is different, but this does not prove that they are equal.
@@
q12=ttest(84,10,25,80,'>')
@@
?? A test of $H_0\colon\mu=80$ against $H_a\colon\mu>80$ has $\xb=84$, $s=10$, and $n=25$. What are $t$ and the $p$-value?
= <<q12[0]|2>> and <<q12[1]|3>>
- <<q12[0]|2>> and <<2*q12[1]|3>>
- 0.40 and <<tcdf(.4,INF,24)|3>>
- $-2.00$ and <<1-q12[1]|3>>
! $t=\frac{4}{10/5}$ with $df=24$
?? The mean time to answer an email was 6 hours. A new plan should \emph{lower} it. Which hypotheses are right?
= $H_0\colon\mu=6$; $H_a\colon\mu<6$
- $H_0\colon\mu=6$; $H_a\colon\mu>6$
- $H_0\colon\mu<6$; $H_a\colon\mu=6$
- $H_0\colon\xb=6$; $H_a\colon\xb<6$
! Lower means less than.
?? A random sample of 14 values has a strong skew to the right. Which condition of the $t$-test is not met?
= the sample data condition
- the randomization condition
- the 10\% condition
- the condition that $\sigma$ is known
! $n<30$ with strong skewness
?? A test of $H_0\colon\mu=15$ against $H_a\colon\mu\ne 15$ has $p$-value 0.012. Which is true about the 95\% interval for $\mu$?
= It does not include 15.
- It includes 15.
- Its center is 15.
- Its width is 0.012.
! $0.012\le 0.05$: 15 is not a likely value.
?? A $p$-value of 0.08 is found for $H_a\colon\mu>40$. Which conclusion is right at $\alpha=0.05$?
= There is not convincing statistical evidence that the true mean is greater than 40.
- There is convincing statistical evidence that the true mean is 40.
- There is convincing statistical evidence that the true mean is greater than 40.
- The true mean is 40 with probability 0.08.
! $0.08>0.05$
?? With the same $\xb$, $s$, and $\mu_0$, the sample size is made 4 times as large. What happens to $t$?
= It is 2 times as far from 0.
- It is 4 times as far from 0.
- It is half as far from 0.
- It does not change.
! $\sqrt n$ is 2 times as large.
?? For $df=12$ and a two-sided test, $t=2.5$. What is the $p$-value?
= <<2*tcdf(2.5,INF,12)|3>>
- <<tcdf(2.5,INF,12)|3>>
- <<2*(1-Phi(2.5))|3>>
- <<1-tcdf(2.5,INF,12)|3>>
! Double the right area.
?? $H_0\colon\mu=30$ is rejected, but the true mean is 30. What is this?
= a Type I error
- a Type II error
- the power of the test
- a correct decision
! $H_0$ is true but is rejected.
@@
L=ttest(27.3,5.8,40,29,'<')
@@
>> A bus company says that a trip takes 29 minutes on average. A rider thinks that the mean is less. In a random sample of 40 of the 3,000 trips in a month, the mean is 27.3 minutes and the standard deviation is 5.8 minutes. Is there convincing statistical evidence at $\alpha=0.05$? Show the four steps. || \textbf{1.}~One-sample $t$-test; $\mu=$ the mean time of all trips in the month; $H_0\colon\mu=29$, $H_a\colon\mu<29$. \textbf{2.}~Random sample; $40\le 300$; $40\ge 30$. \textbf{3.}~$t\approx <<L[0]|2>>$, $df=39$, $p$-value $\approx <<L[1]|3>>$. \textbf{4.}~$<<L[1]|3>>\le 0.05$, so reject $H_0$. There is convincing statistical evidence that the mean time of all trips in the month is less than 29 minutes.
\end{practice}
