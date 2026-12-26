\input{exams/statistics/stat}
\topic{7.3}{Test for a Difference of Proportions}

\begin{definitions}
\defn{Null hypothesis}{$H_0\colon p_1=p_2$, which is the same as $p_1-p_2=0$.}{}
\defn{Combined proportion $\ph_c$}{All the successes divided by all the units: $\ph_c=\dfrac{x_1+x_2}{n_1+n_2}$. If $H_0$ is true, both groups have one proportion, and this is its best estimate.}{}
\defn{Test statistic}{$z=\dfrac{(\ph_1-\ph_2)-0}{\sqrt{\ph_c(1-\ph_c)\left(\frac{1}{n_1}+\frac{1}{n_2}\right)}}$}{}
\end{definitions}

\key{A \textbf{test} uses the combined proportion $\ph_c$. An \textbf{interval} does not. For the normal condition of the test, check that $n_1\ph_c$, $n_1(1-\ph_c)$, $n_2\ph_c$, and $n_2(1-\ph_c)$ are all at least 10.}

\plan{two-sample $z$-test for a difference between population proportions; define $p_1$ and $p_2$; write $H_0$ and $H_a$}{\textbf{Random}: independent random samples or random assignment. \textbf{10\%}: each sample (not for an experiment). \textbf{Normal}: four counts with $\ph_c$}{$\ph_c$, $z$, and the $p$-value}{Compare with $\alpha$, decide, and write about $H_a$ in context.}

\skill{Each step alone}
\ext{A teacher thinks that students who get a text message are \emph{more} likely to bring a book than those who do not. Write the hypotheses.}{
$H_0\colon p_1=p_2$, \; $H_a\colon p_1>p_2$ & No difference; more likely\\
$p_1$, $p_2=$ the proportions who bring a book with a message and without one, for students like these & Group 1 gets the message.}
\ext{The teacher assigns 160 students at random. With a message, 60 of 80 bring a book. Without one, 48 of 80 do. Find the combined proportion.}{
$\ph_c=\frac{60+48}{80+80}=\frac{108}{160}=<<108/160|3>>$ & All successes divided by all students}
\ext{Check the conditions.}{
Random: random assignment to the two groups & The 10\% condition is not needed.\\
Normal: $80(0.675)=<<54>>$ and $80(0.325)=<<26>>$ in each group; all are at least 10. & Use $\ph_c$.}
@@
z,p=ztest2(60,80,48,80,'>');S=sqrt(.675*.325*2/80);zr=round(z,2)
@@
\extfig{Calculate the test statistic and the $p$-value.}{
$\ph_1-\ph_2=0.75-0.60=<<.15|2>>$ & \\
$z=\frac{0.15}{\sqrt{0.675(0.325)\left(\frac1{80}+\frac1{80}\right)}}\approx <<z|2>>$ & \\
$p$-value: $P(Z\ge <<z|2>>)\approx <<1-Phi(zr)|4>>$ & $H_a$ has $>$: right area}{<<norm(0,1,((z,4),),'$z$',[-2,0,zr],w=5,h=1.6,dec='2z')>>}
\ext{Conclude at $\alpha=0.05$.}{
$<<1-Phi(zr)|4>>\le 0.05$, so reject $H_0$. & Compare and decide.\\
There is convincing statistical evidence that, for students like these, the proportion who bring a book is higher with a text message. & Write about $H_a$, in context.}
\ext{Can the teacher say that the message \emph{causes} more students to bring a book?}{
Yes, for students like these. & The groups were made by random assignment.}

\skill{A full answer}
@@
z2,p2=ztest2(57,150,80,170,'!=');pc=137/320
@@
\ext{In random samples, 57 of 150 workers in the day shift and 80 of 170 in the night shift of a very large company drink more than two cups of coffee a day. Is there convincing evidence at $\alpha=0.05$ that the proportions differ?}{
Write the four steps. & ``Differ'' is two-sided.}
\four{Two-sample $z$-test for $p_1-p_2$, where $p_1$ and $p_2$ are the proportions of all day workers and of all night workers who drink more than two cups. $H_0\colon p_1=p_2$; $H_a\colon p_1\ne p_2$.}{Random: independent random samples. 10\%: 150 and 170 are less than 10\% of all workers in each shift of this very large company. Normal: $\ph_c=\frac{137}{320}\approx <<pc|3>>$; the counts <<150*pc|1>>, <<150*(1-pc)|1>>, <<170*pc|1>>, and <<170*(1-pc)|1>> are all at least 10.}{$\ph_1=0.380$, $\ph_2\approx 0.471$. \; $z=\dfrac{0.380-0.471}{\sqrt{<<pc|3>>(<<1-pc|3>>)\left(\frac{1}{150}+\frac{1}{170}\right)}}\approx <<z2|2>>$. \; $p$-value $=2P(Z\le <<z2|2>>)\approx <<p2|3>>$.}{Because $<<p2|3>>>0.05$, we fail to reject $H_0$. There is not convincing statistical evidence that the proportions of all day workers and all night workers at this company who drink more than two cups of coffee differ.}
\scoring{6}{\pt{1}{names the test}\pt{1}{correct hypotheses with $p_1$ and $p_2$ defined}\pt{1}{checks the conditions, with the four counts}\pt{1}{correct $z$ and $p$-value}\pt{1}{compares with $\alpha$ and decides}\pt{1}{concludes about $H_a$ in context, and does not say that the proportions are equal}}

