\input{exams/statistics/stat}
\topic{8.6}{Test for a Difference of Means}

\begin{definitions}
\defn{Hypotheses}{$H_0\colon\mu_1=\mu_2$ (or $\mu_1-\mu_2=0$); $H_a$ has $<$, $>$, or $\ne$.}{}
\defn{Test statistic}{$t=\dfrac{(\xb_1-\xb_2)-0}{\sqrt{\frac{s_1^2}{n_1}+\frac{s_2^2}{n_2}}}$ with $df$ from a calculator}{}
\end{definitions}

\key{Two independent groups and a numerical variable: \textbf{two-sample $t$-test}. If each value in one group has a partner in the other group, use the matched pairs test in place of this one.}

\plan{two-sample $t$-test for a difference between population means; define $\mu_1$ and $\mu_2$; write $H_0$ and $H_a$}{\textbf{Random}: independent random samples or random assignment. \textbf{10\%}: each sample (not for an experiment). \textbf{Sample data}: check each group}{$t$, $df$, and the $p$-value}{Compare with $\alpha$, decide, and write about $H_a$ in context.}

@@
a=(78.4,9.1,32,73.2,10.3,32);t,p=ttest2(*a,'>');df=wdf(9.1,32,10.3,32);SE=sqrt(9.1**2/32+10.3**2/32)
@@
\skill{Each step alone}
\ext{A school wants to know if short quizzes \emph{raise} the mean score. It assigns 64 volunteers at random: 32 take quizzes and 32 do not. Write the hypotheses.}{
$H_0\colon\mu_Q=\mu_N$, \; $H_a\colon\mu_Q>\mu_N$ & ``Raise'' means greater.\\
$\mu_Q$, $\mu_N=$ the mean scores of students like these with and without quizzes & Define both.}
\ext{Check the conditions.}{
Random assignment to two groups & 10\% is not needed for an experiment.\\
$32\ge 30$ in each group & Both groups}
\ext{Quizzes: $\xb=78.4$, $s=9.1$. No quizzes: $\xb=73.2$, $s=10.3$. Find $t$.}{
$SE=\sqrt{\frac{9.1^2}{32}+\frac{10.3^2}{32}}\approx <<SE|3>>$ & \\
$t=\frac{78.4-73.2}{<<SE|3>>}\approx <<t|2>>$ & Difference divided by standard error}
\extfig{A calculator gives $df\approx <<df|1>>$. Find the $p$-value.}{
$P(t\ge <<t|2>>)\approx <<p|3>>$ & $H_a$ has $>$: right area}{<<norm(0,1,((t,4),),'$t$',[-2,0,2.14],w=5,h=1.6,df=61,dec='2z')>>}
\ext{Conclude at $\alpha=0.05$.}{
$<<p|3>>\le 0.05$: reject $H_0$. & \\
There is convincing statistical evidence that short quizzes raise the mean score for students like these. & Random assignment: we may say that the quizzes are the cause.}

\skill{A full answer with data}
@@
U=[12.1,13.4,11.8,12.9,13.0,12.4,13.8,12.6];V=[11.9,12.8,12.2,11.5,12.7,13.1,11.6,12.0,12.4]
ux,us,vx,vs=mean(U),sd(U),mean(V),sd(V);T,P=ttest2(ux,us,8,vx,vs,9,'!=');D=wdf(us,8,vs,9)
@@
\extfig{Random samples of phones of two models are charged and used until they stop. Hours. Model A: <<lst(U)>>. Model B: <<lst(V)>>. Do the mean times differ? Use $\alpha=0.05$.}{
Two independent samples & Different numbers of phones: they cannot be pairs.\\
$n<30$: graph each sample. & }{<<box([('A',U),('B',V)],11,14,1,'Time (hours)',w=4.6)>>}
\four{Two-sample $t$-test; $\mu_A$ and $\mu_B$ are the mean times of all phones of model A and of model B. $H_0\colon\mu_A=\mu_B$; $H_a\colon\mu_A\ne\mu_B$.}{Random: independent random samples. 10\%: 8 and 9 are less than 10\% of all phones of each model. Sample data: both samples are small, but the boxplots show no strong skewness and no outliers.}{$\xb_A=<<ux|2>>$, $s_A\approx <<us|3>>$, $\xb_B\approx <<vx|2>>$, $s_B\approx <<vs|3>>$. \; $t=\dfrac{<<ux|2>>-<<vx|2>>}{\sqrt{\frac{<<us|3>>^2}{8}+\frac{<<vs|3>>^2}{9}}}\approx <<T|2>>$, \; $df\approx <<D|1>>$, \; $p$-value $\approx <<P|3>>$.}{Because $<<P|3>> > 0.05$, we fail to reject $H_0$. There is not convincing statistical evidence that the mean times of all phones of the two models differ.}
\scoring{6}{\pt{1}{names the test}\pt{1}{correct hypotheses with $\mu_A$ and $\mu_B$ defined}\pt{1}{checks the conditions, with a graph and a comment for \textbf{each} sample}\pt{1}{correct $t$, $df$, and $p$-value}\pt{1}{compares and decides}\pt{1}{concludes about $H_a$ in context, and does not say that the means are equal}}

