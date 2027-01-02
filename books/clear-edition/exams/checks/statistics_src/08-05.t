\input{exams/statistics/stat}
\topic{8.5}{Confidence Interval for a Difference of Means}

\begin{definitions}
\defn{Standard error of $\xb_1-\xb_2$}{$SE=\sqrt{\dfrac{s_1^2}{n_1}+\dfrac{s_2^2}{n_2}}$}{}
\defn{Two-sample $t$-interval}{$(\xb_1-\xb_2)\pm t^*\sqrt{\dfrac{s_1^2}{n_1}+\dfrac{s_2^2}{n_2}}$}{}
\defn{Degrees of freedom}{A calculator finds $df$, and it is often not a whole number. It is between the smaller of $n_1-1$ and $n_2-1$, and $n_1+n_2-2$.}{}
\end{definitions}

\key{Two \textbf{independent} groups: use a two-sample method. Check the sample data condition for \textbf{each} group. If 0 is not in the interval, there is convincing evidence of a difference.}

\plan{two-sample $t$-interval for a difference between population means; define $\mu_1$ and $\mu_2$}{\textbf{Random}: independent random samples or random assignment. \textbf{10\%}: each sample (not for an experiment). \textbf{Sample data}: each group is normal, or has $n\ge 30$, or shows no strong skewness and no outliers}{$(\xb_1-\xb_2)\pm t^*SE$ with $df$ from a calculator}{We are C\% confident that the interval from \_\_ to \_\_ captures the true difference in means (1 minus 2).}

@@
n1,x1,s1,n2,x2,s2=40,31.5,8.2,35,27.1,6.9
SE=sqrt(s1**2/n1+s2**2/n2);df=wdf(s1,n1,s2,n2);T=ts(.95,df);a,b=tint2(x1,s1,n1,x2,s2,n2,.95)
@@
\skill{Each step alone}
\ext{Random samples of adults in two large towns give the time to travel to work (minutes). Town 1: $n=40$, $\xb=31.5$, $s=8.2$. Town 2: $n=35$, $\xb=27.1$, $s=6.9$. Name the method and check the conditions.}{
Two-sample $t$-interval for $\mu_1-\mu_2$, the difference in the mean travel times of all adults who work in Town 1 and in Town 2 & Two independent samples, means\\
Independent random samples; 40 and 35 are less than 10\% of each large town; $40\ge 30$ and $35\ge 30$ & Check each sample.}
\ext{Find the standard error.}{
$\sqrt{\frac{8.2^2}{40}+\frac{6.9^2}{35}}\approx <<SE|3>>$ & Square each $s$, divide by its $n$, add, then take the root.}
\ext{A calculator gives $df\approx <<df|1>>$. Find $t^*$ for 95\% confidence and the interval.}{
$t^*\approx <<T|3>>$ & \ky{invT(0.975,<<df|1>>)}\\
$(31.5-27.1)\pm <<T|3>>(<<SE|3>>)=4.4\pm <<T*SE|2>>$ & \\
$(<<a|2>>,\ <<b|2>>)$ minutes & }
\ext{You have only a $t$-table. Which $df$ is safe to use for Example 1?}{
The smaller of $40-1$ and $35-1$, which is <<34>> & It gives a slightly larger $t^*$ and a wider interval.}
\ext{Interpret the interval.}{
We are 95\% confident that the interval from <<a|2>> to <<b|2>> minutes captures the true difference in mean travel times (Town 1 minus Town 2). & Level, interval, unit, order, population means}