\skill{Read the result}
\ext{Interpret the $p$-value in Example 7.}{
If the two proportions are equal, the probability of a difference in the sample proportions at least as large as 0.091, in either direction, is about <<p2|3>>. & Start with ``if $H_0$ is true''. Two-sided: ``in either direction''}
\ext{Which error could have been made in Example 7? Describe it.}{
A Type II error, because $H_0$ was not rejected. & \\
The proportions in the two shifts differ, but the test did not find convincing evidence. & }
\ext{Why does the test use $\ph_c$, but the interval uses $\ph_1$ and $\ph_2$?}{
The test starts with $H_0$ as true: one proportion for both groups. & So we put the groups together.\\
The interval does not say that the proportions are equal. & So we keep them apart.}

\calc{\ky{STAT}, \ky{TESTS}, \ky{6:2-PropZTest}. Type $x_1=60$, $n_1=80$, $x_2=48$, $n_2=80$, choose \ky{>}$p_2$, \ky{Calculate}. The screen shows $z$, $p$ (the $p$-value), and $\ph$ (the combined proportion).}
@@
zw,pw=ztest2(18,200,36,200,'<')
@@
\world{Bed nets, Tanzania}{health-worker}{An experiment assigns 400 volunteer families at random: 200 get nets with a new treatment and 200 get usual nets. In a year, 18 and 36 families have a case of malaria. Test at $\alpha=0.01$ whether the new nets lower the proportion.}{Two-sample $z$-test, $H_0\colon p_1=p_2$, $H_a\colon p_1<p_2$. Random assignment; $\ph_c=0.135$, and the counts 27 and 173 are at least 10. $z\approx <<zw|2>>$, $p$-value $\approx <<pw|4>>$. Reject $H_0$: there is convincing statistical evidence that the new nets lower the proportion for families like these.}
\storynote{In the 1840s Ignaz Semmelweis, a doctor in Vienna, compared the proportions of mothers who died in two hospital wards. When the doctors in one ward began to wash their hands with a chlorine mix, the proportion there fell sharply.}{Hospitals compare proportions of infections before and after a new rule for washing hands.}

