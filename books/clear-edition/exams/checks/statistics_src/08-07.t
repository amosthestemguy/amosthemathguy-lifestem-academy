\input{exams/statistics/stat}
\topic{8.7}{Choosing the Right Method}

\begin{definitions}
\defn{Three questions}{1. Is the variable categorical (proportions, counts) or numerical (means)? 2. How many samples or groups are there, or are the data paired? 3. Do we estimate (interval) or look for evidence (test)?}{}
\defn{Estimate}{Words such as ``estimate'', ``how much'', and ``give a range'' ask for a \textbf{confidence interval}.}{}
\defn{Look for evidence}{Words such as ``is there evidence'', ``has it changed'', and ``is it more than'' ask for a \textbf{test}.}{}
\end{definitions}

\key{Categorical: $z$ or $\chi^2$. Numerical: $t$. One group, two groups, or pairs. Then interval or test.}

\smallskip
{\centering\footnotesize\renewcommand{\arraystretch}{1.3}\begin{tabular}{|l|l|l|l|}\hline\rowcolor{tint}\textbf{Data}&\textbf{Groups}&\textbf{Interval}&\textbf{Test}\\\hline
Categorical, 2 choices&one&one-sample $z$-interval for $p$&one-sample $z$-test for $p$\\\hline
Categorical, 2 choices&two&two-sample $z$-interval for $p_1-p_2$&two-sample $z$-test for $p_1-p_2$\\\hline
Categorical, a larger table&two or more groups&&chi-square test for homogeneity\\\hline
Two categorical variables&one sample&&chi-square test for independence\\\hline
Numerical&one&one-sample $t$-interval for $\mu$&one-sample $t$-test for $\mu$\\\hline
Numerical&pairs&one-sample $t$-interval for $\mu_d$&one-sample $t$-test for $\mu_d$\\\hline
Numerical&two&two-sample $t$-interval for $\mu_1-\mu_2$&two-sample $t$-test for $\mu_1-\mu_2$\\\hline\end{tabular}\par}

\skill{Ask the three questions}
\ext{A random sample of 200 voters is asked if they like a plan. What proportion of all voters like it?}{
Like it or not: categorical & Question 1\\
One sample & Question 2\\
``What proportion'': estimate & Question 3\\
One-sample $z$-interval for a population proportion & }
\ext{40 people have their blood pressure measured before and after a class. Is there evidence that the mean goes down?}{
Blood pressure is numerical & Question 1\\
Two values for each person: pairs & Question 2\\
``Is there evidence'': test & Question 3\\
One-sample $t$-test for a mean difference & }
\ext{Random samples of 80 people from each of 4 towns name their favorite sport. Do the towns differ?}{
Chi-square test for homogeneity & Categorical, four samples, one variable}
\ext{A random sample of 50 new cars and a random sample of 50 old cars are tested. How much longer is the mean distance to stop for old cars?}{
Two-sample $t$-interval for $\mu_O-\mu_N$ & Numerical, two samples, ``how much''}
\ext{A machine should fill boxes with a mean of 400 g. A random sample of 35 boxes is weighed to see if the mean is different.}{
One-sample $t$-test for $\mu$ & Numerical, one sample, look for evidence}

\skill{Two settings that look the same}
\ext{(a)~One random sample of 300 adults is sorted by age group and by favorite drink. (b)~Random samples of 100 adults from each of three age groups name a favorite drink. Which tests?}{
(a) independence & One sample, two variables\\
(b) homogeneity & Three samples, one variable}
\ext{(a)~In random samples, 30 of 90 adults and 45 of 95 teens drive to school or work. (b)~The mean distance they travel is compared. Which tests?}{
(a) two-sample $z$-test for $p_1-p_2$ & A count of ``yes''\\
(b) two-sample $t$-test for $\mu_1-\mu_2$ & A mean of numbers}
\ext{For ``Is the mean mass of the left hand bag more than that of the right hand bag for each traveler?'', a student writes ``two-sample $t$-test''. Correct it.}{
One-sample $t$-test for a mean difference & Each traveler gives two values: pairs.}

\skill{Name, conditions, hypotheses}
\ext{A company assigns 90 volunteers at random to a new or an old app and records who finishes a task. Name the test, and write what you must check.}{
Two-sample $z$-test for $p_1-p_2$ & Finish or not; two groups\\
Random assignment; the four counts with $\ph_c$ are at least 10 & No 10\% condition for an experiment}
\ext{Match each statistic to its method: $\chi^2=8.1$; $t=2.3$ with $df=11$; $z=-1.9$.}{
$\chi^2$: a table of counts; $t$: a mean; $z$: a proportion & The letter tells you the type of data.}