@@
P=[34,38,31,40,36,35,42,37,33,39];Q=[30,33,28,35,31,27,34,32,29,36];px,ps,qx,qs=mean(P),sd(P),mean(Q),sd(Q);d2=wdf(ps,10,qs,10);A1,B1=tint2(px,ps,10,qx,qs,10,.90);SE2=sqrt(ps**2/10+qs**2/10)
@@
\skill{A full answer with data}
\extfig{Twenty tomato plants are assigned at random to new or usual plant food, 10 each. Heights (cm). New: <<lst(P)>>. Usual: <<lst(Q)>>. Make a 90\% interval for the difference in mean heights.}{
$n<30$ in each group: draw two graphs. & Say what each graph shows.\\
The plants are not paired. & Two-sample method}{<<box([('New',P),('Usual',Q)],26,44,4,'Height (cm)',w=4.6)>>}
\four{Two-sample $t$-interval for $\mu_N-\mu_U$, the difference in mean heights of plants like these with new and with usual food.}{Random: the plants were assigned at random. 10\%: not needed for an experiment. Sample data: each group has 10 plants, but the boxplots show no strong skewness and no outliers.}{$\xb_N=<<px|1>>$, $s_N\approx <<ps|2>>$, $\xb_U=<<qx|1>>$, $s_U\approx <<qs|2>>$, $df\approx <<d2|1>>$. \; $5.0\pm <<ts(.9,d2)|3>>(<<SE2|3>>)$, or $(<<A1|2>>,\ <<B1|2>>)$.}{We are 90\% confident that the interval from <<A1|2>> to <<B1|2>> cm captures the true difference in mean heights (new minus usual) for plants like these.}
\scoring{4}{\pt{1}{names the interval and defines the parameter with the order}\pt{1}{checks random assignment and gives a graph and a comment for each group}\pt{1}{correct interval with $df$}\pt{1}{interprets with level, unit, order, and means}}

\skill{Use the interval}
\ext{Does Example 6 give convincing evidence that the new food makes plants taller on average?}{
Yes. All the values in the interval are positive. & 0 is not a likely difference.\\
We may say that the food caused it, for plants like these. & Random assignment}
\ext{A 95\% interval for $\mu_1-\mu_2$ is $(-3.1,\ 1.4)$. What does it show?}{
There is not convincing evidence of a difference in the means. & 0 is in the interval. This does not prove that the means are equal.}
\ext{An interval for $\mu_1-\mu_2$ is $(2.0,\ 7.0)$. Find the interval for $\mu_2-\mu_1$.}{
$(-7.0,\ -2.0)$ & Change the order: change both signs.}
\ext{How can the margin of error be made smaller?}{
Use larger samples, or use a lower confidence level. & Larger $n_1$ and $n_2$ give a smaller standard error.}

\calc{\ky{STAT}, \ky{TESTS}, \ky{0:2-SampTInt}. Choose \ky{Stats} or \ky{Data}. Type $\xb_1$, $s_1$, $n_1$, $\xb_2$, $s_2$, $n_2$, the level, and \ky{Pooled: No}. The screen shows the interval and $df$. Write $df$ in your answer.}
@@
w=(68.2,9.5,50,61.7,10.4,45);wa,wb=tint2(68.2,9.5,50,61.7,10.4,45,.95)
@@
\world{Coffee farms, Ethiopia}{potted-plant}{Independent random samples: 50 of thousands of plants in the shade have a mean of 68.2 g of coffee cherries ($s=9.5$), and 45 of thousands in the sun have a mean of 61.7 g ($s=10.4$). Find a 95\% interval for the difference.}{Two-sample $t$-interval. Random; less than 10\%; 50 and 45 are at least 30. $df\approx <<wdf(9.5,50,10.4,45)|1>>$. The interval is $(<<wa|2>>,\ <<wb|2>>)$. We are 95\% confident that it captures the true difference in mean mass (shade minus sun), in grams.}
\storynote{In 1947 the British statistician B.~L.~Welch published the way to find $df$ for two groups with different standard deviations. The formula is long, so today technology does the work.}{Doctors report the difference between two mean results with a confidence interval.}

