\input{exams/statistics/stat}
\topic{7.2}{Confidence Interval for a Difference of Proportions}

\begin{definitions}
\defn{Two-sample $z$-interval}{$(\ph_1-\ph_2)\pm z^*\sqrt{\dfrac{\ph_1(1-\ph_1)}{n_1}+\dfrac{\ph_2(1-\ph_2)}{n_2}}$}{}
\defn{Zero in the interval}{0 means ``no difference''. If 0 is in the interval, the data do not give convincing evidence of a difference.}{}
\end{definitions}

\key{Use the same four steps. The conditions are checked for \textbf{both} groups. Say which group comes first, and keep the same order to the end.}

\plan{two-sample $z$-interval for a difference between population proportions, $p_1-p_2$}{\textbf{Random}: two independent random samples, or a randomized experiment. \textbf{10\%}: for each sample (not for an experiment). \textbf{Normal}: at least 10 successes and 10 failures in each group}{$(\ph_1-\ph_2)\pm z^*\cdot SE$}{We are C\% confident that the interval from \_\_ to \_\_ captures the true difference (group 1 minus group 2) in the proportions of \_\_.}

\skill{Each step alone}
\ext{In a random sample of 200 city homes, 130 have fast internet. In an independent random sample of 180 country homes, 81 have it. A 95\% interval for the difference is needed. Name the method.}{
Two-sample $z$-interval for $p_1-p_2$ & Two groups, a yes-or-no variable, an estimate\\
$p_1$, $p_2=$ the proportions of all city homes and of all country homes with fast internet & City is group 1.}
\ext{Check the conditions.}{
Random: two independent random samples & \\
10\%: 200 and 180 are less than 10\% of all city homes and of all country homes. & Check each sample.\\
Normal: 130, 70, 81, 99 are all at least 10. & Successes and failures in both samples}
@@
a,b=zint2(130,200,81,180,.95);e=se2(130,200,81,180)
@@
\ext{Calculate.}{
$\ph_1=<<.65|2>>$, \; $\ph_2=<<.45|2>>$ & $\frac{130}{200}$ and $\frac{81}{180}$\\
$SE=\sqrt{\frac{0.65(0.35)}{200}+\frac{0.45(0.55)}{180}}\approx <<e|4>>$ & \\
$0.20\pm 1.96(<<e|4>>)=0.20\pm <<1.96*e|3>>$ & \\
$(<<a|3>>,\ <<b|3>>)$ & }
\ext{Conclude in context.}{
We are 95\% confident that the interval from <<a|3>> to <<b|3>> captures the true difference (city minus country) in the proportions of all homes with fast internet. & Give the order.}
\ext{Does the interval give convincing evidence that the proportion is higher in the city?}{
Yes. All the values are greater than 0. & City minus country is positive, so the city proportion is larger.}

\skill{A full answer from an experiment}
@@
A,B=zint2(63,90,48,90,.90);E=se2(63,90,48,90)
@@
\ext{A clinic assigns 180 volunteers with a cold at random: 90 get a new spray, and 90 get salt water. After 3 days, 63 with the spray and 48 with salt water feel better. Make and interpret a 90\% interval.}{
Write the four steps. & This is an experiment, so the 10\% condition is not needed.}
\four{Two-sample $z$-interval for $p_1-p_2$, where $p_1$ and $p_2$ are the proportions who feel better after 3 days with the spray and with salt water, for people like these volunteers.}{Random: the 180 volunteers were assigned at random. 10\%: not needed for a randomized experiment. Normal: 63, 27, 48, and 42 are all at least 10.}{$\ph_1=0.700$, $\ph_2=0.533$. \; $0.167\pm 1.645\sqrt{\frac{0.700(0.300)}{90}+\frac{0.533(0.467)}{90}}=0.167\pm <<1.645*E|3>>$, or $(<<A|3>>,\ <<B|3>>)$.}{We are 90\% confident that the interval from <<A|3>> to <<B|3>> captures the true difference (spray minus salt water) in the proportions of people like these volunteers who feel better after 3 days.}
\scoring{4}{\pt{1}{names the interval and defines both proportions}\pt{1}{checks random assignment and all four counts}\pt{1}{correct interval with work}\pt{1}{interprets with the level, the order, and the context}}