\skill{Read the result}
\ext{Interpret the $p$-value in Example 6.}{
If the true mean times of the two models are equal, the probability of a difference in sample means at least as large as <<ux-vx|2>> hour, in either direction, is about <<P|3>>. & If $H_0$ is true; statistic; both directions}
\ext{Which error is possible in Example 6?}{
A Type II error & $H_0$ was not rejected. There may be a real difference that the small samples did not show.}
\ext{How could the company raise the power of the test?}{
Test more phones of each model. & Larger samples give a smaller standard error.}
\ext{A student writes: ``$p>0.05$, so the mean times are the same.'' Correct it.}{
There is not convincing evidence that the mean times differ. & Never accept $H_0$.}

\calc{\ky{STAT}, \ky{TESTS}, \ky{4:2-SampTTest}. Choose \ky{Stats}: 78.4, 9.1, 32, 73.2, 10.3, 32, then \ky{>}$\mu_2$, \ky{Pooled: No}, \ky{Calculate}. The screen shows $t$, $p$, and $df$. For two lists, choose \ky{Data} with \ky{L1} and \ky{L2}.}
@@
w=(4.8,1.3,40,5.5,1.6,40);wt,wp=ttest2(*w,'<')
@@
\world{Solar lamps, India}{light-bulb}{Independent random samples of 40 lamps of a new design and 40 of an old design, from thousands of each, are charged in the sun. Mean time to charge: 4.8 hours ($s=1.3$) for the new and 5.5 hours ($s=1.6$) for the old. Test at $\alpha=0.05$ if the new mean is less.}{Two-sample $t$-test, $H_0\colon\mu_N=\mu_O$, $H_a\colon\mu_N<\mu_O$. Random; less than 10\%; $40\ge 30$ in each. $t\approx <<wt|2>>$, $df\approx <<wdf(1.3,40,1.6,40)|1>>$, $p$-value $\approx <<wp|3>>$. Reject $H_0$: there is convincing statistical evidence that the mean time to charge is less for all lamps of the new design.}
\storynote{Ronald Fisher's book of 1925, \emph{Statistical Methods for Research Workers}, showed scientists in many fields how to use the $t$-test. It had tables, so that a reader could find a $p$-value without long calculations.}{Websites test two versions of a page and compare the mean time that visitors stay.}

@@
z1=ttest2(22,5,50,20,5,50,'>');z4=ttest2(101,12,36,107,15,36,'!=')
@@
\begin{practice}
>> $\xb_1=22$, $\xb_2=20$, $s_1=s_2=5$, $n_1=n_2=50$. Find $SE$ and $t$. || 1; <<z1[0]|1>>
>> In problem 1, find the $p$-value for $H_a\colon\mu_1>\mu_2$ ($df=98$). || <<z1[1]|3>>
>> $\xb_1=101$, $s_1=12$, $\xb_2=107$, $s_2=15$, $n_1=n_2=36$. Find $t$. || $<<z4[0]|2>>$
>> In problem 3, find the $p$-value for $H_a\colon\mu_1\ne\mu_2$ ($df\approx <<wdf(12,36,15,36)|1>>$). || <<z4[1]|3>>
>> $t=1.5$ and $df=40$. Find the $p$-value for a two-sided test. || <<2*tcdf(1.5,INF,40)|3>>
>> The $p$-value is 0.03. Give the decision at $\alpha=0.05$ and at $\alpha=0.01$. || reject $H_0$; fail to reject $H_0$
>> Write the hypotheses: ``Do people in City A walk more steps per day, on average, than people in City B?'' || $H_0\colon\mu_A=\mu_B$, $H_a\colon\mu_A>\mu_B$, where $\mu_A$ and $\mu_B$ are the mean numbers of steps per day of all people in each city
>> Samples of 14 and 40 are used. What must you check for the sample of 14? || a graph with no strong skewness and no outliers
>> A 95\% interval for $\mu_1-\mu_2$ is $(-0.4,\ 5.2)$. Give the decision of a two-sided test at $\alpha=0.05$. || Fail to reject $H_0$. 0 is in the interval.
>> 25 students each solve a puzzle in a quiet room and in a loud room. Which test? || one-sample $t$-test for a mean difference (matched pairs)
>> Two random samples show a difference in mean height of trees near a road and far from it. Can we say that the road is the cause? || No. The trees were not assigned at random.
@@
m=ttest2(15.2,3,36,13.7,4,36,'>')
@@
?? $\xb_1=15.2$, $s_1=3$, $\xb_2=13.7$, $s_2=4$, and $n_1=n_2=36$. What is $t$?
= <<m[0]|2>>
- <<1.5/(7/6)|2>>
- <<1.5/sqrt(7/36)|2>>
- <<1.5/5|2>>
! $\frac{1.5}{\sqrt{9/36+16/36}}$
?? A farmer assigns 20 fields at random to two kinds of seed and compares the mean harvest. Which method fits?
= two-sample $t$-test for a difference of means
- one-sample $t$-test for a mean difference
- two-sample $z$-test for a difference of proportions
- chi-square test for independence
! Two independent groups, a numerical response
?? A test of $H_a\colon\mu_1\ne\mu_2$ gives $p$-value 0.002. Which conclusion is right at $\alpha=0.01$?
= There is convincing statistical evidence that the population means differ.
- There is convincing statistical evidence that the sample means differ.
- There is not convincing statistical evidence that the population means differ.
- The population means differ by 0.002.
! $0.002\le 0.01$; hypotheses are about populations.
?? Which gives the \emph{largest} $t$, if $\xb_1-\xb_2=5$ in each case?
= $s_1=s_2=4$, $n_1=n_2=50$
- $s_1=s_2=4$, $n_1=n_2=20$
- $s_1=s_2=9$, $n_1=n_2=50$
- $s_1=s_2=9$, $n_1=n_2=20$
! Small standard deviations and large samples give a small standard error.
?? In a two-sample $t$-test, $t=-2.2$ and the $p$-value for $H_a\colon\mu_1<\mu_2$ is 0.016. What is the $p$-value for $H_a\colon\mu_1\ne\mu_2$?
= 0.032
- 0.008
- 0.016
- 0.984
! Double the one-tail area.
?? 70 volunteers were assigned at random to two diets, and the mean weight loss was significantly greater for diet 1. Which statement is right?
= Diet 1 causes a greater mean loss for people like the volunteers.
- Diet 1 causes a greater mean loss for all people.
- Diet 1 causes a greater loss for each volunteer.
- We cannot say anything about cause.
! Random assignment, no random sample
?? Which null hypothesis is right for a two-sample $t$-test?
= $\mu_1-\mu_2=0$
- $\xb_1-\xb_2=0$
- $\mu_1-\mu_2>0$
- $p_1-p_2=0$
! Population means, no difference
?? Two samples are small, and both boxplots show an outlier far from the other values. What is the best comment?
= The sample data condition is not met, so the $p$-value may be wrong.
- The condition is met, because both samples have the same shape.
- The outliers must be removed, and then the test is always correct.
- The condition is met if $n_1+n_2\ge 30$.
! Check each small sample for outliers.
@@
g=(6.9,1.8,42,7.8,2.1,38);gt,gp=ttest2(*g,'!=')
@@
>> Independent random samples of students from two large universities report the hours of sleep in one night. University 1: 42 students, $\xb=6.9$, $s=1.8$. University 2: 38 students, $\xb=7.8$, $s=2.1$. Is there convincing statistical evidence at $\alpha=0.05$ of a difference in the mean hours? Show the four steps. || \textbf{1.}~Two-sample $t$-test; $\mu_1$, $\mu_2=$ the mean hours of sleep for all students at each university that night; $H_0\colon\mu_1=\mu_2$, $H_a\colon\mu_1\ne\mu_2$. \textbf{2.}~Independent random samples; 42 and 38 are less than 10\% of the students at each large university; both are at least 30. \textbf{3.}~$t\approx <<gt|2>>$, $df\approx <<wdf(1.8,42,2.1,38)|1>>$, $p$-value $\approx <<gp|3>>$. \textbf{4.}~$<<gp|3>>\le 0.05$, so reject $H_0$. There is convincing statistical evidence of a difference in the mean hours of sleep of all students at the two universities.
\end{practice}
