\input{exams/statistics/stat}
\topic{6.4}{Setting Up a Test for a Proportion}

\begin{definitions}
\defn{Null hypothesis $H_0$}{The statement that is taken as true at the start, such as ``no change''. It has an equal sign: $H_0\colon p=p_0$.}{}
\defn{Alternative hypothesis $H_a$}{The statement that the researcher looks for evidence for. It has $>$, $<$, or $\ne$.}{}
\defn{Null value $p_0$}{The number in $H_0$. It comes from the claim, not from the sample.}{}
\defn{One-sided and two-sided}{One-sided: $H_a$ has $>$ or $<$. Two-sided: $H_a$ has $\ne$.}{}
\defn{Significance level $\alpha$}{The limit for a decision, chosen before the data are seen. Often $\alpha=0.05$.}{}
\end{definitions}

\key{Hypotheses are about the \textbf{population parameter} $p$, never about $\ph$. For a \textbf{test}, check the normal condition with $p_0$: \; $np_0\ge 10$ and $n(1-p_0)\ge 10$.}

\skill{Write the hypotheses}
\ext{A company says that 70\% of its customers are satisfied. A reporter thinks that the proportion is \emph{lower}. Write the hypotheses.}{
$p=$ the proportion of all customers of the company who are satisfied & Define the parameter first.\\
$H_0\colon p=0.70$ & The claim, with an equal sign\\
$H_a\colon p<0.70$ & What the reporter thinks: lower}
\ext{Last year 22\% of the students at a large college walked to class. A dean wants to know if this proportion has \emph{changed}. Write the hypotheses.}{
$p=$ the proportion of all students at the college who walk to class this year & \\
$H_0\colon p=0.22$ & No change\\
$H_a\colon p\ne 0.22$ & ``Changed'' gives no direction: two-sided.}
\ext{Is there evidence that more than half of the adults in a town want a new park? Write the hypotheses.}{
$H_0\colon p=0.50$, \; $H_a\colon p>0.50$ & ``Half'' is 0.50.\\
$p=$ the proportion of all adults in the town who want a new park & }
\ext{What is wrong with $H_0\colon \ph=0.62$ and $H_a\colon \ph>0.62$?}{
The hypotheses must be about $p$, not $\ph$. & We know $\ph$ from the sample. The question is about the population.}
\ext{A sample gives $\ph=0.31$. The old proportion was 0.25. A student writes $H_0\colon p=0.31$. What is wrong?}{
The null value must be 0.25. & $p_0$ comes from the claim. The sample result is not used in the hypotheses.}

\skill{Name the method}
\ext{Name the method for Example 1.}{
One-sample $z$-test for a population proportion & One sample, one yes-or-no variable, a claimed value to test}

\skill{Check the conditions}
\ext{In Example 1, a random sample of 160 of the company's 9,000 customers is taken. Check the conditions.}{
Random: a random sample of 160 customers & \\
10\%: $160\le 0.10(9{,}000)=900$ & \\
Normal: $np_0=160(0.70)=<<112>>$ and $n(1-p_0)=160(0.30)=<<48>>$; both are at least 10. & Use $p_0=0.70$, because we take $H_0$ as true.}
\ext{An old value is $p_0=0.04$. A random sample has 180 people. Is the normal condition met?}{
$np_0=180(0.04)=<<7.2|1>>$ & Less than 10\\
No & The $z$-test should not be used.}
\ext{For an interval we use $\ph$ in the counts. For a test we use $p_0$. Why?}{
A test starts with $H_0$ as true, so the sampling distribution has its center at $p_0$. & An interval has no claimed value, so $\ph$ is the best number we have.}

\skill{The sampling distribution if the null hypothesis is true}
@@
s=sqrt(.21/160)
@@
\extfig{Draw the distribution of $\ph$ for Example 7 if $H_0$ is true.}{
Mean: $0.70$ & The null value\\
Standard deviation: $\sqrt{\frac{0.70(0.30)}{160}}\approx <<s|4>>$ & Use $p_0$, not $\ph$.\\
A sample proportion far to the left is evidence for $H_a\colon p<0.70$. & The direction of $H_a$ tells where to look.}{<<norm(.7,s,(),'$\\hat p$ if $H_0$ is true',[.63,.7,.77],w=5,h=1.6)>>}

\world{School meals, Scotland}{red-apple}{In the past, 35\% of the students at a large school chose fruit. The school moved the fruit to the front. It thinks that the proportion is higher now. A random sample of 90 of the 1,100 students is taken. Write the hypotheses and check the conditions.}{$p=$ the proportion of all students at the school who choose fruit now. $H_0\colon p=0.35$, $H_a\colon p>0.35$. Random sample; $90\le 110$; $90(0.35)=31.5$ and $90(0.65)=58.5$ are at least 10.}
\storynote{Jerzy Neyman and Egon Pearson worked together from the late 1920s. They wrote a test as a choice between two hypotheses, $H_0$ and an alternative, with the risk of an error set before the data are collected.}{A new medicine is accepted only when a test planned before the study gives strong evidence.}

