\input{exams/statistics/stat}
\topic{8.4}{Matched Pairs: The Mean Difference}

\begin{definitions}
\defn{Matched pairs data}{Two values that belong together: the same person before and after, or two units that were matched.}{}
\defn{Difference}{One number for each pair, such as after minus before. Always say the order.}{}
\defn{Mean difference $\mu_d$}{The mean of all the differences in the population. We use one-sample $t$ methods on the differences.}{}
\end{definitions}

\key{First subtract in each pair. Then you have \textbf{one} list. $n$ is the number of \textbf{pairs}, and $df=n-1$.}

\skill{Paired or two samples?}
\ext{Twelve runners run once with shoe A and once with shoe B. Paired or two independent samples?}{
Paired & Each runner gives two values that belong together.}
\ext{Twelve runners are given shoe A at random, and 12 other runners get shoe B. Paired or independent?}{
Two independent groups & No value in group A belongs to a value in group B.}
\ext{Researchers compare the ages of the two people in 40 married couples. Paired or independent?}{
Paired & The two people in a couple belong together.}

@@
B=[72,80,68,75,85,78,70,82,77,74];A=[69,75,69,70,80,76,69,76,74,72];d=[x-y for x,y in zip(B,A)];m,s=mean(d),sd(d);n=len(d);t,p=ttest(m,s,n,0,'>');a,b=tint(m,s,n,.95)
def tb(rows):return '{\\footnotesize\\setlength{\\tabcolsep}{4.5pt}\\renewcommand{\\arraystretch}{1.15}\\begin{tabular}{|l|'+'c|'*len(rows[0][1])+'}'+'\\hline '+'\\hline '.join(r[0]+'&'+'&'.join(f'${v}$' for v in r[1])+'\\\\' for r in rows)+'\\hline\\end{tabular}}'
@@
\skill{Find the differences}
\ext{Ten volunteers walk each day for a month. The table shows the resting pulse (beats per minute). Find the differences, before minus after.}{
Subtract for each person: $72-69=3$, $80-75=5$, $68-69=-1$, and so on. & Keep the order, and keep the negative sign.}
\smallskip\noindent\hspace*{1.4em}<<tb([('Person',range(1,11)),('Before',B),('After',A),('Difference',d)])>>\par
\extfig{Find the mean and the standard deviation of the differences, and check the graph.}{
$\xb_d=<<m|1>>$, \; $s_d\approx <<s|3>>$ & Use the row of differences only.\\
$n=10$ pairs & Not 20\\
No strong skewness, no outliers & Graph the \textbf{differences}.}{<<dot(d,-2,8,2,'Before minus after',w=4.6)>>}

\skill{A test for the mean difference}
\ext{Is there convincing evidence at $\alpha=0.05$ that the mean resting pulse goes down for people like these volunteers when they walk for a month?}{
Before minus after is positive when the pulse goes down. & So $H_a\colon\mu_d>0$.}
\four{One-sample $t$-test for a mean difference (matched pairs). $\mu_d=$ the mean difference (before minus after) in resting pulse for all people like these volunteers. $H_0\colon\mu_d=0$; $H_a\colon\mu_d>0$.}{Random: the volunteers are not a random sample, so we treat them as similar to a larger group and limit the conclusion to people like them. Independence: the people are different, and 10 is less than 10\% of such people. Sample data: only 10 pairs, but the dotplot of the differences shows no strong skewness and no outliers.}{$t=\dfrac{<<m|1>>-0}{<<s|3>>/\sqrt{10}}\approx <<t|2>>$, \; $df=9$, \; $p$-value $\approx <<p|4>>$.}{Because $<<p|4>>\le 0.05$, we reject $H_0$. There is convincing statistical evidence that the mean resting pulse is lower after a month of walking than before for people like these volunteers.}
\scoring{6}{\pt{1}{names a one-sample $t$-test for a mean difference, or ``paired''}\pt{1}{correct hypotheses with $\mu_d$ and the order}\pt{1}{checks the conditions with a graph of the differences}\pt{1}{correct $t$, $df$, and $p$-value}\pt{1}{compares and decides}\pt{1}{concludes about the mean difference in context}}
\ext{Does Example 6 prove that walking \emph{causes} the lower pulse?}{
Not alone. There is no control group and no random order. & Something else may have changed during the month, such as the weather or the diet.}