\calc{All the methods are in \ky{STAT}, \ky{TESTS}. The numbers of the most used items: \ky{2} T-Test, \ky{4} 2-SampTTest, \ky{5} 1-PropZTest, \ky{6} 2-PropZTest, \ky{8} TInterval, \ky{0} 2-SampTInt, \ky{A} 1-PropZInt, \ky{B} 2-PropZInt, \ky{C} $\chi^2$-Test. The order can be different on your calculator.}
\world{Clean water, Peru}{bucket}{A group studies 60 villages. (a)~In what proportion of the villages is the water safe? (b)~Did the mean level of a chemical fall after new filters were put in the same villages? (c)~Is the type of well associated with safe or unsafe water? Name each method. The 60 villages are a random sample.}{(a) One-sample $z$-interval for a proportion. (b) One-sample $t$-test for a mean difference, because each village is measured twice. (c) Chi-square test for independence: one sample and two categorical variables.}
\storynote{Most of these methods were made in less than 50 years: chi-square in 1900, the $t$-distribution in 1908, and confidence intervals in 1937.}{A data scientist chooses a method from the type of data and from the way they were collected, before any calculation.}

\begin{practice}
>> Name the method: estimate the mean age of all teachers in a state from one random sample. || one-sample $t$-interval for a population mean
>> Name the method: is the proportion of broken eggs more than 0.03? || one-sample $z$-test for a population proportion
>> Name the method: compare the mean scores of two groups made by random assignment, to look for evidence. || two-sample $t$-test for a difference of means
>> Name the method: estimate the difference between the proportions of two cities that recycle. || two-sample $z$-interval for a difference of proportions
>> Name the method: one sample of workers is sorted by job and by type of lunch. Are they associated? || chi-square test for independence
>> Name the method: 20 pairs of twins; one twin in each pair gets a new diet. Estimate the mean difference. || one-sample $t$-interval for a mean difference
>> Which condition uses 10 successes and 10 failures? || the normal condition for proportions
>> Which condition uses ``no strong skewness and no outliers''? || the sample data condition for means, with $n<30$
>> Which condition uses ``greater than 5''? || the expected counts in a chi-square test
>> $df$ is $n-1$. Which methods? || one-sample $t$ methods for $\mu$ and for $\mu_d$
>> $df=(\text{rows}-1)(\text{columns}-1)$. Which methods? || the chi-square tests
?? A random sample of 120 patients is asked to choose one of four words for the service. The same question is asked to random samples at two other hospitals. Which method compares the hospitals?
= chi-square test for homogeneity
- chi-square test for independence
- two-sample $t$-test for a difference of means
- one-sample $z$-test for a proportion
! Three samples, one categorical variable
?? A coach times 15 swimmers with cap A and with cap B, in a random order. She wants evidence of a mean difference. Which method?
= one-sample $t$-test for a mean difference
- two-sample $t$-test for a difference of means
- two-sample $z$-test for a difference of proportions
- one-sample $t$-interval for a mean
! Pairs, numerical, look for evidence
?? Which question needs a confidence interval for $p_1-p_2$?
= By how much do the proportions of boys and girls who play an instrument differ?
- Is the proportion of girls who play an instrument more than 0.3?
- By how much do the mean practice times of boys and girls differ?
- Is there an association between grade and type of instrument?
! ``By how much'' with two proportions
?? A random sample of 45 fish has a mean length of 21 cm and a standard deviation of 4 cm. Is there evidence that the mean length of all the fish is less than 22 cm? Which statistic is used?
= $t=\frac{21-22}{4/\sqrt{45}}$
- $z=\frac{21-22}{\sqrt{21(22)/45}}$
- $t=\frac{21-22}{4}$
- $\chi^2=\frac{(21-22)^2}{22}$
! One-sample $t$-test for a mean
?? Which setting does \emph{not} use a $t$-distribution?
= estimating the proportion of homes with a garden
- estimating the mean size of gardens
- testing a mean difference in pairs
- testing a difference between two means
! Proportions use $z$.
?? 200 trees are chosen at random and sorted by type (3 types) and by health (good or poor). Which null hypothesis is right?
= Type and health are not associated in the population of trees.
- The mean health is equal for the three types.
- $p_1=p_2$
- The three types have the same number of trees.
! Test for independence
?? For which of these must you graph the data to check a condition?
= a one-sample $t$-test with $n=16$
- a one-sample $z$-test with $n=16$
- a two-sample $t$-test with $n_1=n_2=50$
- a chi-square test with 200 people
! The sample data condition with $n<30$
?? A report gives $z=2.4$ and a $p$-value of 0.016. Which kind of question could it answer?
= Do the proportions of two groups differ?
- Do the means of two groups differ?
- Is there a mean difference in pairs?
- Are two variables with three choices each associated?
! $z$ is for proportions, and $0.016$ is a two-sided $p$-value.
>> For each study, name the method and one condition to check. (a) A random sample of 500 homes is used to estimate the proportion with internet. (b) 48 volunteers are assigned at random to two exercise plans, 24 each, to see if the mean loss of weight differs. (c) A random sample of 25 students gives the number of hours of sleep on a Monday and on a Saturday, to estimate the mean difference. || (a) one-sample $z$-interval for $p$; for example, at least 10 successes and 10 failures. (b) two-sample $t$-test; for example, no strong skewness and no outliers in each group, because $24<30$. (c) one-sample $t$-interval for a mean difference; for example, the 25 \textbf{differences} show no strong skewness and no outliers.
\end{practice}