\begin{practice}
>> Which hypothesis always has an equal sign? || the null hypothesis, $H_0$
>> A claim is 45\%. A researcher thinks that it is too low. Write $H_0$ and $H_a$. || $H_0\colon p=0.45$, $H_a\colon p>0.45$
>> A machine should make 3\% faulty parts. A worker thinks that the proportion has changed. Write $H_0$ and $H_a$. || $H_0\colon p=0.03$, $H_a\colon p\ne 0.03$
>> Define $p$ in problem 3. || the proportion of all parts made by the machine that are faulty
>> Is $H_a\colon p\ne 0.4$ one-sided or two-sided? || two-sided
>> $n=200$ and $p_0=0.08$. Is the normal condition met? || Yes. 16 and 184 are at least 10.
>> $n=50$ and $p_0=0.85$. Is the normal condition met? || No. $50(0.15)=7.5$
>> $p_0=0.5$ and $n=100$. Find the standard deviation of $\ph$ if $H_0$ is true. || <<.05|2>>
>> What is wrong with $H_0\colon p>0.3$? || $H_0$ must have an equal sign: $H_0\colon p=0.3$.
>> Name the method: ``Do fewer than 20\% of all drivers in the state use their phone while driving?'' One random sample is taken. || one-sample $z$-test for a population proportion
>> When should $\alpha$ be chosen? || before the data are seen
?? In the past, 60\% of the visitors to a museum were tourists. The director believes that the proportion is higher this year. Which hypotheses are right?
= $H_0\colon p=0.60$; $H_a\colon p>0.60$
- $H_0\colon p=0.60$; $H_a\colon p<0.60$
- $H_0\colon \ph=0.60$; $H_a\colon \ph>0.60$
- $H_0\colon p>0.60$; $H_a\colon p=0.60$
! Higher means $>$. Use the parameter $p$.
?? In question 12, what is $p$?
= the proportion of all visitors to the museum this year who are tourists
- the proportion of the visitors in the sample who are tourists
- the number of tourists who visit the museum
- the proportion of all visitors who were tourists in the past
! The parameter describes the whole population now.
?? A test uses $p_0=0.30$ and $n=120$. The sample has 45 successes. Which numbers check the normal condition?
= 36 and 84
- 45 and 75
- 30 and 90
- 120 and 1,200
! $120(0.30)$ and $120(0.70)$
?? Which question needs a one-sample $z$-test for a proportion?
= Do more than 10\% of the lamps from this factory fail in a year?
- What proportion of the lamps from this factory fail in a year?
- Is the mean life of the lamps less than 1,000 hours?
- Do lamps from two factories fail at different rates?
! One proportion is compared with a claimed value.
?? What is the standard deviation of $\ph$ in a test with $p_0=0.2$, $n=100$, and $\ph=0.3$?
= <<.04|3>>
- <<sqrt(.21/100)|3>>
- <<.4|3>>
- <<sqrt(.2/100)|3>>
! $\sqrt{\frac{0.2(0.8)}{100}}$: use $p_0$.
?? A student looks at the data first, sees $\ph=0.58$, and then chooses $H_a\colon p>0.5$. What is the problem?
= The direction must come from the question, before the data are seen.
- The alternative must always be two-sided.
- The null value should be 0.58.
- The alternative should use $\ph$.
! The data must not choose the hypothesis.
?? Which is a correct null hypothesis for ``The proportion of left-handed people in the city is different from 11\%''?
= $H_0\colon p=0.11$
- $H_0\colon p\ne 0.11$
- $H_0\colon p=0.89$
- $H_0\colon p<0.11$
! $H_a$ has $\ne$, and $H_0$ has the equal sign.
?? A random sample of 80 of the 600 members of a gym is taken without replacement. Which condition for the test is not met?
= the 10\% condition
- the randomization condition
- the normal condition for $p_0=0.5$
- all the conditions are met
! 80 is more than 60.
>> A phone company says that 90\% of calls are answered within one minute. A customer group thinks that the proportion is lower. It takes a random sample of 220 of the 40,000 calls in a month. (a) Define the parameter. (b) Write the hypotheses. (c) Name the method. (d) Check the conditions. || (a) $p=$ the proportion of all calls in the month that are answered within one minute. (b) $H_0\colon p=0.90$, $H_a\colon p<0.90$. (c) one-sample $z$-test for a population proportion. (d) random sample; $220\le 4{,}000$; $220(0.90)=198$ and $220(0.10)=22$ are at least 10.
\end{practice}
