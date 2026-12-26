\input{exams/statistics/stat}
\topic{7.5}{Chi-Square Tests for Homogeneity and Independence}

\begin{definitions}
\defn{Test for homogeneity}{Used with \textbf{several} populations or treatments and \textbf{one} categorical variable. It asks if the distribution of the variable is the same in all of them.}{}
\defn{Test for independence}{Used with \textbf{one} population and \textbf{two} categorical variables. It asks if the two variables are associated.}{}
\end{definitions}

\key{Look at how the data were collected. Several samples or several treatment groups: \textbf{homogeneity}. One sample, sorted by two variables: \textbf{independence}. The calculations are the same.}

\plan{chi-square test for homogeneity, or chi-square test for independence; write $H_0$ and $H_a$ in words}{\textbf{Random}: random sample or samples, or random assignment. \textbf{10\%}: each sample (not for an experiment). \textbf{Large counts}: all the expected counts are greater than 5}{expected counts, $\chi^2$, $df$, and the $p$-value}{Compare with $\alpha$, decide, and write about $H_a$ in context.}

\skill{Which test?}
\ext{A researcher takes a random sample of 100 adults from each of three countries and asks how they get the news (TV, phone, or paper). Which test?}{
Homogeneity & Three samples, one variable (the way to get news)}
\ext{A researcher takes one random sample of 400 adults in a city and records the age group and the way they get the news. Which test?}{
Independence & One sample, two variables}
\ext{180 volunteers are assigned at random to three exercise plans. The result is better, the same, or worse. Which test?}{
Homogeneity & Three treatment groups, one response variable}

\skill{Write the hypotheses}
\ext{Write the hypotheses for Example 1.}{
$H_0$: There is no difference in the distributions of the way to get news for adults in the three countries. & Name the variable and the populations.\\
$H_a$: There is a difference in the distributions of the way to get news for adults in the three countries. & At least one distribution is different.}
\ext{Write the hypotheses for Example 2.}{
$H_0$: There is no association between age group and the way to get news for adults in the city. & Or: the two variables are independent.\\
$H_a$: There is an association between age group and the way to get news for adults in the city. & Or: they are not independent.}

@@
T=[[48,42,30],[36,60,54],[26,38,66]];R=['Under 30','30--59','60+'];C=['Phone','TV','Paper'];E=expected(T);X,df,P=chi2(T);f=lambda r:', '.join(show(v,'1') for v in r)
@@
\skill{A full answer: independence}
\extfig{A random sample of 400 of the 90,000 adults in a city gives this table. Is there convincing evidence of an association at $\alpha=0.05$?}{
One sample, two variables: independence & Name the test first.\\
Write the four steps. & Show the expected counts in the answer.}{<<tab(R,C,T,corner='Age').replace('\\small','\\footnotesize\\setlength{\\tabcolsep}{4pt}')>>}
\four{Chi-square test for independence. $H_0$: there is no association between age group and the way to get news for adults in the city. $H_a$: there is an association.}{Random: a random sample of 400 adults. 10\%: $400\le 9{,}000$. Large counts: the expected counts are <<f(E[0])>>; <<f(E[1])>>; <<f(E[2])>>. All are greater than 5.}{$\chi^2=\frac{(48-<<E[0][0]|1>>)^2}{<<E[0][0]|1>>}+\cdots+\frac{(66-<<E[2][2]|2>>)^2}{<<E[2][2]|2>>}\approx <<X|2>>$, \; $df=(3-1)(3-1)=4$, \; $p$-value $\approx <<P|4>>$.}{Because $<<P|4>>\le 0.05$, we reject $H_0$. There is convincing statistical evidence of an association between age group and the way to get news for adults in this city.}
\scoring{6}{\pt{1}{names the correct chi-square test}\pt{1}{correct hypotheses in context}\pt{1}{checks random, 10\%, and lists the expected counts}\pt{1}{correct $\chi^2$, $df$, and $p$-value}\pt{1}{compares with $\alpha$ and decides}\pt{1}{concludes about $H_a$ in context}}
\ext{Which cells add the most to $\chi^2$ in Example 6?}{
Under 30 and phone: $\frac{(48-33)^2}{33}\approx <<(48-33)**2/33|2>>$ & More people under 30 use a phone than expected.\\ 60 or older and paper: $\frac{(66-48.75)^2}{48.75}\approx <<(66-48.75)**2/48.75|2>>$ & More people of 60 or older use paper than expected.}