\begin{practice}
>> 30 of 100 and 50 of 100 are successes. Find $\ph_c$. || <<.4|2>>
>> 24 of 60 and 36 of 140 are successes. Find $\ph_c$. || <<.3|2>>
@@
a3=ztest2(30,100,50,100,'!=');a4=ztest2(24,60,36,140,'>');a5=ztest2(45,90,54,120,'>')
@@
>> In problem 1, find $z$. || $<<a3[0]|2>>$
>> In problem 2, find $z$. || <<a4[0]|2>>
>> In problem 2, find the $p$-value for $H_a\colon p_1>p_2$. || <<a4[1]|3>>
>> In problem 2, which four counts check the normal condition? || $60(0.3)=18$, $42$, $140(0.3)=42$, $98$
>> $z=-1.7$ and $H_a\colon p_1\ne p_2$. Find the $p$-value. || <<2*Phi(-1.7)|4>>
>> The $p$-value is 0.004 and $\alpha=0.01$. Give the decision. || Reject $H_0$.
>> Write the hypotheses: ``Is the proportion of late buses lower in summer than in winter?'' || $H_0\colon p_S=p_W$, $H_a\colon p_S<p_W$, where $p_S$ and $p_W$ are the proportions of all buses that are late in summer and in winter
>> $\ph_1=0.5$ and $\ph_2=0.3$. Is $\ph_c$ always 0.4? || No. It is closer to the proportion of the larger group.
>> A 95\% interval for $p_1-p_2$ is $(0.02,\ 0.14)$. What is the likely decision of a two-sided test at $\alpha=0.05$? || Reject $H_0$, because 0 is not in the interval.
?? 40 of 80 new batteries and 45 of 120 old batteries last 10 hours. What is the combined proportion?
= <<85/200|3>>
- <<(.5+.375)/2|4>>
- 0.125
- <<85/120|3>>
! $\frac{40+45}{80+120}$
?? What is the standard error for the test in question 12?
= $\sqrt{0.425(0.575)\left(\frac{1}{80}+\frac{1}{120}\right)}$
- $\sqrt{\frac{0.5(0.5)}{80}+\frac{0.375(0.625)}{120}}$
- $\sqrt{\frac{0.425(0.575)}{200}}$
- $\sqrt{0.425(0.575)\left(\frac{1}{80}-\frac{1}{120}\right)}$
! The test uses $\ph_c$.
?? A study tests whether a new sign \emph{changes} the proportion of drivers who stop. Which hypotheses are right?
= $H_0\colon p_1=p_2$; $H_a\colon p_1\ne p_2$
- $H_0\colon p_1=p_2$; $H_a\colon p_1>p_2$
- $H_0\colon p_1\ne p_2$; $H_a\colon p_1=p_2$
- $H_0\colon \ph_1=\ph_2$; $H_a\colon \ph_1\ne\ph_2$
! ``Changes'' gives no direction.
?? A test of $H_0\colon p_1=p_2$ gives a $p$-value of 0.27. Which conclusion is right at $\alpha=0.05$?
= There is not convincing statistical evidence of a difference in the proportions.
- There is convincing statistical evidence that the proportions are equal.
- There is convincing statistical evidence of a difference in the proportions.
- The probability that the proportions are equal is 0.27.
! $0.27>0.05$
@@
z16,p16=ztest2(70,200,50,200,'>')
@@
?? 70 of 200 people with ad A and 50 of 200 people with ad B buy a product. What is the $p$-value for $H_a\colon p_A>p_B$?
= <<p16|3>>
- <<2*p16|3>>
- <<1-p16|3>>
- 0.100
! $\ph_c=0.30$, $z\approx <<z16|2>>$
?? In an experiment, volunteers were assigned at random to two treatments, and $H_0\colon p_1=p_2$ was rejected in favor of $p_1>p_2$. Which statement is right?
= Treatment 1 causes a higher proportion of successes for people like the volunteers.
- Treatment 1 causes a higher proportion of successes for all people.
- Treatment 1 is associated with successes, but cause cannot be shown.
- Treatment 1 works for each volunteer.
! Random assignment, but no random selection
?? Which is \emph{not} a condition of the two-sample $z$-test for independent random samples?
= The two samples have the same size.
- The two samples are independent.
- Each sample is at most 10\% of its population.
- All four counts found with $\ph_c$ are at least 10.
! The sizes may be different.
?? A two-sided test gives $z=2.10$. What would the $p$-value be for $H_a\colon p_1>p_2$?
= <<1-Phi(2.1)|4>>
- <<2*(1-Phi(2.1))|4>>
- <<Phi(2.1)|4>>
- <<4*(1-Phi(2.1))|4>>
! One tail: half of the two-sided $p$-value
>> 55 of 100 and 65 of 100 are successes. Find $\ph_c$. || 0.60
>> $z=2.4$ and $H_a\colon p_1>p_2$. Find the $p$-value. || 0.0082
>> The $p$-value is 0.09 and $\alpha=0.05$ in a test of $H_0\colon p_1=p_2$. Give the decision. || Fail to reject $H_0$.
@@
zz,pp=ztest2(99,220,72,200,'>');pq=171/420
@@
\pr{A garden center wants to know if a larger proportion of seeds grow with a new soil. It assigns 420 seeds at random: 99 of 220 grow in the new soil and 72 of 200 grow in the old soil. Is there convincing statistical evidence at $\alpha=0.05$? Show the four steps.}{\textbf{1.}~Two-sample $z$-test; $p_1$, $p_2=$ the proportions of seeds like these that grow in the new soil and in the old soil; $H_0\colon p_1=p_2$, $H_a\colon p_1>p_2$. \textbf{2.}~Random assignment; $\ph_c=\frac{171}{420}\approx <<pq|3>>$; the counts <<220*pq|1>>, <<220*(1-pq)|1>>, <<200*pq|1>>, <<200*(1-pq)|1>> are at least 10. \textbf{3.}~$z\approx <<zz|2>>$, $p$-value $\approx <<pp|3>>$. \textbf{4.}~$<<pp|3>>\le 0.05$, so reject $H_0$. There is convincing statistical evidence that a larger proportion of seeds like these grow in the new soil than in the old soil.}
\end{practice}