\skill{What does the interval show?}
\ext{A 95\% interval for $p_1-p_2$ is $(-0.08,\ 0.03)$. Is there convincing evidence of a difference?}{
No. 0 is in the interval. & ``No difference'' is a likely value.\\
This does not prove that the proportions are equal. & Other values are also likely.}
\ext{A 95\% interval for $p_1-p_2$ is $(-0.21,\ -0.09)$. Which proportion is larger?}{
$p_2$ is larger, by 0.09 to 0.21. & All the values are negative.}
\ext{A store will change its website only if the new page raises the proportion of buyers by more than 0.05. An interval for new minus old is $(0.02,\ 0.09)$. What should it do?}{
It should not change yet. & The interval has values that are 0.05 or less.}
\ext{Which part of the interval changes if the order of the groups is changed?}{
The signs change: $(<<a|3>>,\ <<b|3>>)$ becomes $(<<-b|3>>,\ <<-a|3>>)$. & The width and the meaning stay the same.}

\calc{\ky{STAT}, \ky{TESTS}, \ky{B:2-PropZInt}. Type $x_1=130$, $n_1=200$, $x_2=81$, $n_2=180$, C-Level: $0.95$. In writing, give the name of the method and the interval, not only the keys.}
@@
wA,wB=zint2(84,140,70,140,.95)
@@
\world{School gardens, Philippines}{seedling}{A study assigns 280 schools at random: 140 get a garden and 140 do not. After a year, students in 84 garden schools and in 70 other schools eat more vegetables. Find a 95\% interval for the difference and decide.}{Random assignment; 84, 56, 70, 70 are at least 10. $0.60-0.50\pm 1.96\sqrt{\frac{0.6(0.4)}{140}+\frac{0.5(0.5)}{140}}$ gives $(<<wA|3>>,\ <<wB|3>>)$. The interval includes 0, so it does not give convincing evidence of a difference.}
\storynote{In 1747 James Lind compared only two sailors for each treatment. With such small groups, chance could explain many results. Today we use an interval to show how large the effect is likely to be.}{Doctors read an interval for a difference to see if a treatment helps enough to be worth its cost.}