@@
H=[[35,15],[29,21],[21,29]];HE=expected(H);HX,hd,HP=chi2(H)
@@
\skill{A full answer: homogeneity}
\extfig{150 volunteers with knee pain are assigned at random to three plans. Is there convincing evidence at $\alpha=0.05$ that the distributions of the result differ?}{
Three treatments: homogeneity & \\
Each expected count is <<HE[0][0]|1>> or <<HE[0][1]|1>>. & $\frac{50(85)}{150}$, $\frac{50(65)}{150}$\\
$\chi^2\approx <<HX|2>>$, $df=2$ & $(3-1)(2-1)$\\
$p$-value $\approx <<HP|3>>$ & Reject $H_0$: $<<HP|3>>\le 0.05$}{<<tab(['Walk','Swim','Rest'],['Better','Not'],H)>>}
\ext{Write the conclusion for Example 8.}{
There is convincing statistical evidence that the distributions of the result differ among the three plans for people like these volunteers. & Volunteers with random assignment: a cause-and-effect conclusion for people like them}

\skill{Two groups and two choices}
@@
q=[[60,20],[48,32]];qx,qd,qp=chi2(q);zz,zp=ztest2(60,80,48,80,'!=')
@@
\ext{For the text message data of Topic 7.3, $\chi^2\approx <<qx|2>>$ and $z\approx <<zz|2>>$. Compare $\chi^2$ with $z^2$.}{
$z^2\approx <<zz**2|2>>$, equal to $\chi^2$ & For a $2\times 2$ table, both tests give the same two-sided $p$-value: <<qp|3>>.\\
For a one-sided question, use the $z$-test. & Chi-square cannot show a direction.}