\skill{An interval for the mean difference}
\ext{Find and interpret a 95\% interval for the data in Example 4.}{
$t^*=<<ts(.95,9)|3>>$; \; $<<m|1>>\pm <<ts(.95,9)|3>>\cdot\frac{<<s|3>>}{\sqrt{10}}$ gives $(<<a|2>>,\ <<b|2>>)$ & One-sample $t$-interval for $\mu_d$\\
We are 95\% confident that the interval from <<a|2>> to <<b|2>> captures the true mean difference (before minus after), in beats per minute, for people like these volunteers. & Say the order and the unit.}
\ext{Does the interval show a difference?}{
Yes. 0 is not in the interval, and all the values are positive. & The mean pulse is lower after the month.}

\skill{Why pairs help}
@@
s1,s2=sd(B),sd(A)
@@
\ext{The standard deviations of the two rows are about <<s1|1>> and <<s2|1>>, but $s_d$ is only <<s|1>>. Why?}{
People differ a lot from each other. The differences remove this variation. & Each person is compared with the same person.\\
A smaller standard deviation gives a larger $t$ and more power. & }

\calc{Put before in \ky{L1} and after in \ky{L2}. Move to the top of \ky{L3} and type \ky{L1-L2}, \ky{ENTER}. Then \ky{T-Test} or \ky{TInterval} with \ky{Data}, List: \ky{L3}. Do not use the two-sample test.}
@@
tw,pw=ttest(1.8,4.2,36,0,'!=')
@@
\world{Two thermometers, Finland}{thermometer}{A lab measures 36 random blocks of ice from a large lake with an old and a new thermometer. The mean difference (new minus old) is 1.8 units and $s_d=4.2$. Test at $\alpha=0.05$ whether there is a mean difference.}{Matched pairs: one-sample $t$-test, $H_0\colon\mu_d=0$, $H_a\colon\mu_d\ne 0$. Random; less than 10\%; $36\ge 30$ pairs. $t\approx <<tw|2>>$, $df=35$, $p$-value $\approx <<pw|3>>$. Reject $H_0$: there is convincing statistical evidence of a mean difference between the two thermometers for ice from this lake.}
\storynote{Gosset's paper of 1908 has a famous example with paired data: 10 patients took two different sleep medicines, and the extra hours of sleep were compared for each patient.}{Doctors compare a new and an old test on the same patients to see if the results agree.}

\begin{practice}
>> Twenty homes record power use in June and in July. Paired or independent? || paired
>> A sample of 20 homes in Town A and 20 homes in Town B record power use. Paired or independent? || independent
>> 15 pairs of twins are compared. What are $n$ and $df$? || 15; 14
>> Before: 8, 10, 7. After: 11, 12, 9. Find the differences, after minus before. || 3, 2, 2
>> In problem 4, find $\xb_d$. || <<7/3|2>>
@@
q6=ttest(2.4,6,25,0,'>');q8=tint(2.4,6,25,.95)
@@
>> $\xb_d=2.4$, $s_d=6$, $n=25$ pairs. Find $t$. || <<q6[0]|1>>
>> In problem 6, find the $p$-value for $H_a\colon\mu_d>0$. || <<q6[1]|3>>
>> In problem 6, find a 95\% interval for $\mu_d$. || $(<<q8[0]|2>>,\ <<q8[1]|2>>)$
>> Write $H_0$ for a test of a mean difference. || $H_0\colon\mu_d=0$
>> With after minus before, a diet should lower weight. Is $H_a$ $\mu_d<0$ or $\mu_d>0$? || $\mu_d<0$
>> For a matched pairs test with 9 pairs, what must be graphed? || the 9 differences
?? Thirty students take a test with music and again without music, in a random order. Which method fits?
= one-sample $t$-test for a mean difference
- two-sample $t$-test for a difference of means
- two-sample $z$-test for a difference of proportions
- chi-square test for homogeneity
! Two scores for each student
?? 18 pairs of plants give a mean difference of 1.5 cm with $s_d=3$ cm. What are $t$ and $df$?
= <<1.5/(3/sqrt(18))|2>> and 17
- <<1.5/(3/sqrt(36))|2>> and 35
- 0.50 and 17
- <<1.5/(3/sqrt(18))|2>> and 34
! $\frac{1.5}{3/\sqrt{18}}$; $18-1$
?? Differences are found as ``new minus old''. The new machine should be \emph{faster}, so its times should be shorter. Which $H_a$ is right?
= $\mu_d<0$
- $\mu_d>0$
- $\mu_d\ne 0$
- $\mu_d=0$
! Shorter new times give negative differences.
?? Why is a matched pairs design often better than two independent groups?
= It removes the variation between people, so a difference is easier to find.
- It needs no conditions.
- It uses more degrees of freedom.
- It makes the mean difference larger.
! Less variability gives more power.
?? A 95\% interval for the mean difference (after minus before) in sleep is $(0.3,\ 1.1)$ hours. Which conclusion is right?
= There is convincing evidence that the mean sleep is longer after the program.
- There is convincing evidence that the mean sleep is shorter after the program.
- There is not convincing evidence of a mean difference.
- Each person sleeps from 0.3 to 1.1 hours more.
! All the values are positive.
?? Which are matched pairs data?
= the reading speed of each student on paper and on a screen
- the reading speed of 30 students on paper and of 30 other students on a screen
- the reading speed of 60 students and the name of the school of each
- the number of boys and girls in 30 classes who like to read
! Two speeds belong to each student.
?? A matched pairs test has 12 pairs. The dotplot of the differences has one far outlier. What should you say?
= The sample data condition is not met.
- The condition is met, because there are 24 values.
- The condition is met, because pairs are always normal.
- Use a $z$-test in place of the $t$-test.
! $12<30$ pairs, and there is an outlier.
?? In a matched pairs study, $s_1=15$, $s_2=16$, and $s_d=4$. What does the small $s_d$ show?
= The two values in a pair are close to each other compared with the variation between pairs.
- The two means are equal.
- The study has only 4 pairs.
- The values were measured wrong.
! The pairing removes the variation between units.
@@
U=[5.1,4.8,6.0,5.5,4.9,5.7,6.2,5.3];V=[4.6,4.7,5.3,5.2,4.9,5.0,5.8,4.7];w=[round(x-y,1) for x,y in zip(U,V)];wm,ws=mean(w),sd(w);wt,wp=ttest(wm,ws,8,0,'>')
@@
\pr{Eight workers from a large factory, chosen at random, do a task on the old machine and on the new machine in a random order. Times (minutes):

\smallskip{\centering\setlength{\tabcolsep}{2.4pt}\scriptsize<<tb([('Old',U),('New',V)]).replace('\\footnotesize\\setlength{\\tabcolsep}{4.5pt}','')>>\par}\smallskip
Is there convincing statistical evidence at $\alpha=0.05$ that the mean time is less on the new machine? Show the four steps.}{\textbf{1.}~One-sample $t$-test for a mean difference; $\mu_d=$ the mean of old minus new for all workers in the factory; $H_0\colon\mu_d=0$, $H_a\colon\mu_d>0$. \textbf{2.}~Random sample and random order; 8 is less than 10\% of the workers; the differences <<lst(w)>> show no strong skewness and no outliers. \textbf{3.}~$\xb_d\approx <<wm|3>>$, $s_d\approx <<ws|3>>$, $t\approx <<wt|2>>$, $df=7$, $p$-value $\approx <<wp|4>>$. \textbf{4.}~$<<wp|4>>\le 0.05$, so reject $H_0$. There is convincing statistical evidence that the mean time for all workers in the factory is less on the new machine.}
\end{practice}