\begin{practice}
@@
q1=zint2(60,150,45,150,.95);q2=zint2(88,110,72,120,.90);q3=zint2(30,200,42,200,.99)
@@
>> 60 of 150 and 45 of 150 are successes. Find $\ph_1-\ph_2$. || <<.1|2>>
>> In problem 1, find the standard error. || $\sqrt{\frac{0.4(0.6)}{150}+\frac{0.3(0.7)}{150}}\approx <<se2(60,150,45,150)|4>>$
>> In problem 1, find the 95\% interval for $p_1-p_2$. || $(<<q1[0]|3>>,\ <<q1[1]|3>>)$
>> Does the interval in problem 3 give convincing evidence of a difference? || No. It includes 0.
>> 88 of 110 and 72 of 120 are successes. Find a 90\% interval for $p_1-p_2$. || $(<<q2[0]|3>>,\ <<q2[1]|3>>)$
>> In problem 5, which proportion is larger? || $p_1$, because all the values are positive
>> 30 of 200 and 42 of 200 are successes. Find a 99\% interval for $p_1-p_2$. || $(<<q3[0]|3>>,\ <<q3[1]|3>>)$
>> Which four counts are checked for the normal condition in problem 7? || 30, 170, 42, 158
>> An interval is $(0.04,\ 0.16)$. Find $\ph_1-\ph_2$ and the margin of error. || <<.1|2>>; <<.06|2>>
>> The order of the groups in problem 9 is changed. Write the new interval. || $(-0.16,\ -0.04)$
>> The two groups come from random assignment. Which condition is not needed? || the 10\% condition
?? 50 of 80 adults and 40 of 100 teens like a song. Which is a 95\% interval for the difference, adults minus teens?
= $0.225\pm 1.96\sqrt{\frac{0.625(0.375)}{80}+\frac{0.4(0.6)}{100}}$
- $0.225\pm 1.96\sqrt{\frac{0.625(0.375)}{80}-\frac{0.4(0.6)}{100}}$
- $0.225\pm 1.96\sqrt{\frac{0.5(0.5)}{180}}$
- $0.225\pm 1.645\sqrt{\frac{0.625(0.375)}{80}+\frac{0.4(0.6)}{100}}$
! Add the two parts under the root.
?? A 95\% interval for $p_{\text{new}}-p_{\text{old}}$ is $(0.03,\ 0.11)$. Which conclusion is right?
= There is convincing evidence that the proportion is higher with the new plan.
- There is convincing evidence that the proportion is lower with the new plan.
- There is no convincing evidence of a difference.
- The new plan raises the proportion for 95\% of people.
! All the values are greater than 0.
?? A 90\% interval for $p_1-p_2$ is $(-0.02,\ 0.12)$. What is the statistic $\ph_1-\ph_2$?
= 0.05
- 0.07
- 0.10
- 0.14
! The middle of the interval
?? Which study needs a two-sample $z$-interval for a difference of proportions?
= Estimate how much more often homes in the north use wood heat than homes in the south.
- Estimate the proportion of all homes that use wood heat.
- Estimate the difference of the mean heating costs in the north and the south.
- Test if the way of heating is associated with four regions.
! Two groups, a yes-or-no variable, and an estimate
?? In group 1, 7 of 60 are successes. In group 2, 25 of 60 are successes. Why should the two-sample $z$-interval not be used?
= Group 1 has fewer than 10 successes.
- The groups have the same size.
- The total sample is more than 100.
- $\ph_1$ is less than $\ph_2$.
! All four counts must be at least 10.
?? Which change makes the interval for $p_1-p_2$ narrower?
= larger samples in both groups
- a higher confidence level
- changing the order of the groups
- smaller samples in both groups
! The standard error gets smaller.
?? A 95\% interval for (men minus women) in the proportion who like a product is $(-0.15,\ -0.05)$. Which is the best interpretation?
= We are 95\% confident that the proportion of men who like it is from 0.05 to 0.15 less than the proportion of women.
- We are 95\% confident that from 5\% to 15\% of men like it.
- We are 95\% confident that the proportion of women who like it is from 0.05 to 0.15.
- There is no difference between men and women.
! Men minus women is negative.
?? The interval $(-0.01,\ 0.15)$ includes 0. A student writes, ``So $p_1$ and $p_2$ are equal.'' What is the mistake?
= 0 is only one of many likely values for the difference.
- 0 is not in the interval.
- The interval should be for the sample proportions.
- The student should have used 0.07.
! Failing to find a difference does not prove that there is none.
>> An interval for $p_1-p_2$ is $(-0.09,\ -0.01)$. Which proportion is larger? || $p_2$
>> An interval for $p_1-p_2$ is $(-0.02,\ 0.08)$. Is there convincing evidence of a difference? || No. 0 is in the interval.
>> $\ph_1=0.62$, $\ph_2=0.50$, and the margin of error is 0.05. Write the interval for $p_1-p_2$. || $(0.07,\ 0.17)$
@@
L=zint2(96,160,77,140,.95)
@@
>> In independent random samples, 96 of 160 workers at Company 1 and 77 of 140 at Company 2 have a health plan. Each company has more than 5,000 workers. Make and interpret a 95\% interval for the difference in the proportions. Show the four steps. || \textbf{1.}~Two-sample $z$-interval for $p_1-p_2$, the difference in the proportions of all workers with a health plan (Company 1 minus Company 2). \textbf{2.}~Independent random samples; 160 and 140 are less than 10\% of the workers; 96, 64, 77, 63 are at least 10. \textbf{3.}~$0.60-0.55\pm 1.96\sqrt{\frac{0.6(0.4)}{160}+\frac{0.55(0.45)}{140}}$, or $(<<L[0]|3>>,\ <<L[1]|3>>)$. \textbf{4.}~We are 95\% confident that the interval from $<<L[0]|3>>$ to <<L[1]|3>> captures the true difference (Company 1 minus Company 2) in the proportions of all workers with a health plan.
\end{practice}