\calc{Put the counts in matrix \ky{[A]} (\ky{2nd} $x^{-1}$, \ky{EDIT}), without the totals. Then \ky{STAT}, \ky{TESTS}, \ky{C:}$\chi^2$\ky{-Test}, Observed \ky{[A]}, Expected \ky{[B]}, \ky{Calculate}. The screen shows $\chi^2$, $p$, and $df$. Matrix \ky{[B]} now holds the expected counts.}
@@
W=[[45,35,20],[30,40,30]];WX,wd,WP=chi2(W);WE=expected(W)
@@
\world{Tea and coffee, Turkey}{globe-showing-europe-africa}{Independent random samples of 100 adults in each of two large cities name the drink they like most: tea, coffee, or water. City 1: 45, 35, 20. City 2: 30, 40, 30. Test at $\alpha=0.05$.}{Chi-square test for homogeneity. $H_0$: the distributions of the drink are the same in the two cities. Random samples, each less than 10\% of the city; the expected counts <<WE[0][0]|1>>, <<WE[0][1]|1>>, <<WE[0][2]|1>> in each row are greater than 5. $\chi^2\approx <<WX|2>>$, $df=2$, $p$-value $\approx <<WP|3>>$. Fail to reject $H_0$: there is not convincing statistical evidence that the distributions differ.}
\storynote{In 1902 the British statistician William Elderton printed a table for Pearson's chi-square statistic. It was worked out by hand. It let other scientists find a $p$-value without a long calculation.}{Companies test if the choice of product is associated with age, region, or type of phone.}

\begin{practice}
>> One random sample of 500 students is sorted by grade and by type of lunch. Which test? || chi-square test for independence
>> Random samples of 80 patients from each of 4 hospitals are sorted by type of insurance. Which test? || chi-square test for homogeneity
>> Write $H_0$ for problem 1. || There is no association between grade and type of lunch for students in the population.
>> Write $H_a$ for problem 2. || There is a difference in the distributions of the type of insurance for patients in the 4 hospitals.
>> A test has $\chi^2=11.3$ and $df=4$. Find the $p$-value. || <<chicdf(11.3,INF,4)|3>>
>> In problem 5, give the decision at $\alpha=0.05$ and at $\alpha=0.01$. || Reject $H_0$ at 0.05. Fail to reject $H_0$ at 0.01.
>> A test has $\chi^2=2.7$ and $df=3$. Find the $p$-value. || <<chicdf(2.7,INF,3)|3>>
>> An expected count is 3.8. What is the problem? || The condition that all the expected counts are greater than 5 is not met.
>> A test for independence gives $p$-value 0.40. May we write ``the variables are independent''? || No. There is not convincing evidence of an association. This does not prove independence.
>> One sample of adults is studied, and $H_0$ of independence is rejected. Does this show cause and effect? || No. No treatment was assigned.
>> What do you type for the $p$-value of $\chi^2=7.4$ with $df=2$? || $\chi^2$\ky{cdf(7.4,1E99,2)}, which is <<chicdf(7.4,INF,2)|3>>
?? A company takes separate random samples of 60 workers at each of 5 offices and asks how they travel to work. Which test fits?
= chi-square test for homogeneity
- chi-square test for independence
- two-sample $z$-test for a difference of proportions
- one-sample $z$-test for a proportion
! Five populations, one categorical variable
?? What is the null hypothesis in a test for independence of blood type and eye color?
= There is no association between blood type and eye color in the population.
- There is an association between blood type and eye color in the population.
- The proportions of the blood types are all equal.
- The sample proportions are equal for each eye color.
! ``No association'' is the statement of no effect.
?? A $3\times 4$ table gives $\chi^2=13.5$. What is the $p$-value?
= <<chicdf(13.5,INF,6)|3>>
- <<chicdf(13.5,INF,12)|3>>
- <<chicdf(13.5,INF,7)|3>>
- <<chicdf(13.5,INF,5)|3>>
! $df=2(3)=6$
?? A chi-square test for homogeneity of three towns gives a $p$-value of 0.006. Which conclusion is right at $\alpha=0.01$?
= There is convincing evidence that at least one town has a different distribution.
- There is convincing evidence that all three towns have different distributions.
- There is not convincing evidence of a difference among the towns.
- There is convincing evidence that the distributions are the same.
! $H_a$ says that the distributions are not all the same.
?? What is the main difference between the tests for homogeneity and for independence?
= how the data are collected
- the formula for the expected counts
- the formula for $\chi^2$
- the way to find $df$
! The calculations are the same.
?? In a $2\times 2$ table, a one-sided question asks if treatment A has a \emph{higher} proportion of successes. Which method fits best?
= two-sample $z$-test for a difference of proportions
- chi-square test for independence
- chi-square test for homogeneity
- two-sample $z$-interval for a difference of proportions
! Chi-square cannot test a direction.
?? A test for independence uses one random sample of 350 people from a town with 3,000 people. Which condition is not met?
= The sample is at most 10\% of the population.
- The sample is random.
- The sample has at least 30 people.
- All the conditions are met.
! $350>300$
?? In a cell, the observed count is 52 and the expected count is 35. The $p$-value of the test is 0.001. What can we say about this cell?
= There were more people in this cell than expected with no association.
- There were fewer people in this cell than expected with no association.
- This cell adds nothing to $\chi^2$.
- The expected count is too small for the test.
! $52>35$
>> $\chi^2=9.4$ and $df=3$. Find the $p$-value. || 0.024
>> Three random samples, one from each city, name a favorite food. Which chi-square test? || homogeneity
>> The expected counts are 4.2, 9.8, 7.8, and 18.2. May we use a chi-square test? || No. 4.2 is not greater than 5.
@@
B=[[40,35,25],[30,45,45]];BE=expected(B);BX,bd,BP=chi2(B)
@@
\pr{A random sample of 220 of the 8,000 patients of a hospital is sorted by age and by the way they like to book a visit. \par\smallskip{\centering<<tab(['Under 50','50 or older'],['App','Phone','Desk'],B)>>\par}\smallskip Is there convincing statistical evidence of an association at $\alpha=0.05$? Show the four steps.}{\textbf{1.}~Chi-square test for independence; $H_0$: no association between age group and the way to book for all patients of the hospital; $H_a$: there is an association. \textbf{2.}~Random sample; $220\le 800$; the expected counts <<f(BE[0])>>; <<f(BE[1])>> are greater than 5. \textbf{3.}~$\chi^2\approx <<BX|2>>$, $df=2$, $p$-value $\approx <<BP|3>>$. \textbf{4.}~$<<BP|3>>\le 0.05$, so reject $H_0$. There is convincing statistical evidence of an association between age group and the way to book a visit for all patients of this hospital.}
\end{practice}
