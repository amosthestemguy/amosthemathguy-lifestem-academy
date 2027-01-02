\input{exams/statistics/stat}
\topic{}{Exam Practice}

\textbf{Multiple choice.} Choose the best answer. Aim for 45 minutes.
\begin{practice}
?? Independent random samples: 36 of 90 adults and 60 of 120 teens like a show. What is $\ph_A-\ph_T$?
= $-0.10$
- 0.10
- $-24$
- 0.46
! $0.40-0.50$
?? In question 1, what is the combined proportion?
= <<96/210|3>>
- 0.450
- 0.900
- 0.100
! $\frac{36+60}{90+120}$
@@
s=sqrt(.3*.7/100+.4*.6/150)
@@
?? In two large populations, $p_1=0.3$ and $p_2=0.4$. Random samples of 100 and 150 are taken. What is the standard deviation of $\ph_1-\ph_2$?
= <<s|3>>
- <<sqrt(.3*.7/100)+sqrt(.4*.6/150)|3>>
- <<s*s|4>>
- <<sqrt(.35*.65/250)|3>>
! $\sqrt{\frac{0.3(0.7)}{100}+\frac{0.4(0.6)}{150}}$
?? With $p_1=0.3$, $p_2=0.4$, and the samples in question 3, what is the probability that $\ph_1>\ph_2$?
= <<1-Phi(.1/s)|3>>
- <<Phi(.1/s)|3>>
- <<1-Phi(.1/(sqrt(.3*.7/100)+sqrt(.4*.6/150)))|3>>
- 0.500
! $z=\frac{0-(-0.1)}{<<s|3>>}\approx <<.1/s|2>>$
@@
a,b=zint2(84,200,60,200,.95)
@@
?? In random samples of 200 people from each of two large cities, 84 and 60 use a bicycle each week. What is a 95\% interval for the difference in the proportions?
= $(<<a|3>>,\ <<b|3>>)$
- $(<<.12-1.645*se2(.42,200,.3,200)|3>>,\ <<.12+1.645*se2(.42,200,.3,200)|3>>)$
- $(<<.12-1.96*(sqrt(.42*.58/200)+sqrt(.21/200))|3>>,\ <<.12+1.96*(sqrt(.42*.58/200)+sqrt(.21/200))|3>>)$
- $(-0.120,\ 0.120)$
! $0.12\pm 1.96\sqrt{\frac{0.42(0.58)}{200}+\frac{0.3(0.7)}{200}}$
?? What does the interval in question 5 show?
= convincing evidence that the proportion is larger in the first city
- convincing evidence that the proportion is larger in the second city
- no convincing evidence of a difference
- that the proportions are equal
! All the values are positive.
?? A 90\% interval for $p_1-p_2$ is $(-0.08,\ 0.02)$. Which statement is correct?
= It is possible that $p_1=p_2$, because 0 is in the interval.
- $p_1$ must be smaller than $p_2$, because the center is negative.
- There is a 90\% probability that $p_1-p_2=0$.
- 90\% of the samples have a difference from $-0.08$ to 0.02.
! 0 is a likely value.
?? A sample of 40 has 6 successes, and a sample of 200 has 90 successes. Why should a two-sample $z$-interval not be used?
= One sample has fewer than 10 successes.
- The samples have different sizes.
- 90 is larger than 6.
- $\ph_c$ is less than 0.5.
! 6 is less than 10.
@@
z,p=ztest2(66,120,50,120,'>')
@@
?? An experiment assigns 240 people at random to a new or an old lesson. 66 of 120 pass with the new lesson, and 50 of 120 pass with the old. What are $z$ and the $p$-value for ``the new lesson is better''?
= <<z|2>> and <<p|3>>
- <<z|2>> and <<2*p|3>>
- <<z/2|2>> and <<1-Phi(z/2)|3>>
- $-<<z|2>>$ and <<1-p|3>>
! $\ph_c=\frac{116}{240}$; right tail
?? Which conclusion fits question 9 at $\alpha=0.05$?
= There is convincing evidence that the new lesson gives a higher proportion who pass for people like these.
- There is not convincing evidence that the new lesson is better.
- There is convincing evidence that everyone should use the new lesson.
- There is convincing evidence that the two proportions are equal.
! $<<p|3>>\le 0.05$, random assignment
?? Why does the test of $H_0\colon p_1=p_2$ use a combined proportion?
= If $H_0$ is true, both samples estimate the same proportion.
- The two samples are not independent.
- The combined proportion is always closer to 0.5.
- The confidence interval uses it too.
! The test starts with $H_0$ as true.
@@
T=[[30,50],[45,35],[25,55]];E=expected(T);x,d,q=chi2(T)
@@
?? Random samples of 80 adults from each of three towns were asked if they own a pet. Use this table for questions 12 to 15. Which test compares the towns? \par\smallskip{\centering<<tab(['Town A','Town B','Town C'],['Pet','No pet'],T)>>\par}
= chi-square test for homogeneity
- chi-square test for independence
- two-sample $z$-test for a difference of proportions
- one-sample $t$-test for a mean
! three samples, one variable
?? What is the expected count for ``Town B and pet''?
= <<E[1][0]|1>>
- 45.0
- 40.0
- <<E[1][1]|1>>
! $\frac{80(100)}{240}$
?? What are $\chi^2$ and $df$?
= <<x|2>> and 2
- <<x|2>> and 6
- <<x/2|2>> and 2
- <<x|2>> and 3
! six cells; $(3-1)(2-1)$
?? What is the conclusion at $\alpha=0.01$?
= There is convincing evidence that the proportions with a pet are not all the same.
- There is convincing evidence that all three proportions are different.
- There is not convincing evidence of a difference.
- There is convincing evidence that living in Town B causes people to own a pet.
! $p$-value $\approx <<q|4>>$; ``not all the same''
?? Which expected counts meet the condition for a chi-square test?
= 6.2, 11.8, 7.1, 12.9
- 4.8, 12.2, 9.0, 21.0
- 5.0, 5.0, 3.0, 3.0
- 2.5, 30.5, 11.5, 28.5
! All must be greater than 5.
?? $\chi^2=10.2$ with $df=5$. What is the $p$-value?
= <<chicdf(10.2,INF,5)|3>>
- <<1-chicdf(10.2,INF,5)|3>>
- <<chicdf(10.2,INF,4)|3>>
- <<chicdf(10.2,INF,5)/2|3>>
! area to the right
?? One random sample of 400 drivers is sorted by age group and by color of car. The $p$-value is 0.31. Which conclusion is right at $\alpha=0.05$?
= There is not convincing evidence of an association between age group and color of car.
- There is convincing evidence that age group and color of car are independent.
- There is convincing evidence of an association between age group and color of car.
- 31\% of the drivers chose their car by age.
! $0.31>0.05$
?? In a table, the row totals are 40 and 60, and the column totals are 70 and 30. What is the largest expected count?
= 42
- 28
- 70
- 18
! $\frac{60(70)}{100}$
?? Which change makes the interval for $p_1-p_2$ narrower?
= larger samples from both populations
- a higher confidence level
- sample proportions closer to 0.5
- a larger population
! Larger $n$ gives a smaller standard error.
\end{practice}
\textbf{Written questions.} Show your work and write in full sentences.
@@
z1,p1=ztest2(72,150,51,150,'!=');c=123/300;L,U=zint2(72,150,51,150,.95)
V=[[30,45,25],[50,35,15]];VE=expected(V);vx,vd,vp=chi2(V)
@@
\begin{practice}[1]
\pr{A national park wants to compare weekday visitors with weekend visitors. In independent random samples, 72 of 150 weekday visitors and 51 of 150 weekend visitors walk on a trail. Thousands of people visit on each type of day.
(a)~Is there convincing statistical evidence at $\alpha=0.05$ that the proportions of all weekday visitors and all weekend visitors who walk on a trail differ? (6~points)
(b)~A 95\% interval for the difference (weekday minus weekend) is $(<<L|3>>,\ <<U|3>>)$. Interpret it. (2~points)
(c)~Does the interval agree with your answer to (a)? Explain. (2~points)}{(a) Two-sample $z$-test; $p_1$, $p_2=$ the proportions of all weekday and all weekend visitors who walk on a trail; $H_0\colon p_1=p_2$, $H_a\colon p_1\ne p_2$. Independent random samples; 150 is less than 10\% of thousands of visitors of each type; $\ph_c=\frac{123}{300}=0.41$, and the counts <<150*c|1>> and <<150*(1-c)|1>> in each sample are at least 10. $z\approx <<z1|2>>$, $p$-value $\approx <<p1|3>>$. $<<p1|3>>\le 0.05$, so reject $H_0$. There is convincing statistical evidence that the two proportions differ. (b) We are 95\% confident that the interval from <<L|3>> to <<U|3>> captures the true difference in the proportions who walk on a trail (all weekday visitors minus all weekend visitors). (c) Yes. 0 is not in the interval, so equal proportions are not likely. \textbf{Scoring:} (a) 1 names the test; 1 hypotheses with parameters; 1 conditions; 1 $z$ and $p$-value; 1 decision with $\alpha$; 1 conclusion in context. (b) 1 level and interval; 1 difference of population proportions in order. (c) 1 yes; 1 reason with 0.}
\pr{A phone company assigns 200 volunteers at random to two kinds of help: a chat or a call. Each volunteer then rates the help. \par\smallskip{\centering<<tab(['Chat','Call'],['Good','Fair','Poor'],V)>>\par}\smallskip
(a)~Name the correct test, and write the hypotheses. (2~points)
(b)~Show how to find the expected count for ``chat and good'', and check the conditions. (3~points)
(c)~Find $\chi^2$, $df$, and the $p$-value. (2~points)
(d)~Write a conclusion at $\alpha=0.05$. (2~points)
(e)~Can the company say that the kind of help causes the difference in the ratings? Explain. (1~point)}{(a) Chi-square test for homogeneity. $H_0$: the distributions of the ratings are the same for chat and for call, for people like these volunteers. $H_a$: the distributions are not the same. (b) $\frac{100(80)}{200}=<<VE[0][0]|0>>$. Random assignment; the expected counts in each row, <<VE[0][0]|0>>, <<VE[0][1]|0>>, <<VE[0][2]|0>>, are greater than 5. The 10\% condition is not needed. (c) $\chi^2\approx <<vx|2>>$, $df=2$, $p$-value $\approx <<vp|3>>$. (d) $<<vp|3>>\le 0.05$, so reject $H_0$. There is convincing statistical evidence that the distributions of the ratings differ for the two kinds of help. (e) Yes, for people like these volunteers, because the kind of help was assigned at random. \textbf{Scoring:} (a) 1 test; 1 hypotheses in context. (b) 1 expected count; 1 random assignment; 1 all expected counts listed and greater than 5. (c) 1 $\chi^2$ and $df$; 1 $p$-value. (d) 1 decision with $\alpha$; 1 conclusion in context. (e) 1 yes with random assignment.}
\end{practice}