@@
r4=tint2(50,8,40,45,6,40,.95);r7=tint2(12.4,2.1,36,11.9,2.5,36,.90)
@@
\begin{practice}
>> $s_1=6$, $n_1=36$, $s_2=8$, $n_2=64$. Find the standard error of $\xb_1-\xb_2$. || $\sqrt{1+1}\approx <<sqrt(2)|3>>$
>> $n_1=12$ and $n_2=20$. Between which two numbers is $df$? || 11 and 30
>> $\xb_1=50$, $s_1=8$, $n_1=40$; $\xb_2=45$, $s_2=6$, $n_2=40$. Find $SE$. || $\sqrt{1.6+0.9}\approx <<sqrt(2.5)|3>>$
>> In problem 3, use a calculator to find the 95\% interval. || $(<<r4[0]|2>>,\ <<r4[1]|2>>)$, $df\approx <<wdf(8,40,6,40)|1>>$
>> In problem 4, is there convincing evidence of a difference in the means? || Yes. 0 is not in the interval.
>> $\xb_1=12.4$, $s_1=2.1$, $\xb_2=11.9$, $s_2=2.5$, $n_1=n_2=36$. Find the 90\% interval. || $(<<r7[0]|2>>,\ <<r7[1]|2>>)$, $df\approx <<wdf(2.1,36,2.5,36)|1>>$
>> In problem 6, is there convincing evidence of a difference? || No. 0 is in the interval.
>> An interval for $\mu_A-\mu_B$ is $(-9,\ -4)$. Which mean is larger? || $\mu_B$, by about 4 to 9
>> An interval is $(3.2,\ 8.8)$. Find $\xb_1-\xb_2$ and the margin of error. || 6; 2.8
>> $n_1=45$ and $n_2=10$. For which group must you graph the data? || group 2, because $10<30$
>> Eight people test two chairs, and each person uses both. May we use a two-sample $t$-interval? || No. The data are paired. Use the differences.
?? What is the standard error for $s_1=10$, $n_1=25$, $s_2=9$, $n_2=27$?
= <<sqrt(4+3)|2>>
- <<10/5+9/sqrt(27)|2>>
- <<sqrt(19/52)|2>>
- 7.00
! $\sqrt{\frac{100}{25}+\frac{81}{27}}=\sqrt7$
?? Random samples of 40 cats and 40 dogs are weighed. A 95\% interval for $\mu_D-\mu_C$ is $(9.8,\ 14.1)$ kg. Which is the correct interpretation?
= We are 95\% confident that the interval captures the true difference in mean mass (dogs minus cats).
- 95\% of dogs are 9.8 to 14.1 kg heavier than cats.
- There is a 95\% probability that a dog is 9.8 to 14.1 kg heavier than a cat.
- 95\% of samples have a difference from 9.8 to 14.1 kg.
! The parameter is the difference in population means.
?? Which setting needs a two-sample $t$-interval?
= the mean battery life of two brands, from a random sample of each brand
- the mean change in weight of 30 people after a program
- the difference in the proportions of two towns that own a car
- the mean battery life of one brand
! Two independent samples, numerical data
?? Two groups have $n_1=15$ and $n_2=18$. Which $df$ is possible for the two-sample $t$-interval?
= 28.6
- 12.4
- 33
- 35.2
! It is from 14 to 31.
?? A 99\% interval is made from the same data as a 95\% interval that does not include 0. Which is true?
= The 99\% interval may include 0, because it is wider.
- The 99\% interval cannot include 0.
- The 99\% interval is narrower.
- The 99\% interval has a different center.
! A wider interval can reach 0.
?? 60 volunteers are assigned at random to two reading programs, 30 each. Which condition is \emph{not} needed?
= Each group is at most 10\% of its population.
- The groups were made by random assignment.
- Each group is large enough, or has no strong skewness and no outliers.
- The two groups are independent.
! No sampling without replacement from a population
?? In a two-sample setting, the graph of group 1 ($n=12$) shows two far outliers. Group 2 has $n=60$. Is the sample data condition met?
= No, because group 1 is small and has outliers.
- Yes, because $12+60\ge 30$.
- Yes, because group 2 is large.
- No, because the sizes are different.
! Each group must meet the condition.
?? Which change makes a two-sample $t$-interval wider?
= a higher confidence level
- larger samples
- smaller standard deviations
- a smaller difference between the sample means
! $t^*$ gets larger.
@@
e=(24.6,5.1,48,21.9,4.4,52);ea,eb=tint2(24.6,5.1,48,21.9,4.4,52,.95)
@@
>> Independent random samples are taken from the 5,000 adults and the 3,000 teens who use a library. Time per visit (minutes): 48 adults, $\xb=24.6$, $s=5.1$; 52 teens, $\xb=21.9$, $s=4.4$. Make and interpret a 95\% interval for the difference in means. Show the four steps. || \textbf{1.}~Two-sample $t$-interval for $\mu_A-\mu_T$, the difference in mean visit times of all adults and all teens who use the library. \textbf{2.}~Independent random samples; $48\le 500$, $52\le 300$; both are at least 30. \textbf{3.}~$2.7\pm t^*\sqrt{\frac{5.1^2}{48}+\frac{4.4^2}{52}}$, $df\approx <<wdf(5.1,48,4.4,52)|1>>$: $(<<ea|2>>,\ <<eb|2>>)$. \textbf{4.}~We are 95\% confident that the interval from <<ea|2>> to <<eb|2>> minutes captures the true difference in mean visit times (adults minus teens).
\end{practice}
